"""Ask again for the explanations of the replies corrected on 17 December 2026.

Laptop only (needs Ollama and qwen3:4b-instruct). Run from the repository folder:
    python tools/run_corrected_explanations.py
Four replies (q6-02, q6-03, q3-02, q4-02) have a new locked block: new
measures, a corrected label or a corrected sentence. Their stored explanations
were written from the old block, so each is asked for again, in both use
modes, with Chapter 14's instructions, checks and one retry. Each record is
saved to data/answers/corrected_explanations.jsonl as it is done.
tools/build_bank_replies.py reads the file.
"""

import sys
import urllib.error
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(REPO), str(REPO / "tools")]

from build_bank_replies import CORRECTED_RUN, MODES, load_context     # noqa: E402
from ragbook.ch01_python_basics import load_passages                 # noqa: E402
from ragbook.ch11_prompts import ask_model_with_details, load_answers, save_answers  # noqa: E402
from ragbook.ch14_answer_checks import (EXPLAIN_SETTINGS, RERUN_FILE, evidence_for, explain,  # noqa: E402
                                        locked_block, reply_page)


def questions_to_run():
    """The bank questions whose locked block differs from the stored one, in each use mode."""
    context = load_context()
    bank = {q["id"]: q for q in load_passages(REPO / "data" / "question_bank" / "questions.jsonl")}
    found = []
    for saved in load_answers(RERUN_FILE):
        question = bank.get(saved["id"])
        if question is None:
            continue
        locked = locked_block(question["question"], context["parameters"][question["id"]],
                              context["last_years"], context["definitions"])
        if locked["text"] == saved["locked"]["text"]:
            continue
        for mode in MODES:
            evidence = evidence_for(question["question"], locked, question["route"], question["class"],
                                    context["corpus"], context["graph"], context["definitions"], mode)
            found.append((question, mode, locked, *evidence))
    return found


def run(ask=ask_model_with_details):
    todo = questions_to_run()
    records = []
    for question, mode, locked, evidence, must_cite_first, undefined in todo:
        result = explain(question["question"], question["class"], locked, evidence, must_cite_first, ask)
        records.append({"locked": locked, "evidence": [p["id"] for p in evidence],
                        "must_cite_first": must_cite_first, "undefined": undefined,
                        "status": result["status"], "attempts": result["attempts"],
                        "page": reply_page(locked, result, undefined),
                        "id": question["id"], "use_mode": mode, "settings": EXPLAIN_SETTINGS})
        save_answers(CORRECTED_RUN, records)                     # saved after each reply
        print(f"{question['id']} {mode}: {result['status']} ({len(records)} of {len(todo)})")
    return records


def main():
    try:
        run()
    except urllib.error.HTTPError as error:
        print(f"Ollama refused the request ({error.code}): {error.read().decode()}")
    except urllib.error.URLError as error:
        print(f"Could not reach Ollama ({error.reason}). Start Ollama and run again.")


if __name__ == "__main__":
    main()
