"""
Chapter 16, section 16.8: using the knowledge graph in a vector database (Weaviate).

What this file does
    Stores the 57 passages in Weaviate, a vector database that runs as a
    separate server, with Chapter 4's saved embeddings and the metadata
    Chapter 7 stored in Chroma. Stores the 65 terms of the controlled
    vocabulary as a second collection, each linked to the passages that
    define or discuss it (the ABox facts defined_in and discussed_in).
    Checks that Weaviate ranks passages as Chapter 4's exact search does,
    and applies Chapter 8's licence and edition filters inside Weaviate.

Inputs
    The corpus, the question bank and the saved embeddings
    (data/embeddings/); data/knowledge_graph/controlled_vocabulary.csv and
    abox_facts.csv. A Weaviate server, run in Docker, at localhost:8080
    (HTTP) and localhost:50051 (gRPC).

Outputs
    Two Weaviate collections, Passage and Concept (kept by the server, not
    in this repository; rebuilt from data/ when needed); ranked passages;
    the passages linked to a concept.

Used by
    Nothing yet. Chapter 16, section 16.8.

Uses
    Chapter 2 (load_corpus); Chapter 3 (load_questions); Chapter 4
    (SemanticIndex, load_embeddings); Chapter 5 (saved_question_embedder);
    Chapter 7 (METADATA_FIELDS); Chapter 8 (USE_MODES, filter_passages).
    weaviate-client, the Python client for Weaviate; Python's csv module.

Run the worked example
    Start the server first (16.8 gives the Docker command), then
        python -m ragbook.ch16_weaviate
    It reads the saved embeddings, so it needs no model and no internet.
"""

import csv
from pathlib import Path

import numpy as np

from ragbook.ch02_minimal_pipeline import load_corpus
from ragbook.ch03_keyword_search import load_questions
from ragbook.ch04_semantic_search import SemanticIndex, load_embeddings
from ragbook.ch05_hybrid_search import saved_question_embedder
from ragbook.ch07_vector_store import METADATA_FIELDS
from ragbook.ch08_filters import USE_MODES, filter_passages

GRAPH_FOLDER = Path(__file__).parent.parent / "data" / "knowledge_graph"

PASSAGES = "Passage"
CONCEPTS = "Concept"

# Chapter 7's metadata, and the two fields Chapter 8 adds for its filters.
PASSAGE_FIELDS = ["passage_id", "text"] + METADATA_FIELDS + ["licence_class"]
# Fields compared whole, never split into words, so that a filter on
# "quotation only" matches that value and nothing else.
WHOLE_VALUE_FIELDS = {"passage_id", "source_code", "licence_class"}

CONCEPT_FIELDS = ["concept_id", "scheme", "pref_label", "alt_labels", "definition", "status"]
LINKS = ["defined_in", "discussed_in"]


# ---------------------------------------------------------------------------
# 16.8  Connecting to the server
# ---------------------------------------------------------------------------

def connect(host="localhost", port=8080, grpc_port=50051):
    """
    Connect to a Weaviate server running on this computer.

    Unlike Chroma, Weaviate does not run inside this Python program: the
    server is a separate program, here run in Docker. The client talks to
    it over HTTP and gRPC. Close the client when done (client.close()).

    Example:
        client = connect()
        client.is_ready()
        returns True when the server is running
    """
    import weaviate

    return weaviate.connect_to_local(host=host, port=port, grpc_port=grpc_port)


def object_id(item_id):
    """
    A fixed Weaviate object id made from a passage or concept id, so the
    same item always gets the same object id.

    Example:
        object_id("sna08-2.144") == object_id("sna08-2.144")
        returns True
    """
    from weaviate.util import generate_uuid5

    return generate_uuid5(item_id)


# ---------------------------------------------------------------------------
# 16.8  The passages, with their embeddings and metadata
# ---------------------------------------------------------------------------

def passage_properties(passage):
    """
    The fields stored with one passage in Weaviate.

    Example:
        passage_properties(load_corpus()[0])["source_code"]
        returns "SNA08"
    """
    properties = {field: passage[field] for field in METADATA_FIELDS + ["text", "licence_class"]}
    properties["passage_id"] = passage["id"]
    return properties


