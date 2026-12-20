"""
Test: the figures in the full-scale summary equal the files they come from.

What this checks
    data/full_scale_summary.csv (gate V3; approved by Lavan, 20 December 2026)
    states four results. Each is counted here again: typed questions read right
    (app/data/traces.json), days between the labels of 7 November and their
    correction on 17 December, definition questions with a gold passage in the
    top three (Chapter 15), and the rows written for one new measure.

Chapter: none (demonstrator, gate V3).
"""

import csv
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).parent.parent
GRAPH = ROOT / "data" / "knowledge_graph"


def rows():
    with open(ROOT / "data" / "full_scale_summary.csv", encoding="utf-8", newline="") as file:
        return {row["id"]: row for row in csv.DictReader(file)}


def test_questions_read_right():
    traces = json.dumps(json.loads((ROOT / "app/data/traces.json").read_text(encoding="utf-8")))
    score = traces.split('"score": "Typed questions with every part read right')[1]
    assert score.split('"result": "')[1].split('"')[0] == rows()["reading"]["result"]


def test_days_to_find_the_error():
    for name in ("parameters_7_november.jsonl", "parameters_17_december.jsonl"):
        assert (ROOT / "data/question_bank" / name).exists()
    days = (datetime.date(2026, 12, 17) - datetime.date(2026, 11, 7)).days
    assert rows()["errors"]["result"] == f"{days} days"


def test_passages_found():
    row = rows()["passages"]
    book = (ROOT / "book/ch15_token_cost.md").read_text(encoding="utf-8")
    assert f"gold passage in the top three, filtered search | {row['result']} | Training |" in book
    passages = sum(1 for line in open(ROOT / "data/corpus/passages.jsonl", encoding="utf-8") if line.strip())
    assert f"from {passages} passages (training score)" in row["what_was_measured"]


def test_rows_for_one_measure():
    files = [ROOT / "data/definitions.csv"] + [GRAPH / name for name in (
        "controlled_vocabulary.csv", "measure_facets.csv", "measure_formulas.csv", "abox_entities.csv", "abox_facts.csv")]
    for measure in ("nni_share_of_gdp", "gdp_growth_split"):
        counts = []
        for path in files:
            with open(path, encoding="utf-8", newline="") as file:
                counts.append(sum(measure in row for row in csv.reader(file)))
        assert (sum(counts), sum(n > 0 for n in counts)) == (8, 6), (measure, counts)
    assert rows()["measures"]["result"] == "8 rows"
