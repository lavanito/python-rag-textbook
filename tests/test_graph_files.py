"""
Test: the knowledge graph's files are generated from the three boxes' sources
(gate A4c, option b2, Lavan, 29 November 2026).

What this checks
    - entities.csv and triples.csv are exactly what tools/build_graph_files.py
      writes from the CBox sources (controlled_vocabulary.csv, thesaurus.csv)
      and the ABox sources (abox_entities.csv, abox_facts.csv), byte for byte,
      so Chapter 5's code, the router and the book's counts stay unchanged.
    - Each value kept for the book (book_compatibility.csv) has a reason and
      still differs from what the sources give; the build stops otherwise.
    - The thesaurus links and the vocabulary's `related` column agree, both
      ways; each link has evidence.
    - The first taxonomy: one parent at most, no loops, parents in the
      vocabulary.
    - Hidden labels come with the scope note that says why.

Why it matters
    A concept, its names and its links are written once, in the CBox; facts
    once, in the ABox. Generated files cannot drift from them.

Chapter: Appendix A (planned). Runs on every change.
"""

import csv
import importlib.util
from pathlib import Path

from ragbook.ch01_python_basics import load_passages

ROOT = Path(__file__).parent.parent
FOLDER = ROOT / "data" / "knowledge_graph"
PASSAGES = {p["id"] for p in load_passages(ROOT / "data" / "corpus" / "passages.jsonl")}

spec = importlib.util.spec_from_file_location("build_graph_files", ROOT / "tools" / "build_graph_files.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def read(name):
    with open(FOLDER / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


VOCABULARY = {row["id"]: row for row in read("controlled_vocabulary.csv")}
CONCEPTS = {i: t for i, t in VOCABULARY.items() if t["scheme"] == "concept"}


def test_generated_files_are_identical(tmp_path):
    tool.main(FOLDER, tmp_path)
    for name in ["entities.csv", "triples.csv"]:
        assert (tmp_path / name).read_bytes() == (FOLDER / name).read_bytes(), name


def test_each_kept_value_has_a_reason_and_is_still_a_difference():
    for change in read("book_compatibility.csv"):
        assert change["file"] in {"entities.csv", "triples.csv"}
        assert change["reason"].strip() and "A6" in change["reason"], change
        assert change["generated"] != change["source"], change


def test_vocabulary_entities_take_their_names_from_the_vocabulary_only():
    entities = read("abox_entities.csv")
    kept = {c["key"] for c in read("book_compatibility.csv") if c["file"] == "entities.csv"}
    for entity in entities:
        if entity["id"] in VOCABULARY:
            assert not entity["label"] and not entity["aliases"], entity["id"]
        elif entity["type"] == "Concept":
            assert entity["id"] in kept, f"{entity['id']}: a concept belongs in the vocabulary"
    in_graph = {e["id"] for e in entities}
    # Every concept of the vocabulary is an entity of the graph, except the taxonomy's top concept.
    assert set(CONCEPTS) - in_graph == {"national_accounts_aggregate"}


def test_thesaurus_links_and_related_column_agree():
    links = read("thesaurus.csv")
    pairs = set()
    for link in links:
        assert link["relation"] == "related"
        assert link["concept"] in CONCEPTS and link["other"] in CONCEPTS, link
        assert link["evidence"] == "author" or link["evidence"] in PASSAGES, link
        pairs |= {(link["concept"], link["other"]), (link["other"], link["concept"])}
    in_column = {(i, other) for i, t in VOCABULARY.items()
                 for other in tool.split(t["related"])}
    assert in_column == pairs


def test_first_taxonomy_has_one_parent_and_no_loops():
    for i, term in VOCABULARY.items():
        parents = tool.split(term["broader"])
        assert len(parents) <= 1, i
        seen = {i}
        while parents:
            assert parents[0] in VOCABULARY and parents[0] not in seen, i
            seen.add(parents[0])
            parents = tool.split(VOCABULARY[parents[0]]["broader"])
    children = sorted(i for i, t in VOCABULARY.items() if t["broader"] == "national_accounts_aggregate")
    assert children == ["gdp", "gni", "gnp", "ndp", "nni"]


def test_hidden_labels_say_why():
    for i, term in VOCABULARY.items():
        if term["hiddenLabel"]:
            assert "search names only" in term["scopeNote"] and "A6" in term["scopeNote"], i


def test_facts_and_links_cover_every_triple_once():
    facts = [int(r["row"]) for r in read("abox_facts.csv")]
    links = [int(r["row"]) for r in read("thesaurus.csv")]
    kept = {int(c["key"]) for c in read("book_compatibility.csv")
            if c["file"] == "triples.csv" and c["source"] == "" and c["column"] == "subject"}
    rows = facts + links + sorted(kept)
    assert sorted(rows) == list(range(1, len(read("triples.csv")) + 1))


def test_measure_facets_as_approved():
    # Approved by Lavan, 29 Nov 2026 (review Sheet, tab "Facets").
    allowed = {"denominator": {"total", "per head", "per hour worked"},
               "priceBasis": {"current PPPs", "constant PPPs", "volume", "current US dollars"},
               "form": {"level", "growth", "growth split into parts"}}
    facets = read("measure_facets.csv")
    measures = {i for i, t in VOCABULARY.items() if t["scheme"] == "measure"}
    assert sorted(r["id"] for r in facets) == sorted(measures)
    in_grid = [r for r in facets if r["aggregate"]]
    assert len(in_grid) == 8
    for row in facets:
        if not row["aggregate"]:
            assert not (row["denominator"] or row["priceBasis"] or row["form"]), row["id"]
            assert row["note"].startswith("outside the grid"), row["id"]
            continue
        assert VOCABULARY[row["aggregate"]]["broader"] == "national_accounts_aggregate", row["id"]
        for facet, values in allowed.items():
            assert row[facet] in values, (row["id"], facet)
    # The two checked on 29 Nov: GDP per head is at current PPPs; real GDP growth uses no PPPs.
    by_id = {r["id"]: r for r in facets}
    assert by_id["gdp_per_head_ppp"]["priceBasis"] == "current PPPs"
    assert by_id["real_gdp_growth"]["priceBasis"] == "volume"
