"""Ask the comparison's 42 questions with all 57 passages in the prompt (after A6p).

Laptop only (needs Ollama and qwen3:4b-instruct). Run from the repository folder:
    python tools/run_long_context.py
Decided by Lavan, 16 December 2026 (RAGGDP_v37, option (a)): the page's
comparison gains a column, "Language model given all 57 passages", beside
Governed RAG and plain RAG. Only the passages supplied change: the language
model, Chapter 11's instructions, the order of the prompt, the reply limit and
the other settings are those of plain RAG. There is no search and no figure
from the data, as in plain RAG. All 57 passages are allowed in the
non-commercial use mode, so the licence filter withholds none.

Two settings differ, because the prompt is longer: the context window
(num_ctx) and the time allowed for a reply. The run stops if a prompt does not
fit the context window, because Ollama would cut it without saying so.

The reply is saved as it comes. The file is saved after each question, and a
question already in the file is not asked again, so the run can be stopped
(Ctrl+C) and started again.
"""

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from ragbook.ch01_python_basics import load_passages                   # noqa: E402
from ragbook.ch02_minimal_pipeline import MODEL, OLLAMA_URL, load_corpus  # noqa: E402
from ragbook.ch08_filters import licence_filter                         # noqa: E402
from ragbook.ch11_prompts import SETTINGS, build_messages, load_answers, save_answers, word_count  # noqa: E402

BANK = REPO / "data" / "question_bank" / "questions.jsonl"
COMPARISON = REPO / "app" / "data" / "comparison.json"
OUT = REPO / "data" / "answers" / "long_context.jsonl"
USE_MODE = "non-commercial"
LONG_SETTINGS = dict(SETTINGS, num_ctx=20480)
TIMEOUT = 3600          # seconds for one reply; Chapter 11 allows 600


def questions_to_ask():
    """The questions of the page's comparison, in the question bank's order."""
    wanted = {r["id"] for r in json.loads(COMPARISON.read_text(encoding="utf-8"))["replies"]}
    return [q for q in load_passages(BANK) if q["id"] in wanted]


def ask_with_time(messages):
    """Chapter 11's call to the language model, with the longer context window and time limit."""
    body = json.dumps({"model": MODEL, "messages": messages, "stream": False, "options": LONG_SETTINGS})
    request = urllib.request.Request(OLLAMA_URL, data=body.encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        reply = json.loads(response.read().decode("utf-8"))
    return {"answer": reply["message"]["content"], "prompt_tokens": reply.get("prompt_eval_count", 0),
            "reply_tokens": reply.get("eval_count", 0), "seconds": reply.get("total_duration", 0) / 1_000_000_000,
            "done_reason": reply.get("done_reason", "")}


def run(ask=ask_with_time, out=OUT):
    passages, _ = licence_filter(load_corpus(), USE_MODE)
    records = load_answers(out) if Path(out).exists() else []
    done = {r["id"] for r in records}
    todo = [q for q in questions_to_ask() if q["id"] not in done]
    print(f"{len(todo)} questions to ask, {len(passages)} passages in each prompt")
    for question in todo:
        messages = build_messages(question["question"], passages, "analyst")
        reply = ask(messages)
        if reply["prompt_tokens"] + LONG_SETTINGS["num_predict"] >= LONG_SETTINGS["num_ctx"]:
            raise SystemExit(f"{question['id']}: {reply['prompt_tokens']} tokens do not fit the context window; not saved.")
        records.append({"model": MODEL, "date": time.strftime("%Y-%m-%d"), "id": question["id"],
                        "question": question["question"], "role": "analyst", "use_mode": USE_MODE,
                        "passage_ids": [p["id"] for p in passages], "prompt_words": word_count(messages),
                        "settings": LONG_SETTINGS, **reply})
        save_answers(out, records)                     # saved after each question
        print(f"{question['id']}: {reply['prompt_tokens']} tokens in, {reply['reply_tokens']} out, "
              f"{reply['seconds'] / 60:.1f} min ({len(records)} of {len(done) + len(todo)} done)", flush=True)
    return records


if __name__ == "__main__":
    try:
        run()
    except urllib.error.URLError as error:
        print(f"Could not reach Ollama ({error.reason}). Start Ollama and run again.")
