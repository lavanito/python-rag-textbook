"""
Test: the data behind the page's six page types (gate A6p, Lavan, 15-16 December 2026).

What this checks
    - app/data/use_cases.json, comparison.json and review_list.json are what
      their tools write, so none is edited by hand.
    - Use cases: every row approved; numbers about the demonstration version
      come from limits.json; every source cited has its record; only the use
      cases agreed for the page are present.
    - Comparison: each count is recomputed here from the replies in another
      way; the limit of the comparison (no figures supplied to plain RAG) is
      on the page.
    - Review list: the counts equal the table printed in Chapter 15.5.3.
    - The page opens on "What it is", and the six page types come first.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_comparison                                              # noqa: E402
import build_review_list                                             # noqa: E402
import build_use_cases                                               # noqa: E402

APP = ROOT / "app" / "data"


def saved(name):
    return json.loads((APP / f"{name}.json").read_text(encoding="utf-8"))


def test_saved_files_equal_builds():
    for tool in (build_use_cases, build_comparison, build_review_list):
        assert json.loads(tool.OUT.read_text(encoding="utf-8")) == tool.build(), tool.OUT.name


def test_use_cases_approved_and_filled():
    data = saved("use_cases")
    assert [r["fit"] for r in data["rows"]].count("Strong") == 7 and len(data["rows"]) == 9
    ids = {s["id"] for s in data["sources"]}
    for row in data["rows"]:
        assert row["approved"].startswith("yes (Lavan"), row["id"]
        assert "{" not in row["demonstration"], row["id"]
        assert set(row["sources"]) <= ids, row["id"]
        assert "the system" not in " ".join(str(v) for v in row.values()).lower(), row["id"]
    assert all(s["url"].startswith("https://") and s["checked"] for s in data["sources"])


def test_use_case_numbers_are_not_typed():
    text = (ROOT / "data" / "use_cases.csv").read_text(encoding="utf-8")
    assert not re.search(r"\b\d+ (economies|measures|editions|passages|use modes|data quality ratings)\b", text)


def test_only_the_agreed_use_cases():
    """Two more use cases are drafted but wait for an agreement; they are added here once it is given."""
    assert [r["id"] for r in saved("use_cases")["rows"]] == [
        "benchmark", "scenarios", "indicators", "planning", "lenders", "footprint", "archive", "partly", "less"]


def test_comparison_counts():
    data = saved("comparison")
    bank = {r["id"]: r["modes"]["non-commercial"] for r in saved("bank_replies")["replies"]}
    counts = {r["id"]: r for r in data["rows"]}
    ids = [r["id"] for r in data["replies"]]
    assert data["questions"] == len(ids) == len(set(ids)) == 42 and data["definition_questions"] == 32
    assert counts["figure"]["governed"] == sum(bool(re.search(r"DQR (High|Medium|Low)", bank[i]["locked"])) for i in ids)
    assert counts["quoted"]["governed"] == sum(bank[i]["locked"].startswith("Passages (quoted") for i in ids)
    assert counts["cut"]["plain"] == sum(r["cut"] for r in data["replies"])
    asked = [i for i in ids if bank[i]["explanation"]["status"] not in {"none", "lookup"}]
    assert counts["explained"]["out_of"] == len(asked) == 6 and counts["explained"]["plain"] is None
    assert counts["not_supplied"]["plain"] == 2 and counts["uncited"]["plain"] == 38
    # Each kind of question is counted out of its own number, by the route set in the question bank (Lavan, 16 Dec).
    assert data["kinds"] == {"figure": 8, "quoted": 32, "sent_back": 2}
    assert all(counts[k]["out_of"] == n for k, n in data["kinds"].items())
    # Each Governed RAG reply is in one group only: a figure, quoted passages, sent back, or nothing.
    assert sum(counts[k]["governed"] for k in ("figure", "quoted", "sent_back", "nothing")) == 42
    assert "could not have given a figure" in saved("page")["wording"]["comparison_fair"]["text"]


def test_review_list_equals_chapter_15():
    data = saved("review_list")
    book = (ROOT / "book" / "ch15_token_cost.md").read_text(encoding="utf-8")
    assert f"gives {data['total']} rows" in book and len(data["rows"]) == data["total"]
    for c in data["counts"]:
        assert f"| {c['check']} | {c['problems']} | {c['questions']} |" in book, c["check"]
    assert all(r["steps"] for r in data["roles"])


def test_six_page_types_come_first():
    page = (ROOT / "app" / "page.html").read_text(encoding="utf-8")
    views = re.findall(r'\["([a-z-]+)", "nav_', page[page.index("const GROUPS"):page.index("const VIEWS")])
    assert views[:7] == ["what", "comparison", "use-cases", "pilot", "limits", "review", "ask"]
    assert 'hash : "what"' in page


def test_every_label_is_whole_and_approved():
    """Each label has three fields and a date: a comma outside quotes cuts the text short (found 16 Dec 2026)."""
    import csv
    with open(ROOT / "data" / "page_wording.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    assert all(len(row) == 3 for row in rows), [row[0] for row in rows if len(row) != 3]
    assert all(re.fullmatch(r"\d{4}-\d\d-\d\d", row[2]) for row in rows[1:])
    assert all(r["status"] == "approved" for r in saved("comparison")["rows"])


def test_every_label_used_exists():
    page = (ROOT / "app" / "page.html").read_text(encoding="utf-8")
    used = set(re.findall(r'\bW\("([a-z_0-9]+)"\)', page)) | set(re.findall(r'"(nav_[a-z_]+|use_case_[a-z]+)"', page))
    assert used <= set(saved("page")["wording"])
