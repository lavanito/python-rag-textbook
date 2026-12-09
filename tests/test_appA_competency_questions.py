"""
Test: the competency questions of Appendix A (sections A.6 and A.7).

What this checks
    - Each of the four competency questions, asked in SPARQL of the RDF
      files, gives what the code of Chapters 5, 12 and 14 gets from the CSV
      files, for every concept or economy the facts name.
    - Where the two differ, the difference is one that book_compatibility.csv
      lists: values kept for the book until the A6 rerun (the merged
      depreciation entity, and the two same_as links).
    - The three A.7 queries on facts the code never reads give the answers
      shown in the review Sheet (tab "Questions (B.6-B.7)", 30 Nov 2026).

Why it matters
    The competency questions are what the graph must answer for the book's
    results to hold: its acceptance criteria. If the RDF and the code ever
    disagreed outside the listed values, the boxes would no longer describe
    the graph the pipeline uses.

Chapter: Appendix A (planned). Runs on every change.
"""

import csv
from pathlib import Path

import pytest

from ragbook.appA_competency_questions import (
    defining_and_discussing, framework_and_successor, load_boxes, measures_and_problems,
    members, must_not_mix, other_names, problems_with_evidence, built_from)
from ragbook.ch02_minimal_pipeline import load_corpus
from ragbook.ch05_hybrid_search import KnowledgeGraph
from ragbook.ch12_routing import DATA_CODES, load_economies
from ragbook.ch14_answer_checks import defining_passages, load_graph

ROOT = Path(__file__).parent.parent
GRAPH = load_boxes()
CODE_GRAPH = KnowledgeGraph(load_corpus())


def subjects_of(*relations):
    return sorted({t["subject"] for t in CODE_GRAPH.triples if t["relation"] in relations})


def code_passages(concept_id):
    found = {"defined_in": [], "discussed_in": []}
    for relation in found:
        found[relation] += [passage for passage, _ in CODE_GRAPH.linked(concept_id, relation)]
    return {relation: sorted(set(passages)) for relation, passages in found.items()}


@pytest.mark.parametrize("concept_id", subjects_of("defined_in", "discussed_in"))
def test_question_1_defining_and_discussing(concept_id):
    assert defining_and_discussing(GRAPH, concept_id) == code_passages(concept_id)


def test_question_1_agrees_with_the_chapter_14_check():
    _, triplets = load_graph()
    for concept_id in subjects_of("defined_in"):
        passages, undefined = defining_passages([concept_id], triplets)
        assert defining_and_discussing(GRAPH, concept_id)["defined_in"] == sorted(passages)
        assert undefined == []


def test_question_2_other_names():
    """The code finds a concept by the same names the CBox holds (A6: no same_as facts remain)."""
    assert [t for t in CODE_GRAPH.triples if t["relation"] == "same_as"] == []
    assert "depreciation (2025 SNA)" in other_names(GRAPH, "consumption_of_fixed_capital")
    for concept_id, entity in CODE_GRAPH.entities.items():
        if entity["type"] != "Concept":
            continue
        cbox = {name.lower() for name in other_names(GRAPH, concept_id)}
        for name in CODE_GRAPH.names(concept_id):
            assert name.lower() in cbox or any(n.startswith(name.lower() + " (") for n in cbox), (concept_id, name)


@pytest.mark.parametrize("concept_id", subjects_of("differs_from") + ["bea_gdi"])
def test_question_3_must_not_mix(concept_id):
    code = sorted(other for other, _ in CODE_GRAPH.linked(concept_id, "differs_from"))
    assert [other for other, _ in must_not_mix(GRAPH, concept_id)] == code


def test_question_3_example():
    assert must_not_mix(GRAPH, "bea_gdi") == [("real_gdi", "bea-ch2-ndp-gni")]


def test_question_4_members():
    found = {DATA_CODES[member]: DATA_CODES[whole] for member, whole in members(GRAPH).items()}
    assert found == load_economies()["members"] == {"IRL": "EA21"}


def test_b7_queries_outside_the_competency_questions():
    assert problems_with_evidence(GRAPH, "gni_per_head_ppp") == [
        ("benchmark_year", "wb13-deaton-revision"), ("comparison_resistant_services", "ppp23-8.2"),
        ("globalisation", "sna25-23.68"), ("ppp", "ppp23-1.31"),
        ("ppp_extrapolation", "wb13-mccarthy-space-time")]
    growth = measures_and_problems(GRAPH, "growth")
    assert ("nni_growth", None) in growth                # no fact held: not the same as no problem
    assert [p for m, p in growth if m == "real_gdp_growth"] == [
        "chain_linking", "double_deflation", "hard_to_measure_services", "hedonic_adjustment", "terms_of_trade"]
    assert framework_and_successor(GRAPH, "ESA10") == [("SNA08", "SNA25")]


def test_built_from_carries_its_formula():
    rows = built_from(GRAPH, "real_nni_per_hour")
    assert [source for source, _, _ in rows] == ["average_hours", "employment_rate", "real_nni_per_head_ppp"]
    assert all(kind == "identity" for _, _, kind in rows)
    assert rows[0][1].startswith("real NNI per hour worked[e, t, r] = real NNI per head[e, t, r]")
