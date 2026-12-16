"""
Test: tools/run_plain_rag.py asks Chapter 11's pipeline only the concept pages'
example questions that Chapter 11 has not answered (A6p, Lavan, 14 Dec 2026,
option (b)), and saves one record per question without a language model here.
"""

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location("run_plain_rag", ROOT / "tools" / "run_plain_rag.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def test_only_the_example_questions_chapter_11_has_not_answered():
    ids = [q["id"] for q in tool.questions_to_ask(tool.load_passages(tool.BANK))]
    assert sorted(ids) == sorted(["amb-01", "out-03", "q1-01", "q1-02", "q3-01",
                                  "q4-01", "q5-05", "q6-01", "q6-02", "q7-01"])


def test_run_saves_one_record_per_question(tmp_path):
    def fake(messages, options):
        return {"answer": "x", "reply_tokens": 1, "seconds": 0.0, "done_reason": "stop"}
    out = tmp_path / "plain.jsonl"
    records = tool.run(ask=fake, out=out, embed_question=lambda text: np.ones(384) / np.sqrt(384))
    assert len(records) == 10
    assert all(len(r["passage_ids"]) <= 3 and r["use_mode"] == "non-commercial" for r in records)
    assert len(tool.run(ask=fake, out=out, embed_question=lambda text: np.ones(384))) == 10


def test_bank_option_asks_only_the_questions_with_no_reply_yet(tmp_path):
    import shutil
    asked = []

    def fake(messages, options):
        asked.append(messages)
        return {"answer": "x", "reply_tokens": 1, "seconds": 0.0, "done_reason": "stop"}
    out = tmp_path / "plain.jsonl"
    shutil.copy(tool.OUT, out)
    records = tool.run(ask=fake, out=out, embed_question=lambda text: np.ones(384) / np.sqrt(384), whole_bank=True)
    ids = {r["id"] for r in records} | {r["id"] for r in tool.load_answers(tool.ANSWERS_FILE)}
    assert len(ids) == 56
    assert len(asked) <= 14
