"""
Test: the CBox's metadata application profile (stage 2; Appendix A, section A.3).

What this checks
    - data/knowledge_graph/metadata_profile.csv has one rule for each column
      of controlled_vocabulary.csv, and nothing else (approved by Lavan,
      30 Nov 2026, review Sheet tab "Profile (B.3)").
    - Every term in controlled_vocabulary.csv follows the rules: required
      facts present, at most one value where one is allowed, allowed values
      only. Series codes are checked here only, not in the RDF (decision P2).
    - cbox.ttl conforms to the SHACL shapes in rdf/profile.ttl, which are
      built from the profile; every rule held in the RDF has a shape.
    - The shapes catch a term that breaks each kind of rule.
    - Written by, checked by and status are separate fields with standard
      names (dcterms:creator, dcterms:contributor, adms:status; decision P1),
      not a sentence.

Why it matters
    A profile is a written rule that a program checks. Without the test, a
    term could lose its definition, gain a second parent or carry a status
    nobody approved, and nothing would say so.

Chapter: Appendix A (planned), section A.3. Runs on every change.
"""

import csv
import importlib.util
import re
from pathlib import Path

import pytest
from pyshacl import validate
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import DCTERMS, SH, SKOS

ROOT = Path(__file__).parent.parent
FOLDER = ROOT / "data" / "knowledge_graph"

spec = importlib.util.spec_from_file_location("build_boxes_rdf", ROOT / "tools" / "build_boxes_rdf.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def read(name):
    with open(FOLDER / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


PROFILE = read("metadata_profile.csv")
TERMS = read("controlled_vocabulary.csv")
CBOX = Graph().parse(FOLDER / "rdf" / "cbox.ttl")
SHAPES = Graph().parse(FOLDER / "rdf" / "profile.ttl")


def values(term, element):
    if element in {"altLabel", "hiddenLabel", "related", "broader", "exactMatch", "series"}:
        return tool.split(term[element])
    return [term[element]] if term[element].strip() else []


def applies(rule, term):
    return rule["applies_to"] == "all" or term["scheme"] in tool.split(rule["applies_to"])


def test_one_rule_per_column_of_the_vocabulary():
    with open(FOLDER / "controlled_vocabulary.csv", encoding="utf-8", newline="") as file:
        columns = next(csv.reader(file))
    assert [rule["element"] for rule in PROFILE] == columns
    for rule in PROFILE:
        assert rule["required"] in {"yes", "no"}, rule["element"]
        assert rule["max_count"] in {"1", "any"}, rule["element"]


def test_every_term_follows_the_profile_in_the_csv():
    ids = {term["id"] for term in TERMS}
    for term in TERMS:
        for rule in PROFILE:
            found = values(term, rule["element"])
            where = (term["id"], rule["element"])
            if rule["required"] == "yes" and applies(rule, term):
                assert found, where
            if not applies(rule, term):
                assert not found, where           # e.g. series only for measures
            if rule["max_count"] == "1":
                assert len(found) <= 1, where
        assert re.fullmatch(r"[a-z0-9_]+", term["id"])
        assert term["scheme"] in tool.SCHEMES
        assert term["definition"].rstrip().endswith(".")
        assert all(other in ids for other in values(term, "broader") + values(term, "related"))
        assert term["writtenBy"] == "vertical domain expert"
        assert term["checkedBy"] == "horizontal domain expert"
        assert term["status"] in tool.STATUS
        assert term["created"] <= term["modified"]
        if term["hiddenLabel"]:
            assert term["scopeNote"], term["id"]


def conforms(data):
    ok, _, report = validate(data, shacl_graph=SHAPES, inference="none")
    return ok, report


def test_cbox_conforms_to_the_profile():
    ok, report = conforms(CBOX)
    assert ok, report


def test_every_rule_held_in_the_rdf_has_a_shape():
    paths = set(SHAPES.objects(None, SH.path))
    for rule in PROFILE:
        if rule["element"] in tool.NOT_IN_RDF:
            continue
        assert tool.curie(rule["rdf_property"]) in paths, rule["element"]


def test_roles_and_status_are_fields_not_a_sentence():
    concept = tool.CB["gni_per_head_ppp"]
    assert not list(CBOX.objects(concept, SKOS.editorialNote))
    assert CBOX.value(concept, DCTERMS.creator) == tool.ROLES["vertical domain expert"]
    assert CBOX.value(concept, DCTERMS.contributor) == tool.ROLES["horizontal domain expert"]
    assert CBOX.value(concept, tool.ADMS.status) == tool.STATUS["approved"]


def broken_copy(change):
    graph = Graph()
    for triple in CBOX:
        graph.add(triple)
    change(graph)
    return graph


GDP, CHINA = tool.CB["gdp"], tool.CB["china"]
BREAKS = {
    "no definition": lambda g: g.remove((GDP, SKOS.definition, None)),
    "two parents": lambda g: g.add((GDP, SKOS.broader, tool.CB["gni"])),
    "status nobody approved": lambda g: g.set((GDP, tool.ADMS.status, URIRef("http://purl.org/adms/status/Withdrawn"))),
    "an economy without its code": lambda g: g.remove((CHINA, SKOS.notation, None)),
    "changed before it was created": lambda g: g.set((GDP, DCTERMS.modified, Literal("2026-01-01", datatype=tool.XSD.date))),
    "hidden label without a scope note": lambda g: g.add((CHINA, SKOS.hiddenLabel, Literal("PRC", lang="en"))),
    "identifier with capitals": lambda g: [g.add((tool.CB["Bad_Id"], p, o)) for p, o in g.predicate_objects(CHINA)],
    "definition that is not a sentence": lambda g: g.set((GDP, SKOS.definition, Literal("gross domestic product", lang="en"))),
}


@pytest.mark.parametrize("name", BREAKS)
def test_the_shapes_catch_each_kind_of_break(name):
    ok, _ = conforms(broken_copy(BREAKS[name]))
    assert not ok, name


def test_glossary_counts_of_the_concept_schemes():
    """The glossary's Concept scheme entry names the schemes and their sizes (Lavan, 30 Nov 2026; five since A6)."""
    with open(ROOT / "data" / "glossary.csv", encoding="utf-8", newline="") as file:
        entry = next(row for row in csv.DictReader(file) if row["term"] == "Concept scheme")
    count = {scheme: sum(t["scheme"] == scheme for t in TERMS) for scheme in tool.SCHEMES}
    assert (f"five concept schemes: measures ({count['measure']} terms), economies ({count['economy']}), "
            f"input flags ({count['input_flag']}), concepts ({count['concept']}) and vague comparison "
            f"choices ({count['comparison_choice']})") in entry["in_this_book"]
