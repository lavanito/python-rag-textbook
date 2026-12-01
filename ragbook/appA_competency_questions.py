"""
Appendix A, sections A.6 and A.7: competency questions on the three boxes.

A competency question is a question with a definite answer that the knowledge
graph must be able to return. Ours are the four questions the pipeline's code
asks the graph (decision 1 (a), Lavan, 30 Nov 2026; review Sheet, tab
"Questions (B.6-B.7)"):

    1. Which passages define a concept, and which only discuss it?
       (Chapter 5, graph search; Chapter 14, answer checks)
    2. Which concept is the same idea under another manual's name?
       (Chapter 5, query expansion)
    3. Which concept must an answer not mix with this one?
       (Chapter 5, graph search)
    4. Which economies are members of another economy whose figures
       include theirs? (Chapter 12, routing)

Each is written here as a SPARQL query on the RDF files in
data/knowledge_graph/rdf/ (the CBox, TBox and ABox), run with rdflib.
tests/test_appA_competency_questions.py checks that each answer equals what
the Python code of Chapters 5, 12 and 14 gets from the CSV files.

Section A.7 adds three queries on facts the code never reads (affected_by,
requires, based_on and next_edition_of). They are outside the competency
questions: the book's results do not test them.
"""

from pathlib import Path

from rdflib import Graph, URIRef

ROOT = Path(__file__).resolve().parent.parent
RDF_FOLDER = ROOT / "data" / "knowledge_graph" / "rdf"

PREFIXES = """
PREFIX cb:   <https://id.lavanito.com/governed-rag/cbox/>
PREFIX tb:   <https://id.lavanito.com/governed-rag/tbox/>
PREFIX ab:   <https://id.lavanito.com/governed-rag/abox/>
PREFIX rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
"""


def load_boxes(folder=RDF_FOLDER):
    """
    The CBox, TBox and ABox read into one rdflib graph.

    Example:
        len(load_boxes()) returns the number of triples in the three files
    """
    graph = Graph()
    for name in ["cbox.ttl", "tbox.ttl", "abox.ttl"]:
        graph.parse(Path(folder) / name)
    return graph


def short(term):
    """
    The last part of an address: the id used in the CSV files.

    Example:
        short("https://id.lavanito.com/governed-rag/abox/passage/sna08-2.144")
        returns "sna08-2.144"
    """
    return str(term).rstrip("/").rsplit("/", 1)[-1]


def ask(graph, query):
    """Run a SPARQL query and return its rows, each value shortened to an id or text."""
    return [tuple(None if value is None else short(value) if isinstance(value, URIRef) else str(value)
                  for value in row)
            for row in graph.query(PREFIXES + query)]


# ---------------------------------------------------------------------------
# A.6  The four competency questions
# ---------------------------------------------------------------------------

def defining_and_discussing(graph, concept_id):
    """
    Competency question 1: which passages define a concept, and which only
    discuss it?

    Example:
        defining_and_discussing(load_boxes(), "nni")
        returns {"defined_in": ["sna08-2.144", "sna25-3.145"],
                 "discussed_in": ["esa10-8.94"]}
    """
    rows = ask(graph, f"""
        SELECT ?relation ?passage WHERE {{
            VALUES ?relation {{ tb:defined_in tb:discussed_in }}
            cb:{concept_id} ?relation ?passage .
        }}""")
    found = {"defined_in": [], "discussed_in": []}
    for relation, passage in rows:
        found[relation].append(passage)
    return {relation: sorted(passages) for relation, passages in found.items()}


def same_idea(graph, concept_id):
    """
    Competency question 2: which concept is the same idea under another
    manual's name? Read both ways.

    In the RDF, which follows the corrected sources, no two concepts are the
    same: depreciation (2025 SNA) is an alternative label of consumption of
    fixed capital, and chained dollars is related to chain-linked volume
    measures. The book's files keep both links until A6
    (book_compatibility.csv). So this returns [] for every concept on main,
    and other_names() returns the names the search adds.

    Example:
        same_idea(load_boxes(), "consumption_of_fixed_capital") returns []
    """
    rows = ask(graph, f"""
        SELECT ?other WHERE {{
            {{ cb:{concept_id} tb:same_as ?other }} UNION {{ ?other tb:same_as cb:{concept_id} }}
        }}""")
    return sorted(other for (other,) in rows)


