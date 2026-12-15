"""
Test: the concept pages' data (gate A6p, Lavan, 14 December 2026).

What this checks
    - app/data/concept_pages.json is exactly what tools/build_concept_pages.py
      writes from the approved records, so it is never edited by hand.
    - 21 pages; each title is a plain question; each glossary term is a row
      of data/glossary.csv; each related page exists.
    - Every example question has a Governed RAG reply and a plain RAG reply;
      a plain RAG reply cut off at the reply limit carries the note.
    - "What it does not do" appears only where Lavan has approved it.

Why it matters
    The pages repeat no definition and no reply by hand: each comes from the
    one record it belongs to, so the pages cannot drift from the glossary,
    the bank replies or the saved runs.
"""

import csv
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location("build_concept_pages", ROOT / "tools" / "build_concept_pages.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)

SAVED = json.loads((ROOT / "app" / "data" / "concept_pages.json").read_text(encoding="utf-8"))


def rows():
    with open(ROOT / "data" / "concept_pages.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_saved_file_is_the_build():
    assert SAVED == tool.build()


def test_pages_titles_terms_and_links():
    pages = SAVED["pages"]
    assert [p["page"] for p in pages] == list(range(1, 22))
    assert sum(p["priority"] for p in pages) == 10
    with open(ROOT / "data" / "glossary.csv", encoding="utf-8", newline="") as f:
        terms = {r["term"] for r in csv.DictReader(f)}
    for page in pages:
        assert page["title"].endswith("?"), page["page"]
        assert all(t["term"] in terms for t in page["terms"]), page["page"]
        assert all(1 <= r["page"] <= 21 and r["page"] != page["page"] for r in page["related"]), page["page"]
        assert page["book"], page["page"]


def test_every_example_has_both_replies():
    for page in SAVED["pages"]:
        example = page.get("example")
        if example is None:
            continue
        assert example["governed_rag"] and example["plain_rag"], page["page"]
    notes = {p["example"]["id"] for p in SAVED["pages"] if p.get("example", {}).get("plain_rag_note")}
    assert notes == {"q6-02"}          # stopped at 400 tokens (laptop run, 14 Dec 2026); shown as it is


def test_what_it_does_not_do_only_once_approved():
    approved = {int(r["page"]) for r in rows() if r["what_it_does_not_do_status"] == "approved"}
    shown = {p["page"] for p in SAVED["pages"] if "what_it_does_not_do" in p}
    assert shown == approved
    for row in rows():
        assert row["what_it_does_not_do_status"] in {"not written", "draft", "approved"}, row["page"]


def test_headings_come_from_their_file():
    with open(ROOT / "data" / "concept_page_headings.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert SAVED["headings"] == {r["id"]: r["heading"] for r in rows}
    assert all(r["status"] in {"draft", "approved"} for r in rows)


def test_opening_is_lavans_text_once_approved_else_the_glossary():
    for row, page in zip(rows(), SAVED["pages"]):
        if row["opening_status"] == "approved":
            assert page["answer"] == row["opening"] and page["answer_from"] == "Lavan"
        else:
            assert page["answer_from"].startswith("glossary: ")
