"""
Test: tools/run_long_context.py changes only the passages supplied to plain RAG
(Lavan, 16 December 2026, option (a)), and saves one record per question
without a language model here.
"""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location("run_long_context", ROOT / "tools" / "run_long_context.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def reply(tokens=14000):
    return {"answer": "x", "prompt_tokens": tokens, "reply_tokens": 1, "seconds": 0.0, "done_reason": "stop"}


def test_only_the_context_window_differs_from_plain_rag():
    assert {k: v for k, v in tool.LONG_SETTINGS.items() if v != tool.SETTINGS[k]} == {"num_ctx": 20480}


def test_every_question_gets_all_57_passages_and_a_stopped_run_continues(tmp_path):
    out, seen = tmp_path / "long.jsonl", []

    def fake(messages):
        seen.append(messages)
        if len(seen) == 3:
            raise KeyboardInterrupt
        return reply()
    with pytest.raises(KeyboardInterrupt):
        tool.run(ask=fake, out=out)
    assert len(tool.load_answers(out)) == 2
    records = tool.run(ask=fake, out=out)
    assert len(records) == len({r["id"] for r in records}) == 56
    assert all(len(r["passage_ids"]) == 57 for r in records)
    # Chapter 11's instructions, with one word changed
    assert seen[0][0]["content"].replace("above the question", "below the question") == \
        tool.build_messages("any", [], "analyst")[0]["content"]


def test_only_the_end_of_the_prompt_changes_between_questions():
    """The passages come first and are the same each time, so their reading can be reused."""
    passages = tool.load_corpus()
    first, second = (tool.messages_question_last(q, passages) for q in ("What is GDP?", "What is GNI?"))
    assert first[0] == second[0]
    start = first[1]["content"].removesuffix("Question: What is GDP?")
    assert start == second[1]["content"].removesuffix("Question: What is GNI?")
    assert start.startswith("Passages:") and all(p["id"] in start for p in passages)


def test_a_prompt_that_does_not_fit_is_not_saved(tmp_path):
    with pytest.raises(SystemExit):
        tool.run(ask=lambda messages: reply(20100), out=tmp_path / "long.jsonl")
    assert not (tmp_path / "long.jsonl").exists()
