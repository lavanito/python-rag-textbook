"""
Test: the data behind the page's six page types (gate A6p, Lavan, 15-16 December 2026).

What this checks
    - app/data/use_cases.json, comparison.json and review_list.json are what
      their tools write, so none is edited by hand.
    - Use cases: every row approved; numbers about the demonstration version
      come from limits.json; every source cited has its record; only the use
      cases agreed for the page are present.
    - Comparison: the counts equal the marks, the Japan example adds up, the
      test's files are unchanged, and the page states the change of mark.
    - Review list: the counts equal the table printed in Chapter 15.5.3.
    - The page opens on "What it is", and the six page types come first.
"""

import hashlib
import json
import math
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
    """Every question has one mark for each run; the page states what changed after the runs."""
    data = saved("comparison")
    assert data["questions"] == len(data["rows"]) == 12
    runs = ("claude_without", "claude_with", "gemini_without", "gemini_with")
    for run in runs:
        assert sum(c[run] for c in data["counts"]) == 12, run
        for c in data["counts"]:
            assert c[run] == [r[run] for r in data["rows"]].count(c["mark"]), (run, c["mark"])
    words = saved("page")["wording"]
    assert "counted the replies in the second row as wrong" in words["comparison_changed"]["text"]
    assert "not a test of the Governed RAG" in words["comparison_not_tested"]["text"]


def test_japan_example_adds_up():
    rows = {r["id"]: r for r in saved("comparison")["japan"]}
    level = {y: saved("figures")["results"][f"JPN|{y}|real_nni_per_head_ppp|latest"]["value"] for y in (2000, 2023)}
    assert rows["total"]["with"] == round(100 * math.log(level[2023] / level[2000]), 1)
    assert rows["C2"]["without"] is None


def test_outcome_test_files_are_unchanged():
    """The two files and the reference answers are those whose SHA-256 was recorded before the runs."""
    folder = ROOT / "data" / "outcome_test" / "round-2"
    frozen = (folder / "FROZEN.md").read_text(encoding="utf-8")
    for name in ("file-1-data-and-passages.md", "file-2-with-definitions-rules-ratings.md", "reference-answers.md"):
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() in frozen, name


def test_review_list_equals_chapter_15():
    data = saved("review_list")
    book = (ROOT / "book" / "ch15_token_cost.md").read_text(encoding="utf-8")
    assert f"the list has {data['total']} rows" in book and len(data["rows"]) == data["total"]
    table = book.split("### 15.5.3")[1].split("### 15.5.4")[0]
    printed = re.findall(r"\| (\d+) \| (\d+) \|$", table, re.M)
    assert sorted(printed) == sorted((str(c["problems"]), str(c["questions"])) for c in data["counts"])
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


def test_every_label_used_exists():
    page = (ROOT / "app" / "page.html").read_text(encoding="utf-8")
    used = set(re.findall(r'\bW\("([a-z_0-9]+)"\)', page)) | set(re.findall(r'"(nav_[a-z_]+|use_case_[a-z]+)"', page))
    assert used <= set(saved("page")["wording"])
