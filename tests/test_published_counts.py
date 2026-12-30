"""
Test: every count the book and the READMEs publish matches the data.

What this checks
    The totals are recomputed from the data files: passages, sources, bank
    questions, knowledge graph entities, triples, relations and kinds, and
    controlled vocabulary terms. Then:
    1. every statement in CURRENT_TOTALS is found in its file, with the
       recomputed number;
    2. every "<number> entities", "triples", "relations" or "kinds" in any
       text file equals the recomputed total, because these words are only
       used for the whole graph.

Why it matters
    A count typed once goes stale when the data change (lesson L9, from
    Agri Map Navigator: 1,260 providers on one page, 1,195 on another).

Chapter: front matter (repository rules). Runs on every change.
"""

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA = ROOT / "data"
WORDS = {"five": 5, "six": 6, "ten": 10, "twelve": 12, "thirteen": 13}


def read_jsonl(path):
    with open(path, encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def recompute():
    """Every published total, counted from the data files."""
    passages = read_jsonl(DATA / "corpus" / "passages.jsonl")
    schema = json.loads((DATA / "knowledge_graph" / "schema.json").read_text(encoding="utf-8"))
    return {
        "passages": len(passages),
        "sources": len({p["source_code"] for p in passages}),
        "bank questions": len(read_jsonl(DATA / "question_bank" / "questions.jsonl")),
        "entities": len(read_csv(DATA / "knowledge_graph" / "entities.csv")),
        "triples": len(read_csv(DATA / "knowledge_graph" / "triples.csv")),
        "relations": len(schema["relations"]),
        "kinds": len(schema["entity_types"]),
        "vocabulary terms": len(read_csv(DATA / "knowledge_graph" / "controlled_vocabulary.csv")),
    }


# Statements of a current total: (file, pattern with one number, which total).
CURRENT_TOTALS = [
    ("book/ch02_minimal_pipeline.md", r"`data/corpus/passages\.jsonl`, (\d+) passages", "passages"),
    ("book/ch02_minimal_pipeline.md", r"quoted word for word from (\w+) manuals", "sources"),
    ("book/ch02_minimal_pipeline.md", r"The corpus loads (\d+) passages", "passages"),
    ("book/ch03_keyword_search.md", r"is in 2 of the (\d+) passages", "passages"),
    ("book/ch07_vector_store.md", r"the collection contains (\d+) passages", "passages"),
    ("book/ch08_filters.md", r"All (\d+) passages are kept", "passages"),
    ("book/ch08_filters.md", r"For commercial use, 41 of the (\d+) passages", "passages"),
    ("book/ch12_routing.md", r"The question bank: (\d+) questions", "bank questions"),
    ("book/ch05_hybrid_search.md", r"`entities\.csv` lists (\d+) entities", "entities"),
    ("book/ch05_hybrid_search.md", r"With (\d+) triples", "triples"),
    ("data/knowledge_graph/README.md", r"There are now (\d+) terms in the vocabulary", "vocabulary terms"),
]

# "twelve kinds of relation" (glossary, Relation) counts relations, not kinds
# "five things" in Chapter 6 counts what pypdf passes to a function, not the graph,
# so "five" is checked only before "kinds" and "relations".
GRAPH_WORDS = re.compile(r"\b(\d+|six|ten|twelve|thirteen|five(?= (?:kinds|relations))) "
                         r"(entities|triples|relations|kinds)\b(?! of relation)")


def number(text):
    return WORDS[text] if text in WORDS else int(text)


def text_files():
    files = sorted((ROOT / "book").glob("*.md")) + [ROOT / "README.md"]
    files += sorted(DATA.glob("*.md")) + sorted(DATA.glob("*/README.md"))
    return files


def test_current_totals_match_the_data():
    totals = recompute()
    for file_name, pattern, total in CURRENT_TOTALS:
        text = (ROOT / file_name).read_text(encoding="utf-8")
        found = re.findall(pattern, text)
        assert found, f"{file_name}: statement not found: {pattern}"
        for value in found:
            assert number(value) == totals[total], f"{file_name}: {value} {total}, data has {totals[total]}"


def test_every_graph_count_in_the_text_matches_the_data():
    totals = recompute()
    problems = []
    for path in text_files():
        for value, word in GRAPH_WORDS.findall(path.read_text(encoding="utf-8")):
            if number(value) != totals[word]:
                problems.append(f"{path.relative_to(ROOT)}: {value} {word}, data has {totals[word]}")
    assert problems == []


def test_counts_known_on_17_december_2026():
    # The counts the build spec and the handover quote; change them together.
    # Vocabulary: 27 terms until 29 Nov; 60 since gate A4c (32 concepts and the top concept);
    # 63 since A6 (the three vague comparison choices). Graph: 67 things, 131 triplets,
    # 12 relations and 6 kinds until A6 (9 Dec 2026); 66 things, 130 triplets and 63 terms
    # until two measures were added (17 Dec 2026).
    assert recompute() == {"passages": 57, "sources": 10, "bank questions": 56, "entities": 68,
                           "triples": 136, "relations": 13, "kinds": 5, "vocabulary terms": 65}
