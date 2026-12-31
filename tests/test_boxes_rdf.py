"""
Test: the three boxes as RDF (gate A4c, Chapter 16).

What this checks
    - data/knowledge_graph/rdf/*.ttl are exactly what tools/build_boxes_rdf.py
      writes from the sources.
    - The ABox, with the TBox and CBox, passes the SHACL shapes: evidence on
      every fact, and the kinds of subject and object each relation allows;
      and the shapes do catch a fact that breaks them.
    - One governance record per box, in the strict order (the TBox builds on
      the CBox, the ABox on the TBox), each with a title, version, licence
      (CC BY 4.0), maker (Lavan Mahadeva Limited) and date.
    - Every concept scheme has a title (Talisman's validator warned on
      28 Nov 2026 when it had none); every concept is in one scheme.
    - The exports follow the sources, not the values kept for the book.

Why it matters
    The RDF is what other tools, Talisman's validator among them, read. It
    must say what the sources say, and the rules our tests check must hold
    in it too.

Chapter: 16. Runs on every change.
"""

import importlib.util
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import DCTERMS, FOAF, OWL, RDF, SKOS

ROOT = Path(__file__).parent.parent
RDF_FOLDER = ROOT / "data" / "knowledge_graph" / "rdf"

spec = importlib.util.spec_from_file_location("build_boxes_rdf", ROOT / "tools" / "build_boxes_rdf.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def load(*names):
    graph = Graph()
    for name in names:
        graph.parse(RDF_FOLDER / f"{name}.ttl")
    return graph


CBOX, TBOX, ABOX, SHAPES = load("cbox"), load("tbox"), load("abox"), load("shapes")


def test_rebuild_is_identical(tmp_path):
    tool.main(tmp_path)
    for name in tool.BUILDERS:
        assert (tmp_path / name).read_bytes() == (RDF_FOLDER / name).read_bytes(), name


def conforms(data):
    ok, _, report = validate(data, shacl_graph=SHAPES, ont_graph=TBOX, inference="none")
    return ok, report


def test_abox_passes_the_shapes():
    ok, report = conforms(CBOX + TBOX + ABOX)
    assert ok, report


def test_shapes_catch_a_wrong_kind_and_a_missing_evidence():
    broken = CBOX + TBOX + ABOX
    broken.add((tool.AB["SNA08"], tool.TB["member_of"], tool.CB["euro_area"]))   # a manual is no member
    statement = URIRef(tool.AB + "fact/999")
    broken.add((statement, RDF.type, RDF.Statement))
    broken.add((statement, RDF.subject, tool.CB["gdp"]))
    broken.add((statement, RDF.predicate, tool.TB["defined_in"]))
    broken.add((statement, RDF.object, tool.AB["passage/esa10-8.89"]))
    ok, report = conforms(broken)
    assert not ok
    assert "member_of" in report and "evidence" in report


def test_one_record_per_box_in_order():
    records = {}
    for name, _, builds_on in tool.BOXES:
        record = tool.box(name)
        assert (record, RDF.type, OWL.Ontology) in CBOX
        for prop in [DCTERMS.title, OWL.versionInfo, DCTERMS.issued]:
            assert CBOX.value(record, prop) is not None, (name, prop)
        assert CBOX.value(record, DCTERMS.license) == URIRef("https://creativecommons.org/licenses/by/4.0/")
        maker = CBOX.value(record, DCTERMS.creator)
        assert CBOX.value(maker, FOAF.name) == Literal("Lavan Mahadeva Limited")
        records[name] = CBOX.value(record, DCTERMS.requires)
    assert records == {"cbox": None, "tbox": tool.box("cbox"), "abox": tool.box("tbox")}
    # The governance records are kept in the CBox only.
    for graph in [TBOX, ABOX]:
        assert not list(graph.subjects(RDF.type, OWL.Ontology))


def test_every_scheme_has_a_title_and_every_concept_one_scheme():
    schemes = set(CBOX.subjects(RDF.type, SKOS.ConceptScheme))
    assert len(schemes) == 5            # comparison_choice added at A6 (decision 2, 9 Dec 2026)
    for scheme in schemes:
        # Title (warning of 28 Nov); publisher, created and modified (info notes of 29 Nov).
        for prop in [DCTERMS.title, DCTERMS.publisher, DCTERMS.created, DCTERMS.modified]:
            assert CBOX.value(scheme, prop) is not None, (scheme, prop)
    concepts = set(CBOX.subjects(RDF.type, SKOS.Concept))
    assert len(concepts) == 65          # 63 since A6; two measures added on 17 Dec 2026
    for concept in concepts:
        assert len(list(CBOX.objects(concept, SKOS.inScheme))) == 1, concept
        assert len(list(CBOX.objects(concept, SKOS.prefLabel))) == 1, concept


def test_counts_in_the_abox():
    # 125 typed facts, 57 generated from_manual facts (decision 3), 15 generated
    # built_from facts (decision 15), all as of 17 Dec 2026
    assert len(list(ABOX.subjects(RDF.type, RDF.Statement))) == 125 + 57 + 15
    kinds = {"Concept", "Measure", "Manual", "Economy"}
    typed = {s for k in kinds for s in ABOX.subjects(RDF.type, tool.TB[k])}
    assert len(typed) == 68            # 66 since A6; two measures added on 17 Dec 2026
    assert len(list(ABOX.subjects(RDF.type, tool.TB["Passage"]))) == 57


def test_exports_follow_the_sources_not_the_values_kept_for_the_book():
    cfc = tool.CB["consumption_of_fixed_capital"]
    assert (cfc, SKOS.altLabel, Literal("depreciation (2025 SNA)", lang="en")) in CBOX
    assert (tool.CB["chained_dollars"], SKOS.related, tool.CB["chain_linking"]) in CBOX
    everything = CBOX + TBOX + ABOX
    assert not any("depreciation_2025" in str(term) for triple in everything for term in triple)
    assert (tool.CB["price_level_index"], SKOS.prefLabel, Literal("price level index (PPP)", lang="en")) in CBOX


def test_facets_of_the_measures():
    aggregate = tool.CB["facet/aggregate"]
    with_aggregate = set(CBOX.subjects(aggregate, None))
    assert len(with_aggregate) == 10
    assert CBOX.value(tool.CB["real_gdp_growth"], tool.CB["facet/priceBasis"]) == Literal("volume", lang="en")
    assert CBOX.value(tool.CB["gdp_per_head_ppp"], aggregate) == tool.CB["gdp"]
    assert CBOX.value(tool.CB["population_total"], aggregate) is None


def test_the_table_of_facts_in_the_book_is_correct():
    """The number of facts of each kind printed in 16.7.1 is the number in the ABox."""
    text = (ROOT / "book" / "ch16_knowledge_graph.md").read_text(encoding="utf-8")
    table = text.split("| Relation | Facts | Used in |")[1].split("\n\n")[0].splitlines()[2:]
    printed = {}
    for line in table:
        relation, count = [cell.strip() for cell in line.strip("|").split("|")[:2]]
        printed[relation] = int(count)
    counted = {}
    for statement in ABOX.subjects(RDF.type, RDF.Statement):
        relation = str(ABOX.value(statement, RDF.predicate)).rsplit("/", 1)[-1].rsplit("#", 1)[-1]
        counted[relation] = counted.get(relation, 0) + 1
    assert printed == counted
