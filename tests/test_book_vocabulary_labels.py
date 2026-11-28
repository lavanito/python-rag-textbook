"""
Test: the record of alternative labels in the book is complete and current (gate B3s).

What this checks
    tools/vocabulary_labels.py lists every use, in the book's prose, of an
    alternative label from the controlled vocabulary ("US", "UK" and
    "GDP growth" allowed; quotations exempt). The uses are recorded in
    data/review/alternative_labels_book.csv (16 uses of 9 labels on
    28 November 2026). This test fails on a use that is not in the record,
    and on a row whose use has gone: delete the row when the sentence is
    fixed in the readability edit.

Chapter: none (gate B3s). Runs on every change.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "tools"))
import vocabulary_labels  # noqa: E402


def test_no_new_alternative_label_in_the_book():
    new = vocabulary_labels.found() - vocabulary_labels.recorded()
    assert not new, f"New uses of an alternative label; use the preferred label: {sorted(new)}"


def test_record_lists_only_what_is_still_there():
    fixed = vocabulary_labels.recorded() - vocabulary_labels.found()
    assert not fixed, f"Fixed in the book; delete these rows from the record: {sorted(fixed)}"


def test_short_forms_allowed_by_lavan_are_not_listed():
    labels = {label for label, _, _ in vocabulary_labels.alternative_labels()}
    assert not labels & {"US", "UK", "GDP growth"}
