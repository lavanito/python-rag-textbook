"""
Test: the operating limits of the demonstration version (gate A6p; Lavan,
16 December 2026: "What it does not do" states limits as numbers, generated
from the files).

What this checks
    - app/data/limits.json is exactly what tools/build_limits.py works out
      from the files, so no value is typed or left stale.
    - Every limit names an area and the file it is read from, and each
      concept page shows only limits that exist.
    - A few values against counts made here independently of the builder.

Why it matters
    A limit stated wrongly would claim more, or less, than the demonstration
    version does.
"""

import csv
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location("build_limits", ROOT / "tools" / "build_limits.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)

SAVED = json.loads((ROOT / "app" / "data" / "limits.json").read_text(encoding="utf-8"))


def test_saved_file_is_the_build():
    assert SAVED == tool.build()


def test_every_limit_has_area_value_and_source():
    ids = [r["id"] for r in SAVED["limits"]]
    assert len(ids) == len(set(ids))
    for row in SAVED["limits"]:
        assert row["area"] in SAVED["areas"] and row["value"] and row["from"], row["id"]


def test_concept_pages_show_only_known_limits():
    ids = {r["id"] for r in SAVED["limits"]}
    with open(ROOT / "data" / "concept_pages.csv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            wanted = row["limits"].split(";") if row["limits"] != "all" else []
            assert set(wanted) <= ids, row["page"]


def test_values_against_independent_counts():
    value = {r["id"]: r["value"] for r in SAVED["limits"]}
    with open(ROOT / "data" / "corpus" / "passages.jsonl", encoding="utf-8") as f:
        assert value["passages"].startswith(f"{sum(1 for line in f if line.strip())} from ")
    with open(ROOT / "data" / "question_bank" / "questions.jsonl", encoding="utf-8") as f:
        assert value["bank"] == f"{sum(1 for line in f if line.strip())} questions"
    assert value["frequency"] == "Annual only"
    assert value["ratings_by_edition"] == "No"
