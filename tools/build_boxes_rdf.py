"""
Write the knowledge graph's three boxes as RDF in Turtle (gate A4c, Appendix A).

Inputs (data/knowledge_graph/)
    controlled_vocabulary.csv, thesaurus.csv,
    measure_facets.csv, metadata_profile.csv   the CBox sources
    schema.json                                the TBox source
    abox_entities.csv, abox_facts.csv          the ABox sources
    data/corpus/passages.jsonl                 the passages facts point at

Outputs (data/knowledge_graph/rdf/)
    cbox.ttl     the CBox: one governance record per box (URI, title, version,
                 licence, maker, date, the box it builds on), the namespaces,
                 every concept as SKOS, in five concept schemes, and the four
                 facets of the measures (aggregate, denominator, price basis,
                 form; approved by Lavan, 29 Nov 2026)
    profile.ttl  the CBox's metadata application profile (stage 2) as SHACL
                 shapes, built from metadata_profile.csv (approved by Lavan,
                 30 Nov 2026): the facts every concept must carry, how many,
                 and which values are allowed
    tbox.ttl     the TBox: the schema as RDFS classes and properties
    shapes.ttl   SHACL shapes for the rules tests/test_knowledge_graph.py
                 checks: evidence on every fact, and the kinds of subject and
                 object each relation allows
    abox.ttl     the ABox: the entities with their kinds, and each fact both
                 as a triple and as a statement with its evidence and note

    The exports follow the sources, not the generated entities.csv and
    triples.csv: values kept there for the book (book_compatibility.csv) do
    not appear. So "depreciation (2025 SNA)" is an alternative label of
    consumption of fixed capital, and chained dollars is skos:related to
    chain-linked volume measures.

Run
    python tools/build_boxes_rdf.py

    tests/test_boxes_rdf.py fails if a rebuild differs from the files in the
    repository, if the shapes find a violation, or if the boxes are out of
    order. Talisman's SKOS validator runs on cbox.ttl on Lavan's laptop.

Licence of the vocabulary and the facts: CC BY 4.0, as the book text (code: MIT).
"""
import csv
import json
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace, URIRef
from rdflib.collection import Collection
from rdflib.namespace import DCTERMS, FOAF, OWL, RDF, RDFS, SH, SKOS, XSD

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "data" / "knowledge_graph"
OUT = FOLDER / "rdf"

BASE = "https://id.lavanito.com/governed-rag/"
CB = Namespace(BASE + "cbox/")
TB = Namespace(BASE + "tbox/")
AB = Namespace(BASE + "abox/")
SHP = Namespace(BASE + "tbox/shapes/")
MAKER = URIRef(BASE + "maker")
LICENCE = URIRef("https://creativecommons.org/licenses/by/4.0/")
PRF = Namespace(BASE + "cbox/profile/")
# The four facets of the measures (A.4), with their own prefix so the Turtle reads
# facet:aggregate, not ns1:aggregate (Lavan, 1 Dec 2026).
FACET = Namespace(BASE + "cbox/facet/")
ADMS = Namespace("http://www.w3.org/ns/adms#")
# Who wrote and who checked each term, as agents (decision P1, Lavan, 30 Nov 2026).
ROLES = {"vertical domain expert": URIRef(BASE + "role/vertical-domain-expert"),
         "horizontal domain expert": URIRef(BASE + "role/horizontal-domain-expert")}
# Status values from the ADMS status vocabulary (http://purl.org/adms/status/).
STATUS = {"approved": URIRef("http://purl.org/adms/status/Completed"),
          "draft": URIRef("http://purl.org/adms/status/UnderDevelopment")}
VERSION = "0.1.0"
ISSUED = "2026-11-29"

