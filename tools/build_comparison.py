"""Build the comparison of Governed RAG with plain RAG and a long context (gates A6p, A7).

Run from the repository folder, after tools/build_bank_replies.py:
    python tools/build_comparison.py
It writes app/data/comparison.json: the 56 bank questions, the replies of plain
RAG (Chapter 11's run and the A6p run) and of the same language model given all
57 passages (tools/run_long_context.py), and counts for the three. Each count
is worked out from the saved replies; no reply is judged good or bad here. Two
limits are written beside the counts on the page: neither plain RAG nor the
long context was supplied with the figures, and most questions are definition
questions. The Governed RAG reply is read by the page from bank_replies.json.

A reply saying that the passages do not answer the question needs no citation,
so citations are counted only in the replies that do answer. DECLINES finds
those replies from their first two sentences; all 112 replies were read on
17 Dec 2026 and every one is sorted correctly.

Numbers in neither the question nor the passages are not counted: every one
found was read (16 and 17 Dec 2026) and is part of an edition's name, a chapter
number, a list number or a citation. None is a figure for an economy.
"""

import json
import re
import statistics
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(REPO), str(REPO / "tools")]

from build_concept_pages import plain_rag_replies, read_csv, read_jsonl  # noqa: E402
from ragbook.ch11_prompts import check_citations                     # noqa: E402
from ragbook.ch14_answer_checks import NO_EXPLANATION                # noqa: E402

BANK = REPO / "app" / "data" / "bank_replies.json"
ROWS = REPO / "data" / "comparison_rows.csv"
CORPUS = REPO / "data" / "corpus" / "passages.jsonl"
LONG = REPO / "data" / "answers" / "long_context_question_last.jsonl"
OUT = REPO / "app" / "data" / "comparison.json"
USE_MODE = "non-commercial"
SHOWN = {"passed", "passed on retry"}
DECLINES = re.compile(r"not (?:contain|address|provide|mention|discuss)|[Nn]one of the|not possible to|not provided in|not defined in")


def declines(answer):
    """True when a reply opens by saying that the passages do not answer the question."""
    return bool(DECLINES.search(" ".join(re.split(r"(?<=[.])\s+", answer)[:2])))


def language_model_counts(replies):
    """Counts over replies that are, as a whole, the language model's output."""
    answers = [r for r in replies if not declines(r["answer"])]
    # The instructions ask for ids in square brackets; an id in round brackets counts as a citation too.
    ids = "|".join(re.escape(p["id"]) for p in read_jsonl(CORPUS))
    checks = [check_citations(re.sub(rf"\((?:see )?({ids})\)", r"[\1]", r["answer"]), r["passage_ids"]) for r in answers]
    return {"declined": len(replies) - len(answers), "answered": len(answers),
            "uncited": sum(c["uncited_sentences"] > 0 for c in checks),
            "not_supplied": sum(c["not_given"] != [] for c in checks), "cut": sum(r["done_reason"] == "length" for r in replies),
            "tokens": round(statistics.median(r["prompt_tokens"] for r in replies))}


def governed_parts(reply):
    """What one Governed RAG reply shows, read from its fixed parts."""
    mode = reply["modes"][USE_MODE]
    locked, explanation = mode["locked"], mode["explanation"]
    parts = {
        "figure": any("Source: " in line and "edition" in line and "DQR " in line for line in locked.split("\n")),
        "quoted": "Edition: " in locked and "Licence: " in locked,
        "sent_back": reply["route"] in {"clarify", "escalate"},
        "explained": explanation["status"] in SHOWN and NO_EXPLANATION not in explanation["text"],
    }
    parts["nothing"] = not any(parts.values()) and not mode["page"].startswith("Series title")
    return parts


def build():
    bank = {r["id"]: r for r in json.loads(BANK.read_text(encoding="utf-8"))["replies"]}
    plain, long = plain_rag_replies(), {r["id"]: r for r in read_jsonl(LONG)}
    assert set(bank) <= set(plain) and set(bank) == set(long), "a bank question has no saved reply"
    ids = list(bank)
    governed = [governed_parts(bank[i]) for i in ids]
    counts = {key: {"governed": sum(g[key] for g in governed)} for key in governed[0]}
    of_plain, of_long = (language_model_counts([run[i] for i in ids]) for run in (plain, long))
    for key in ("declined", "uncited", "not_supplied", "cut"):
        counts[key] = {"governed": None, "plain": of_plain[key], "long": of_long[key]}
    for key in ("uncited", "not_supplied"):          # only in the replies that answer
        counts[key].update(plain_out_of=of_plain["answered"], long_out_of=of_long["answered"])
    # The others have no such part: only passages were supplied, and the whole reply is the language model's output.
    for key in ("figure", "quoted", "sent_back", "nothing"):
        counts[key].update(plain=0 if key == "figure" else None, long=0 if key == "figure" else None)
    # An explanation is asked for only where the reply is neither quoted passages, a lookup nor sent back, so the
    # count is out of those questions (Lavan, 16 Dec).
    counts["explained"].update(plain=None, long=None, out_of=sum(
        bank[i]["modes"][USE_MODE]["explanation"]["status"] in SHOWN | {"dropped"} for i in ids))
    # The citation counts read text from the language model; a Governed RAG reply here shows none (see "explained").
    assert counts["explained"]["governed"] == 0, "count the citations for Governed RAG too"
    # Each kind of question is counted out of its own number, by the route set in the question bank before any run.
    routes = [bank[i]["route"] for i in ids]
    kinds = {"figure": sum("R2" in r for r in routes), "quoted": sum(r == "R4" for r in routes),
             "sent_back": sum(r in {"clarify", "escalate"} for r in routes), "other": sum(r in {"R1", "R6"} for r in routes)}
    assert sum(kinds.values()) == len(ids), "a question belongs to no kind"
    for key in ("figure", "quoted", "sent_back"):
        counts[key]["out_of"] = kinds[key]
    return {
        "kinds": kinds,
        "note": "Generated by tools/build_comparison.py; do not edit by hand.",
        "use_mode": USE_MODE,
        "questions": len(ids),
        "tokens": {"plain": of_plain["tokens"], "long": of_long["tokens"]},
        "definition_questions": sum(bank[i]["class"] == "Q2" for i in ids),
        "rows": [{"id": r["id"], "text": r["text"], "status": r["status"], **counts[r["id"]]} for r in read_csv(ROWS)],
        "replies": [{"id": i, "class": bank[i]["class"], "plain": plain[i]["answer"],
                     "passages": plain[i]["passage_ids"], "cut": plain[i]["done_reason"] == "length",
                     "long": long[i]["answer"], "long_cut": long[i]["done_reason"] == "length"} for i in ids],
    }


def main():
    data = build()
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(REPO)}: {data['questions']} questions")


if __name__ == "__main__":
    main()
