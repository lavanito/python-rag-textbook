"""
Test: the numbers in the picture of the stages to full scale equal their files.

What this checks
    data/full_scale_summary.csv (approved by Lavan, 20 December 2026) has four
    stages. Each number in the column "built and tested" is counted here again.

Chapter: none (demonstrator, gate V3).
"""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent


def built():
    with open(ROOT / "data" / "full_scale_summary.csv", encoding="utf-8", newline="") as file:
        return {row["id"]: row["built_and_tested"] for row in csv.DictReader(file)}


def lines(name):
    with open(ROOT / "data" / "question_bank" / name, encoding="utf-8") as file:
        return sum(1 for line in file if line.strip())


def test_terms_have_a_name_a_definition_and_a_source():
    with open(ROOT / "data/knowledge_graph/controlled_vocabulary.csv", encoding="utf-8", newline="") as file:
        terms = list(csv.DictReader(file))
    assert all(t["prefLabel"] and t["definition"] and t["definitionSource"] for t in terms)
    assert f"{len(terms)} terms" in built()["words"]


def test_questions_and_failures():
    questions = sum(lines(name) for name in ("questions.jsonl", "routing_test_5_november.jsonl",
                                             "routing_test_6_november.jsonl", "parameters_test.jsonl",
                                             "ch14_fair_test.jsonl"))
    text = (ROOT / "FAILURES.md").read_text(encoding="utf-8")
    numbers = [int(n) for n in re.findall(r"^\| (\d+) \|", text, re.M)]
    assert numbers == list(range(1, len(numbers) + 1))
    assert f"{questions} questions written; {len(numbers)} failures" in built()["questions"]


def test_facts_have_evidence():
    with open(ROOT / "data/knowledge_graph/abox_facts.csv", encoding="utf-8", newline="") as file:
        facts = list(csv.DictReader(file))
    assert all(fact["evidence"].strip() for fact in facts)
    assert f"{len(facts)} facts, each with its evidence recorded" in built()["knowledge"]
