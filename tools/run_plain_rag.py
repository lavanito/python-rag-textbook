"""Ask Chapter 11's pipeline the concept pages' example questions that it has not answered (A6p).

Laptop only (needs Ollama and qwen3:4b-instruct). Run from the repository folder:
    python tools/run_plain_rag.py
Decided by Lavan, 14 December 2026 (RAGGDP_v36, option (b)): the section
"plain RAG compared with Governed RAG" on each concept page shows a real reply
from plain RAG. Plain RAG here is Chapter 11's pipeline as the book builds it:
Chapter 8's filtered search (each question embedded with Chapter 4's
model, as no saved embedding exists for it), the three best passages, Chapter 11's
instructions and settings, analyst reply length, non-commercial use mode; no
model figures and no answer checks. Chapter 11 answered only the 32 definition
questions (data/answers/ch11_answers.jsonl), so the example questions outside
them are asked here, with the same code. The reply is saved as it comes;
nothing is checked or changed. The file is saved after each question, and a
question already in the file is not asked again, so the run can be stopped
and started again.

    python tools/run_plain_rag.py --bank
asks every question in the bank that has no plain RAG reply yet, so the page's
comparison covers all 56 questions (RAGGDP_v37, 16 December 2026).
"""

import csv
import sys
import urllib.error
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from ragbook.ch01_python_basics import load_passages                   # noqa: E402
from ragbook.ch04_semantic_search import embed_texts, load_embeddings, load_model  # noqa: E402
from ragbook.ch05_hybrid_search import load_corpus                      # noqa: E402
from ragbook.ch08_filters import FilteredSearch                         # noqa: E402
from ragbook.ch11_prompts import ANSWERS_FILE, answer_bank, load_answers, save_answers  # noqa: E402

BANK = REPO / "data" / "question_bank" / "questions.jsonl"

PAGES = REPO / "data" / "concept_pages.csv"
OUT = REPO / "data" / "answers" / "a6p_plain_rag.jsonl"


def questions_to_ask(bank, pages=PAGES, answered_file=ANSWERS_FILE):
    """The example questions of the concept pages that Chapter 11 has not answered, in bank order.

    Example:
        [q["id"] for q in questions_to_ask(bank)][:2]
        returns ['amb-01', 'q6-01'] or similar: ids from the bank, never q2-01
    """
    with open(pages, encoding="utf-8", newline="") as f:
        wanted = {row["example_question"] for row in csv.DictReader(f) if row["example_question"]}
    answered = {r["id"] for r in load_answers(answered_file)}
    return [q for q in bank if q["id"] in wanted and q["id"] not in answered]


def model_embedder():
    """Chapter 4's embedding model, for questions with no saved embedding (laptop only)."""
    model = load_model()
    return lambda text: embed_texts(model, [text])[0]


def run(ask=None, out=OUT, embed_question=None, whole_bank=False):
    bank = load_passages(BANK)
    embed = embed_question or model_embedder()
    search = FilteredSearch(load_corpus(), load_embeddings(), embed)
    records = load_answers(out) if Path(out).exists() else []
    done = {r["id"] for r in records}
    if whole_bank:
        done |= {r["id"] for r in load_answers(ANSWERS_FILE)}
    todo = [q for q in (bank if whole_bank else questions_to_ask(bank)) if q["id"] not in done]
    for question in todo:
        kwargs = {} if ask is None else {"ask": ask}
        record = answer_bank([question], search, use_mode="non-commercial",
                             role="analyst", **kwargs)[0]
        records.append(record)
        save_answers(out, records)                     # saved after each question
        print(f"{question['id']} {record.get('reply_tokens')} tokens, "
              f"{record.get('seconds', 0):.0f} s ({len(records)} done)")
    return records


if __name__ == "__main__":
    from keep_awake import keep_awake          # tools/keep_awake.py, beside this file
    keep_awake()
    try:
        run(whole_bank="--bank" in sys.argv)
    except urllib.error.URLError as error:
        print(f"Could not reach Ollama ({error.reason}). Start Ollama and run again.")