def store_passages(client, passages, embeddings, name=PASSAGES):
    """
    Put passages and their embeddings into a new Weaviate collection.

    A collection with the same name is deleted first, so the database always
    matches the corpus. The embeddings are given ("self_provided"), so
    Weaviate needs no model of its own. Similarity is cosine, as in
    Chapter 4.

    Example:
        collection = store_passages(client, passages, embeddings)
        len(collection)
        returns 57
    """
    from weaviate.classes.config import Configure, DataType, Property, Tokenization, VectorDistances
    from weaviate.classes.data import DataObject

    if client.collections.exists(name):
        client.collections.delete(name)
    properties = []
    for field in PASSAGE_FIELDS:
        tokenization = Tokenization.FIELD if field in WHOLE_VALUE_FIELDS else Tokenization.WORD
        properties.append(Property(name=field, data_type=DataType.TEXT, tokenization=tokenization))
    collection = client.collections.create(
        name,
        properties=properties,
        vector_config=Configure.Vectors.self_provided(
            vector_index_config=Configure.VectorIndex.hnsw(distance_metric=VectorDistances.COSINE)),
    )
    objects = [DataObject(properties=passage_properties(passage),
                          vector=embeddings[passage["id"]].tolist(),
                          uuid=object_id(passage["id"]))
               for passage in passages]
    result = collection.data.insert_many(objects)
    if result.has_errors:
        raise RuntimeError(f"Weaviate refused {len(result.errors)} passages: {result.errors}")
    return collection


def search_store(collection, question_vector, how_many=3, filters=None):
    """
    Return the stored passages closest to a question's embedding, closest
    first, each as a dictionary with its id, text, metadata and similarity.

    Weaviate reports a distance: 1 minus the cosine similarity, as Chroma
    does. It is turned back into a similarity so it can be compared with
    Chapter 4. Filters, if given, are checked before the ranking.

    Example:
        search_store(collection, question_vector)[0]["id"]
        returns the closest passage's id
    """
    from weaviate.classes.query import MetadataQuery

    answer = collection.query.near_vector(
        near_vector=np.asarray(question_vector).tolist(),
        limit=how_many,
        filters=filters,
        return_metadata=MetadataQuery(distance=True),
    )
    results = []
    for item in answer.objects:
        result = dict(item.properties)
        result["id"] = result["passage_id"]
        result["similarity"] = 1 - item.metadata.distance
        results.append(result)
    return results


def compare_with_exact(collection, semantic_index, questions, how_many=3):
    """
    For each question, compare Weaviate's top passages with Chapter 4's
    exact ranking, as Chapter 7 does for Chroma.

    Returns the number of questions with the same passages in the same
    order, and the ids of any that differ.

    Example:
        compare_with_exact(collection, semantic_index, questions)
        returns (32, []) when the two always agree
    """
    same = 0
    different = []
    for question in questions:
        exact_ids = [passage["id"] for passage in semantic_index.rank(question["question"], how_many)]
        vector = semantic_index.embed_question(question["question"])
        weaviate_ids = [result["id"] for result in search_store(collection, vector, how_many)]
        if weaviate_ids == exact_ids:
            same += 1
        else:
            different.append(question["id"])
    return same, different


# ---------------------------------------------------------------------------
# 16.8  Chapter 8's filters inside Weaviate
# ---------------------------------------------------------------------------

def weaviate_filter(use_mode, withheld):
    """
    Turn the use mode and the edition filter's withheld passages into a
    Weaviate filter, as chroma_filter does for Chroma in Chapter 8.

    The licence condition keeps the licence classes the use mode allows;
    the edition condition leaves out the passages the edition filter
    withheld.

    Example:
        weaviate_filter("commercial", [])
        returns a filter that keeps passages whose licence_class is "open"
    """
    from weaviate.classes.query import Filter

    licence = Filter.any_of([Filter.by_property("licence_class").equal(licence_class)
                             for licence_class in USE_MODES[use_mode]])
    edition_ids = [record["id"] for record in withheld if record["filter"] == "edition"]
    if not edition_ids:
        return licence
    return Filter.all_of([licence] + [Filter.by_property("passage_id").not_equal(passage_id)
                                      for passage_id in edition_ids])


def compare_with_filtered_exact(collection, passages, saved, questions, use_mode, how_many=3):
    """
    For each question, compare Weaviate's filtered top passages with an
    exact semantic ranking of the passages that pass the same filters, as
    Chapter 8 does for Chroma.

    Returns the number of questions that agree and the ids of any that do not.
    """
    same = 0
    different = []
    for question in questions:
        kept, withheld = filter_passages(passages, question["question"], use_mode)
        vector = saved[question["id"]]
        index = SemanticIndex(kept, [saved[p["id"]] for p in kept], lambda text: vector)
        exact_ids = [p["id"] for p in index.rank(question["question"], how_many)]
        filters = weaviate_filter(use_mode, withheld)
        weaviate_ids = [r["id"] for r in search_store(collection, vector, how_many, filters)]
        if weaviate_ids == exact_ids:
            same += 1
        else:
            different.append(question["id"])
    return same, different


# ---------------------------------------------------------------------------
# 16.8  The concepts, linked to their passages
# ---------------------------------------------------------------------------