def other_names(graph, concept_id):
    """
    The names a search for a concept can use: its preferred, alternative and
    hidden labels (the CBox, stages 1 and 4).

    Example:
        "depreciation (2025 SNA)" in other_names(load_boxes(), "consumption_of_fixed_capital")
        returns True
    """
    rows = ask(graph, f"""
        SELECT ?name WHERE {{
            VALUES ?label {{ skos:prefLabel skos:altLabel skos:hiddenLabel }}
            cb:{concept_id} ?label ?name .
        }}""")
    return sorted(name for (name,) in rows)


def must_not_mix(graph, concept_id):
    """
    Competency question 3: which concept must an answer not mix with this
    one, and which passage shows the difference? Read both ways.

    Example:
        must_not_mix(load_boxes(), "bea_gdi")
        returns [("real_gdi", "bea-ch2-ndp-gni")]
    """
    rows = ask(graph, f"""
        SELECT ?other ?evidence WHERE {{
            ?fact rdf:predicate tb:differs_from ; tb:evidence ?evidence .
            {{ ?fact rdf:subject cb:{concept_id} ; rdf:object ?other }}
            UNION
            {{ ?fact rdf:object cb:{concept_id} ; rdf:subject ?other }}
        }}""")
    return sorted(rows)


def members(graph):
    """
    Competency question 4: which economies are members of another economy
    whose figures include theirs?

    Example:
        members(load_boxes()) returns {"ireland": "euro_area"}
    """
    rows = ask(graph, """
        SELECT ?member ?whole WHERE { ?member tb:member_of ?whole . }""")
    return dict(rows)


# ---------------------------------------------------------------------------
# A.7  Facts the code never reads: outside the competency questions
# ---------------------------------------------------------------------------

def problems_with_evidence(graph, measure_id):
    """
    The measurement problems that limit comparisons with a measure, each with
    the passage that says so (relation affected_by).

    Example:
        problems_with_evidence(load_boxes(), "gni_per_head_ppp")[0]
        returns ("benchmark_year", "wb13-deaton-revision")
    """
    return sorted(ask(graph, f"""
        SELECT ?problem ?evidence WHERE {{
            ?fact rdf:subject cb:{measure_id} ; rdf:predicate tb:affected_by ;
                  rdf:object ?problem ; tb:evidence ?evidence .
        }}"""))


def measures_and_problems(graph, question_type_id):
    """
    Two steps: the measures a part of a vague comparison requires, then the
    problems that limit each. A measure with no problem recorded gets None:
    no fact is held, which is not the same as no problem (open world
    assumption).

    Example:
        measures_and_problems(load_boxes(), "growth")
        returns [("nni_growth", None), ("real_gdp_growth", "chain_linking"), ...]
    """
    return sorted(ask(graph, f"""
        SELECT ?measure ?problem WHERE {{
            ab:{question_type_id} tb:requires ?measure .
            OPTIONAL {{ ?measure tb:affected_by ?problem }}
        }}"""), key=lambda row: (row[0], row[1] or ""))


def framework_and_successor(graph, manual_id):
    """
    Two steps between manuals, in opposite directions: the framework a manual
    applies (based_on), and the edition that has replaced that framework
    (next_edition_of).

    Example:
        framework_and_successor(load_boxes(), "ESA10")
        returns [("SNA08", "SNA25")]
    """
    return ask(graph, f"""
        SELECT ?framework ?successor WHERE {{
            ab:{manual_id} tb:based_on ?framework .
            OPTIONAL {{ ?successor tb:next_edition_of ?framework }}
        }}""")
