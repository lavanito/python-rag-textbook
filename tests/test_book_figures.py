"""
Test: no figure in the book's prose or tables changes unnoticed (gate B3s).

What this checks
    tools/book_figures.py lists every figure written in digits in the book's
    text outside code and headings: prose figures counted per section, table
    figures in order per table. The list is recorded in
    data/review/book_figures.csv (the record is updated with each deliberate change). This
    test fails when a figure is added, removed or changed.

Why it matters
    The readability edit (gate B3c) changes wording only. Every figure in
    the chapters was checked against the code's results at sign-off, so a
    changed figure is either a slip or a deliberate change. A deliberate
    change is recorded again with `python tools/book_figures.py --write` in
    the same pull request, so the vertical domain expert sees it in the diff.

Chapter: none (gate B3s). Runs on every change.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "tools"))
import book_figures  # noqa: E402


def describe(keys):
    return [f"{name} {section} {place}" + (f" #{position}" if position else "") + f": {figure}"
            for name, section, place, position, figure in sorted(keys)][:20]


def test_no_figure_added_or_changed():
    new = book_figures.found() - book_figures.recorded()
    assert not new, f"Figures not in the record (added or changed): {describe(new)}"


def test_no_figure_removed_or_changed():
    gone = book_figures.recorded() - book_figures.found()
    assert not gone, f"Figures in the record but no longer in the book: {describe(gone)}"


def test_identifiers_are_not_figures():
    assert book_figures.figures_in("q2-15, sna25-A4.10, P@3, F1 and BM25") == []


def test_signs_decimals_and_per_cent_are_kept():
    assert book_figures.figures_in("−0.41, -1.26, 1,234 and 18.8%") == ["−0.41", "-1.26", "1,234", "18.8%"]


def test_a_swap_in_a_table_is_caught():
    before = list(book_figures.parts("## 1.1 A\n\n| a | b |\n| --- | --- |\n| 0.80 | 0.83 |\n"))
    after = list(book_figures.parts("## 1.1 A\n\n| a | b |\n| --- | --- |\n| 0.83 | 0.80 |\n"))
    assert before != after


def test_a_sentence_moved_within_its_section_passes():
    one = "## 2.1 A\n\nHits 24 of 32. MRR 0.80.\n"
    two = "## 2.1 A\n\nMRR 0.80. Hits 24 of 32.\n"
    count = lambda text: sorted(v for s, p, values in book_figures.parts(text) for v in values)
    assert count(one) == count(two)