def read_csv(name, folder=GRAPH_FOLDER):
    with open(Path(folder) / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def concept_records(folder=GRAPH_FOLDER):
    """
    One record per term of the controlled vocabulary: its fields, and the
    passages that define or discuss it, from the ABox facts.

    Example:
        nni = next(r for r in concept_records() if r["concept_id"] == "nni")
        nni["defined_in"]
        returns ["sna08-2.144", "sna25-3.145"]
    """
    facts = read_csv("abox_facts.csv", folder)
    records = []
    for term in read_csv("controlled_vocabulary.csv", folder):
        record = {
            "concept_id": term["id"],
            "scheme": term["scheme"],
            "pref_label": term["prefLabel"],
            "alt_labels": [label.strip() for label in term["altLabel"].split("|") if label.strip()],
            "definition": term["definition"],
            "status": term["status"],
        }
        for link in LINKS:
            record[link] = sorted(fact["object"] for fact in facts
                                  if fact["subject"] == term["id"] and fact["relation"] == link)
        records.append(record)
    return records


def store_concepts(client, records, name=CONCEPTS, passages_name=PASSAGES):
    """
    Put the vocabulary's terms into a second collection, each linked to its
    passages in the passage collection (Weaviate cross-references).

    The concepts are found by id and by their links, not by meaning, so
    they are stored without embeddings.

    Example:
        collection = store_concepts(client, concept_records())
        len(collection)
        returns 60
    """
    from weaviate.classes.config import Configure, DataType, Property, ReferenceProperty, Tokenization
    from weaviate.classes.data import DataObject

    if client.collections.exists(name):
        client.collections.delete(name)
    properties = [Property(name="concept_id", data_type=DataType.TEXT, tokenization=Tokenization.FIELD),
                  Property(name="scheme", data_type=DataType.TEXT, tokenization=Tokenization.FIELD),
                  Property(name="pref_label", data_type=DataType.TEXT),
                  Property(name="alt_labels", data_type=DataType.TEXT_ARRAY),
                  Property(name="definition", data_type=DataType.TEXT),
                  Property(name="status", data_type=DataType.TEXT, tokenization=Tokenization.FIELD)]
    collection = client.collections.create(
        name,
        properties=properties,
        references=[ReferenceProperty(name=link, target_collection=passages_name) for link in LINKS],
        vector_config=Configure.Vectors.self_provided(),
    )
    objects = []
    for record in records:
        links = {link: [object_id(passage_id) for passage_id in record[link]]
                 for link in LINKS if record[link]}
        objects.append(DataObject(properties={field: record[field] for field in CONCEPT_FIELDS},
                                  uuid=object_id(record["concept_id"]),
                                  references=links or None))
    result = collection.data.insert_many(objects)
    if result.has_errors:
        raise RuntimeError(f"Weaviate refused {len(result.errors)} concepts: {result.errors}")
    return collection


def concept_passages(collection, concept_id):
    """
    The passages that define a concept, and those that only discuss it,
    read from the concept's links in Weaviate (competency question 1, 16.6).

    Example:
        concept_passages(concepts, "nni")
        returns {"defined_in": ["sna08-2.144", "sna25-3.145"],
                 "discussed_in": ["esa10-8.94"]}
    """
    from weaviate.classes.query import QueryReference

    item = collection.query.fetch_object_by_id(
        object_id(concept_id),
        return_references=[QueryReference(link_on=link, return_properties=["passage_id"])
                           for link in LINKS],
    )
    found = {}
    for link in LINKS:
        linked = (item.references or {}).get(link)
        found[link] = sorted(passage.properties["passage_id"] for passage in linked.objects) if linked else []
    return found


# ---------------------------------------------------------------------------
# Worked example
# ---------------------------------------------------------------------------

def build_store(client):
    """
    Store the corpus and the concepts, and build Chapter 4's exact index
    from the same embeddings for comparison.

    Returns the passage collection, the concept collection, the semantic
    index and the questions.
    """
    passages = load_corpus()
    questions = load_questions()
    saved = load_embeddings()
    collection = store_passages(client, passages, saved)
    concepts = store_concepts(client, concept_records())
    vectors = [saved[passage["id"]] for passage in passages]
    semantic_index = SemanticIndex(passages, vectors, saved_question_embedder(questions, saved))
    return collection, concepts, semantic_index, questions


def main():
    client = connect()
    try:
        collection, concepts, semantic_index, questions = build_store(client)
        print(f"Passages stored: {len(collection)}; concepts stored: {len(concepts)}")
        same, different = compare_with_exact(collection, semantic_index, questions)
        print(f"Same top three as exact search: {same} of {len(questions)}; different: {different}")
        saved = load_embeddings()
        for use_mode in USE_MODES:
            same, different = compare_with_filtered_exact(collection, load_corpus(), saved, questions, use_mode)
            print(f"Filtered ({use_mode}): same as exact search for {same} of {len(questions)}; different: {different}")
        print("Passages linked to NNI:", concept_passages(concepts, "nni"))
    finally:
        client.close()


if __name__ == "__main__":
    main()
