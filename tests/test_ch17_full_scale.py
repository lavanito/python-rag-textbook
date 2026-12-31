"""
Test: the tables in Chapter 17 are the approved comparison.

What this checks
    Every row of data/at_full_scale.csv is in book/ch17_full_scale.md once, word
    for word, and the tables before 17.8 have no other rows. The figures in
    17.8 are the same as in the saved results. The same file is used for
    the page, so the book and the page cannot differ.

Chapter: 17.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_chapter_17_has_every_row_of_the_comparison_once():
    with open(ROOT / "data" / "at_full_scale.csv", encoding="utf-8-sig", newline="") as file:
        expected = sorted(f"| {r['in_this_build']} | {r['at_full_scale']} |" for r in csv.DictReader(file))
    lines = (ROOT / "book" / "ch17_full_scale.md").read_text(encoding="utf-8")
    lines = lines.split("## 17.8")[0].splitlines()
    printed = [line for line in lines if line.startswith("|")
               and not line.startswith(("| ---", "| In the demonstration version |"))]
    assert sorted(printed) == expected


def test_findings_behind_the_steps_are_the_saved_results():
    steps = (ROOT / "book" / "ch17_full_scale.md").read_text(encoding="utf-8").split("## 17.8")[1]
    reading = json.loads((ROOT / "data" / "answers" / "a5_reading_scores_test.json")
                         .read_text(encoding="utf-8"))["totals"]["all"]
    assert (reading["all_right"], reading["questions"], reading["measures"]) == (32, 78, 39)
    assert reading["measures"] == min(reading[part] for part in ("economies", "years", "editions", "measures"))
    assert "32 of 78" in steps and "39 of the 78" in steps
    with open(ROOT / "data" / "answers" / "a5_explanations.jsonl", encoding="utf-8") as file:
        asked = [r for r in map(json.loads, file) if r["attempts"]]
    shown = [r for r in asked if r["status"].startswith("passed")
             and r["attempts"][-1]["reply"].strip() != "No explanation is available from the passages."]
    assert (len(shown), len(asked)) == (2, 21) and "2 of 21" in steps
