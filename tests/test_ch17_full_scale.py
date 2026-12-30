"""
Test: the tables in Chapter 17 are the approved comparison.

What this checks
    Every row of data/at_full_scale.csv is in book/ch17_full_scale.md once, word
    for word, and the chapter has no other rows. The same file is used for
    the page, so the book and the page cannot differ.

Chapter: 17.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_chapter_17_has_every_row_of_the_comparison_once():
    with open(ROOT / "data" / "at_full_scale.csv", encoding="utf-8-sig", newline="") as file:
        expected = sorted(f"| {r['in_this_build']} | {r['at_full_scale']} |" for r in csv.DictReader(file))
    lines = (ROOT / "book" / "ch17_full_scale.md").read_text(encoding="utf-8").splitlines()
    printed = [line for line in lines if line.startswith("|")
               and not line.startswith(("| ---", "| In the demonstration version |"))]
    assert sorted(printed) == expected
