"""
Test: the knowledge graph in a vector database, Weaviate (Chapter 16, section 16.8).

What this checks
    Without a server:
    - each passage is stored with Chapter 7's metadata and Chapter 8's two
      filter fields;
    - the Weaviate filter has the same conditions as Chapter 8's Chroma
      filter;
    - each concept record links the same passages as competency question 1
      (16.6) finds in the RDF;
    - object ids are fixed, so the same passage always gets the same id.
    With a Weaviate server at localhost (skipped where none is running):
    - all 57 passages and 65 concepts are stored (63 before 17 Dec 2026);
    - Weaviate ranks passages as Chapter 4's exact search does, on all 32
      definition questions (as Chroma does in test 7.6);
    - with Chapter 8's filters, Weaviate agrees with an exact search of the
      passages that pass them, in both use modes;
    - each concept's links in Weaviate give the passages of question 1.

Why it matters
    A second vector database must give the same passages as the first, or
    the book's measured results would depend on the database chosen.

Chapter: 16, section 16.8. Runs on every change; the
server tests run only where a Weaviate server is running (Docker).
"""

import pytest

pytest.importorskip("weaviate")

from ragbook.ch16_competency_questions import defining_and_discussing, load_boxes  # noqa: E402
from ragbook.ch16_weaviate import (  # noqa: E402
    PASSAGE_FIELDS, build_store, compare_with_exact, compare_with_filtered_exact, concept_passages,
    concept_records, connect, object_id, passage_properties, search_store, weaviate_filter)
from ragbook.ch02_minimal_pipeline import load_corpus  # noqa: E402
from ragbook.ch03_keyword_search import load_questions  # noqa: E402
from ragbook.ch04_semantic_search import load_embeddings  # noqa: E402
from ragbook.ch08_filters import USE_MODES  # noqa: E402

PASSAGES = load_corpus()
QUESTIONS = load_questions()
RECORDS = concept_records()


def conditions(where):
    """A Weaviate filter as a list of (field, operator, value), in order."""
    if hasattr(where, "filters"):
        return [condition for part in where.filters for condition in conditions(part)]
    return [(where.target, where.operator.value, where.value)]


# Without a server

def test_every_passage_has_the_metadata_and_filter_fields():
    for passage in PASSAGES:
        properties = passage_properties(passage)
        assert sorted(properties) == sorted(PASSAGE_FIELDS)
        assert properties["passage_id"] == passage["id"]


def test_weaviate_filter_examples():
    assert conditions(weaviate_filter("commercial", [])) == [("licence_class", "Equal", "open")]
    withheld = [{"id": "sna08-2.144", "filter": "edition"}, {"id": "imf-x", "filter": "licence"}]
    assert conditions(weaviate_filter("non-commercial", withheld)) == [
        ("licence_class", "Equal", "open"), ("licence_class", "Equal", "non-commercial"),
        ("licence_class", "Equal", "quotation only"), ("passage_id", "NotEqual", "sna08-2.144")]


def test_concept_records_link_the_passages_of_question_1():
    graph = load_boxes()
    assert len(RECORDS) == 65           # 63 since A6; two measures added on 17 Dec 2026
    for record in RECORDS:
        expected = defining_and_discussing(graph, record["concept_id"])
        assert {link: record[link] for link in expected} == expected, record["concept_id"]


def test_object_ids_are_fixed():
    assert object_id("sna08-2.144") == object_id("sna08-2.144")
    assert object_id("sna08-2.144") != object_id("sna25-3.145")


# With a Weaviate server

@pytest.fixture(scope="module")
def store():
    try:
        client = connect()
    except Exception as error:   # no server: Docker not running, or not installed
        pytest.skip(f"no Weaviate server at localhost: {error}")
    if not client.is_ready():
        client.close()
        pytest.skip("Weaviate server not ready")
    yield build_store(client)
    client.close()


def test_store_holds_every_passage_and_concept(store):
    collection, concepts, semantic_index, questions = store
    assert len(collection) == 57
    assert len(concepts) == 65


def test_search_store_example(store):
    collection, concepts, semantic_index, questions = store
    question = "What is consumption of fixed capital?"
    results = search_store(collection, semantic_index.embed_question(question))
    assert [result["id"] for result in results] == ["esa10-3.139", "sna08-2.144", "sna25-A4.59"]
    assert results[0]["similarity"] == pytest.approx(0.816, abs=0.001)
    assert results[0]["reference"] == "para. 3.139 (first part)"


def test_weaviate_agrees_with_exact_search(store):
    collection, concepts, semantic_index, questions = store
    assert compare_with_exact(collection, semantic_index, questions) == (32, [])


def test_weaviate_agrees_with_filtered_exact_search(store):
    collection, concepts, semantic_index, questions = store
    saved = load_embeddings()
    for use_mode in USE_MODES:
        same, different = compare_with_filtered_exact(collection, PASSAGES, saved, QUESTIONS, use_mode)
        assert (same, different) == (len(QUESTIONS), []), use_mode


def test_concept_links_give_the_passages_of_question_1(store):
    collection, concepts, semantic_index, questions = store
    for record in RECORDS:
        assert concept_passages(concepts, record["concept_id"]) == {
            "defined_in": record["defined_in"], "discussed_in": record["discussed_in"]}, record["concept_id"]