# One record per box, in the strict order: each box builds on the one before.
BOXES = [
    ("cbox", "Governed RAG CBox: controlled vocabulary, metadata application profiles, taxonomy and thesaurus", None),
    ("tbox", "Governed RAG TBox: classes and relations of the knowledge graph", "cbox"),
    ("abox", "Governed RAG ABox: entities and facts of the knowledge graph", "tbox"),
]
SCHEMES = {
    "measure": "Governed RAG measures: the NNI model's measures",
    "economy": "Governed RAG economies: the six economies and Ireland",
    "input_flag": "Governed RAG input flags: flags on the NNI model's inputs",
    "concept": "Governed RAG national accounts concepts",
    "comparison_choice": "Governed RAG vague comparison choices: the concepts a vague comparison is split into",
}
PREFIXES = {"cb": CB, "tb": TB, "ab": AB, "shp": SHP, "skos": SKOS, "dcterms": DCTERMS,
            "owl": OWL, "foaf": FOAF, "sh": SH, "adms": ADMS, "prf": PRF,
            "facet": FACET}


def read(name):
    with open(FOLDER / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def split(labels):
    return [part.strip() for part in labels.split("|") if part.strip()]


def new_graph():
    graph = Graph()
    for prefix, namespace in PREFIXES.items():
        graph.bind(prefix, namespace)
    return graph


def box(name):
    return URIRef(BASE + name + "/")


def vocabulary_ids():
    return {row["id"] for row in read("controlled_vocabulary.csv")}


def entity_uri(entity_id, in_vocabulary):
    """A concept of the vocabulary keeps its CBox URI; any other entity has an ABox URI."""
    return CB[entity_id] if entity_id in in_vocabulary else AB[entity_id]


def cbox():
    graph = new_graph()
    graph.add((MAKER, RDF.type, FOAF.Organization))
    graph.add((MAKER, FOAF.name, Literal("Lavan Mahadeva Limited")))
    for name, role in ROLES.items():
        graph.add((role, RDF.type, DCTERMS.Agent))
        graph.add((role, RDFS.label, Literal(name, lang="en")))
    for name, title, builds_on in BOXES:
        record = box(name)
        graph.add((record, RDF.type, OWL.Ontology))
        graph.add((record, DCTERMS.title, Literal(title, lang="en")))
        graph.add((record, OWL.versionInfo, Literal(VERSION)))
        graph.add((record, DCTERMS.license, LICENCE))
        graph.add((record, DCTERMS.creator, MAKER))
        graph.add((record, DCTERMS.issued, Literal(ISSUED, datatype=XSD.date)))
        graph.add((record, DCTERMS.source, URIRef("https://github.com/lavanito/python-rag-textbook")))
        if builds_on:
            graph.add((record, DCTERMS.requires, box(builds_on)))
    terms = read("controlled_vocabulary.csv")
    for scheme, title in SCHEMES.items():
        uri = CB["scheme/" + scheme]
        graph.add((uri, RDF.type, SKOS.ConceptScheme))
        graph.add((uri, DCTERMS.title, Literal(title, lang="en")))
        graph.add((uri, DCTERMS.isPartOf, box("cbox")))
        # Provenance, as Talisman's validator advises (info notes, 29 Nov 2026): the
        # publisher, the first term's date and the latest change.
        graph.add((uri, DCTERMS.publisher, MAKER))
        in_scheme = [t for t in terms if t["scheme"] == scheme]
        graph.add((uri, DCTERMS.created, Literal(min(t["created"] for t in in_scheme), datatype=XSD.date)))
        graph.add((uri, DCTERMS.modified, Literal(max(t["modified"] for t in in_scheme), datatype=XSD.date)))
    for term in terms:
        concept, scheme = CB[term["id"]], CB["scheme/" + term["scheme"]]
        graph.add((concept, RDF.type, SKOS.Concept))
        graph.add((concept, SKOS.inScheme, scheme))
        graph.add((concept, SKOS.prefLabel, Literal(term["prefLabel"], lang="en")))
        for column, prop in [("altLabel", SKOS.altLabel), ("hiddenLabel", SKOS.hiddenLabel)]:
            for label in split(term[column]):
                graph.add((concept, prop, Literal(label, lang="en")))
        graph.add((concept, SKOS.definition, Literal(term["definition"], lang="en")))
        if term["scopeNote"]:
            graph.add((concept, SKOS.scopeNote, Literal(term["scopeNote"], lang="en")))
        if term["notation"]:
            graph.add((concept, SKOS.notation, Literal(term["notation"])))
        parents = split(term["broader"])
        for parent in parents:
            graph.add((concept, SKOS.broader, CB[parent]))
            graph.add((CB[parent], SKOS.narrower, concept))
        if not parents:
            graph.add((concept, SKOS.topConceptOf, scheme))
            graph.add((scheme, SKOS.hasTopConcept, concept))
        for other in split(term["related"]):
            graph.add((concept, SKOS.related, CB[other]))
        graph.add((concept, DCTERMS.source, Literal(term["definitionSource"])))
        graph.add((concept, DCTERMS.creator, ROLES[term["writtenBy"]]))
        graph.add((concept, DCTERMS.contributor, ROLES[term["checkedBy"]]))
        graph.add((concept, ADMS.status, STATUS[term["status"]]))
        graph.add((concept, DCTERMS.created, Literal(term["created"], datatype=XSD.date)))
        graph.add((concept, DCTERMS.modified, Literal(term["modified"], datatype=XSD.date)))
    add_facets(graph)
    return graph


FACETS = {
    "aggregate": "the national accounts aggregate a measure is built from (a concept of the vocabulary)",
    "denominator": "what the aggregate is divided by: total (nothing), per head or per hour worked",
    "priceBasis": "the prices used: current PPPs, constant PPPs, volume or current US dollars",
    "form": "level, growth, or growth split into parts",
}


def add_facets(graph):
    """The four facets as properties, and each measure's values (none for those outside the grid)."""
    for facet, comment in FACETS.items():
        prop = CB["facet/" + facet]
        graph.add((prop, RDF.type, RDF.Property))
        graph.add((prop, RDFS.label, Literal(facet, lang="en")))
        graph.add((prop, RDFS.comment, Literal(comment, lang="en")))
        graph.add((prop, RDFS.isDefinedBy, box("cbox")))
    for row in read("measure_facets.csv"):
        measure = CB[row["id"]]
        if row["aggregate"]:
            graph.add((measure, CB["facet/aggregate"], CB[row["aggregate"]]))
        for facet in ["denominator", "priceBasis", "form"]:
            if row[facet]:
                graph.add((measure, CB["facet/" + facet], Literal(row[facet], lang="en")))


# The values each element of the profile allows, as SHACL constraints. The
# element names and the rules (required, how many) come from metadata_profile.csv.
TEXT = [(SH.datatype, RDF.langString)]
ALLOWED = {
    "scheme": "in-schemes", "prefLabel": TEXT, "altLabel": TEXT, "hiddenLabel": TEXT,
    "definition": TEXT + [(SH.pattern, Literal("\\.$"))],     # at least one full sentence
    "scopeNote": TEXT, "notation": [(SH.datatype, XSD.string)],
    "broader": [(SH["class"], SKOS.Concept)], "related": [(SH["class"], SKOS.Concept)],
    "exactMatch": [(SH.nodeKind, SH.IRI)], "definitionSource": [(SH.minLength, Literal(1))],
    "writtenBy": [(SH.hasValue, ROLES["vertical domain expert"])],
    "checkedBy": [(SH.hasValue, ROLES["horizontal domain expert"])],
    "status": "in-status",
    "created": [(SH.datatype, XSD.date), (SH.lessThanOrEquals, DCTERMS.modified)],
    "modified": [(SH.datatype, XSD.date)],
}
NOT_IN_RDF = {"id", "series"}   # id is the URI (checked by a pattern); series: decision P2 (a)


def curie(name):
    prefix, local = name.split(":")
    return PREFIXES[prefix][local]


def add_list(graph, head, items):
    Collection(graph, head, list(items))
    return head


def profile():
    """The metadata application profile as SHACL shapes (stage 2 of the CBox)."""
    graph = new_graph()
    graph.add((PRF[""], RDFS.isDefinedBy, box("cbox")))
    concept = PRF["Concept"]
    graph.add((concept, RDF.type, SH.NodeShape))
    graph.add((concept, SH.targetClass, SKOS.Concept))
    graph.add((concept, SH.nodeKind, SH.IRI))
    graph.add((concept, SH.pattern, Literal("^" + str(CB).replace(".", "\\.") + "[a-z0-9_]+$")))
    for rule in read("metadata_profile.csv"):
        element = rule["element"]
        if element in NOT_IN_RDF:
            continue
        path = curie(rule["rdf_property"])
        prop = PRF["Concept-" + element]
        graph.add((concept, SH.property, prop))
        graph.add((prop, SH.path, path))
        graph.add((prop, SH.name, Literal(rule["label"], lang="en")))
        if rule["required"] == "yes" and rule["applies_to"] == "all":
            graph.add((prop, SH.minCount, Literal(1)))
        if rule["max_count"] == "1":
            graph.add((prop, SH.maxCount, Literal(1)))
        allowed = ALLOWED[element]
        if allowed == "in-schemes":
            graph.add((prop, SH["in"], add_list(graph, PRF["schemes"],
                                               [CB["scheme/" + s] for s in SCHEMES])))
        elif allowed == "in-status":
            graph.add((prop, SH["in"], add_list(graph, PRF["statuses"], STATUS.values())))
        else:
            for constraint, value in allowed:
                graph.add((prop, constraint, value))
        if rule["required"] == "yes" and rule["applies_to"] != "all":
            # Required only in some concept schemes: a shape on each scheme asks
            # every concept in it (the inverse of skos:inScheme) for the element.
            needs = PRF["Has-" + element]
            graph.add((needs, RDF.type, SH.NodeShape))
            needs_prop = PRF["Has-" + element + "-value"]
            graph.add((needs, SH.property, needs_prop))
            graph.add((needs_prop, SH.path, path))
            graph.add((needs_prop, SH.minCount, Literal(1)))
            for scheme in split(rule["applies_to"]):
                shape = PRF[f"Scheme-{scheme}-{element}"]
                members = PRF[f"Scheme-{scheme}-{element}-members"]
                inverse = BNode()          # SHACL: an inverse path is a blank node
                graph.add((shape, RDF.type, SH.NodeShape))
                graph.add((shape, SH.targetNode, CB["scheme/" + scheme]))
                graph.add((shape, SH.property, members))
                graph.add((members, SH.path, inverse))
                graph.add((inverse, SH.inversePath, SKOS.inScheme))
                graph.add((members, SH.node, needs))
        if element == "hiddenLabel":
            # A hidden label needs a scope note saying why it is hidden.
            why = PRF["HiddenLabelHasScopeNote"]
            why_prop = PRF["HiddenLabelHasScopeNote-scopeNote"]
            graph.add((why, RDF.type, SH.NodeShape))
            graph.add((why, SH.targetSubjectsOf, SKOS.hiddenLabel))
            graph.add((why, SH.property, why_prop))
            graph.add((why_prop, SH.path, SKOS.scopeNote))
            graph.add((why_prop, SH.minCount, Literal(1)))
    return graph


def tbox():
    schema = json.loads((FOLDER / "schema.json").read_text(encoding="utf-8"))
    graph = new_graph()
    graph.add((box("tbox"), RDFS.isDefinedBy, box("cbox")))   # the record itself is in the CBox
    for kind, meaning in schema["entity_types"].items():
        graph.add((TB[kind], RDF.type, RDFS.Class))
        graph.add((TB[kind], RDFS.label, Literal(kind, lang="en")))
        graph.add((TB[kind], RDFS.comment, Literal(meaning, lang="en")))
        graph.add((TB[kind], RDFS.isDefinedBy, box("tbox")))
    for name, rule in schema["relations"].items():
        graph.add((TB[name], RDF.type, RDF.Property))
        graph.add((TB[name], RDFS.label, Literal(name, lang="en")))
        graph.add((TB[name], RDFS.comment, Literal(rule["meaning"], lang="en")))
        graph.add((TB[name], RDFS.isDefinedBy, box("tbox")))
        subjects = rule["subject"] if isinstance(rule["subject"], list) else [rule["subject"]]
        if len(subjects) == 1:
            graph.add((TB[name], RDFS.domain, TB[subjects[0]]))
        graph.add((TB[name], RDFS.range, TB[rule["object"]]))
        if "inverse" in rule:           # the same facts read from the object: stored once
            inverse = TB[rule["inverse"]]
            graph.add((inverse, RDF.type, RDF.Property))
            graph.add((inverse, RDFS.label, Literal(rule["inverse"], lang="en")))
            graph.add((inverse, RDFS.comment, Literal(rule["inverse_meaning"], lang="en")))
            graph.add((inverse, OWL.inverseOf, TB[name]))
            graph.add((inverse, RDFS.isDefinedBy, box("tbox")))
    for name, comment in [("evidence", "the passage that supports a fact, or 'author' for the author's own framing"),
                          ("note", "how the fact is to be read"),
                          ("formula", "the formula by which a measure is built from another, in the notation "
                                      "measure[economy e, year t, edition r]"),
                          ("formula_kind", "identity (true by definition), identity with stated exceptions, "
                                           "or the publisher's definition"),
                          ("holds_for", "the economies, years and editions for which the formula holds"),
                          ("check", "the test that checks the formula on the stored figures, or why none can")]:
        graph.add((TB[name], RDF.type, RDF.Property))
        graph.add((TB[name], RDFS.domain, RDF.Statement))
        graph.add((TB[name], RDFS.comment, Literal(comment, lang="en")))
        graph.add((TB[name], RDFS.isDefinedBy, box("tbox")))
    return graph


def shapes():
    schema = json.loads((FOLDER / "schema.json").read_text(encoding="utf-8"))
    graph = new_graph()
    fact = SHP["FactHasEvidence"]
    graph.add((fact, RDF.type, SH.NodeShape))
    graph.add((fact, SH.targetClass, RDF.Statement))
    for path, part in [(RDF.subject, "subject"), (RDF.predicate, "predicate"),
                       (RDF.object, "object"), (TB.evidence, "evidence")]:
        prop = SHP["FactHasEvidence-" + part]
        graph.add((fact, SH.property, prop))
        graph.add((prop, SH.path, path))
        graph.add((prop, SH.minCount, Literal(1)))
        graph.add((prop, SH.maxCount, Literal(1)))
    for name, rule in schema["relations"].items():
        shape = SHP[name]
        graph.add((shape, RDF.type, SH.NodeShape))
        graph.add((shape, SH.targetSubjectsOf, TB[name]))
        subjects = rule["subject"] if isinstance(rule["subject"], list) else [rule["subject"]]
        if len(subjects) == 1:
            graph.add((shape, SH["class"], TB[subjects[0]]))
        else:
            options = []
            for kind in subjects:
                option = SHP[f"{name}-subject-{kind}"]
                graph.add((option, SH["class"], TB[kind]))
                options.append(option)
            head = SHP[name + "-subject-kinds"]
            Collection(graph, head, options)
            graph.add((shape, SH["or"], head))
        prop = SHP[name + "-object"]
        graph.add((shape, SH.property, prop))
        graph.add((prop, SH.path, TB[name]))
        graph.add((prop, SH["class"], TB[rule["object"]]))
    return graph


def abox():
    in_vocabulary = vocabulary_ids()
    graph = new_graph()
    graph.add((box("abox"), RDFS.isDefinedBy, box("cbox")))
    for entity in read("abox_entities.csv"):
        uri = entity_uri(entity["id"], in_vocabulary)
        graph.add((uri, RDF.type, TB[entity["type"]]))
        if entity["label"]:
            graph.add((uri, RDFS.label, Literal(entity["label"], lang="en")))
            for alias in [a.strip() for a in entity["aliases"].split(";") if a.strip()]:
                graph.add((uri, SKOS.altLabel, Literal(alias, lang="en")))
    with open(ROOT / "data" / "corpus" / "passages.jsonl", encoding="utf-8") as file:
        for line in file:
            passage = json.loads(line)
            uri = AB["passage/" + passage["id"]]
            graph.add((uri, RDF.type, TB.Passage))
            graph.add((uri, RDFS.label, Literal(f"{passage['source']}, {passage['reference']}", lang="en")))
            # from_manual facts are generated from the passage file, never typed
            # (Lavan, 9 Dec 2026, option (a)): one source, rebuilt each time.
            manual = entity_uri(passage["source_code"], in_vocabulary)
            graph.add((uri, TB.from_manual, manual))
            statement = AB["fact/from-manual/" + passage["id"]]
            graph.add((statement, RDF.type, RDF.Statement))
            graph.add((statement, RDF.subject, uri))
            graph.add((statement, RDF.predicate, TB.from_manual))
            graph.add((statement, RDF.object, manual))
            graph.add((statement, TB.evidence, uri))
            graph.add((statement, TB.note, Literal("Generated from the source_code field of "
                                                   "data/corpus/passages.jsonl", lang="en")))
    # built_from facts are generated from measure_formulas.csv (decision 15, 9 Dec 2026):
    # each carries its formula, so the mathematical logic sits in the graph with the fact.
    for formula in read("measure_formulas.csv"):
        subject = entity_uri(formula["measure"], in_vocabulary)
        for source in [s.strip() for s in formula["built_from"].split("|")]:
            obj = entity_uri(source, in_vocabulary)
            graph.add((subject, TB.built_from, obj))
            statement = AB[f"fact/built-from/{formula['row']}/{source}"]
            graph.add((statement, RDF.type, RDF.Statement))
            graph.add((statement, RDF.subject, subject))
            graph.add((statement, RDF.predicate, TB.built_from))
            graph.add((statement, RDF.object, obj))
            graph.add((statement, TB.evidence, Literal(formula["evidence"])))
            graph.add((statement, TB.formula, Literal(formula["formula"], lang="en")))
            graph.add((statement, TB.formula_kind, Literal(formula["kind"], lang="en")))
            graph.add((statement, TB.holds_for, Literal(formula["holds_for"], lang="en")))
            graph.add((statement, TB.check, Literal(formula["check"], lang="en")))
            if formula["note"]:
                graph.add((statement, TB.note, Literal(formula["note"], lang="en")))
    for fact in read("abox_facts.csv"):
        subject = entity_uri(fact["subject"], in_vocabulary)
        obj = (AB["passage/" + fact["object"]] if fact["relation"] in {"defined_in", "discussed_in"}
               else entity_uri(fact["object"], in_vocabulary))
        graph.add((subject, TB[fact["relation"]], obj))
        statement = AB["fact/" + fact["row"]]
        graph.add((statement, RDF.type, RDF.Statement))
        graph.add((statement, RDF.subject, subject))
        graph.add((statement, RDF.predicate, TB[fact["relation"]]))
        graph.add((statement, RDF.object, obj))
        evidence = (Literal("author") if fact["evidence"] == "author"
                    else AB["passage/" + fact["evidence"]])
        graph.add((statement, TB.evidence, evidence))
        if fact["note"]:
            graph.add((statement, TB.note, Literal(fact["note"], lang="en")))
    return graph


BUILDERS = {"cbox.ttl": cbox, "profile.ttl": profile, "tbox.ttl": tbox, "shapes.ttl": shapes, "abox.ttl": abox}


def main(out=OUT):
    out = Path(out)
    out.mkdir(exist_ok=True)
    for name, build in BUILDERS.items():
        text = build().serialize(format="turtle")
        (out / name).write_bytes(text.encode("utf-8"))
    print(f"{', '.join(BUILDERS)} written to {out}")


if __name__ == "__main__":
    main()
