"""Build the page's glossary from the approved records (A5; decision 2a, 27 November 2026).

Run from the repository folder:
    python tools/build_glossary.py
It writes app/data/glossary.json and book/appB_glossary.md (the glossary,
called Appendix B until 28 December 2026) from data/glossary.csv. The JSON file has one entry per term,
in alphabetical order, with its id, preferred label, alternative labels,
definition, the citation shown on the page, who wrote and who checked it,
and the forms of the term that are linked where they first appear in each
section of the page (app/js/glossary.js).

data/glossary.csv follows the rules of a controlled vocabulary (Lavan,
27 November 2026, decision 6): one preferred label per term, its aliases
as alternative labels, written by the vertical domain expert and checked by
the horizontal domain expert. A definition may use any term the glossary
defines. Its terms were approved by the vertical domain expert from the
Glossary tab of the review Sheet: 144 on 27 November 2026; on 28 November,
five added, "Document estate" removed and "routing" added to "Router" (148);
on 30 November, Fact, Property graph and Database management system added,
and Vector database, Graph database and Data warehouse reworded (151).
On 1 December, for Chapter 16 (then the Appendix): Facet, Top concept, Container, Collection and
Exact nearest-neighbour search added; SHACL (shapes), Fact (reification) and
Reasoner reworded (156).
On 20 December: a definition gives the general meaning only, and what is true of
the demonstration version is in the column in_this_book; Grain, False alarm,
Pilot and Metrics dashboard added (162).
On 27 December, after a check against the glossary rules: eight terms used in neither
the book nor the page removed; Object property, Vector index and Property graph
merged into Relation, Vector database and Graph database (151).
Prompt, Temperature and Context window added (154).

No text is typed here: change data/glossary.csv, then run this tool. A test
(tests/test_glossary.py) rebuilds the file and fails if it differs.
"""

import csv
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GLOSSARY = REPO / "data" / "glossary.csv"
VOCABULARY = REPO / "data" / "knowledge_graph" / "controlled_vocabulary.csv"
OUT = REPO / "app" / "data" / "glossary.json"
BOOK = REPO / "book" / "appB_glossary.md"
TALISMAN = ("Talisman, J. (2026). Ontology Pipeline: A Framework for Knowledge Engineering. "
            "Technics Publications.")


def term_id(term):
    """'DQR (data quality rating)' -> 'dqr-data-quality-rating'.

    >>> term_id("Genus–differentia definition")
    'genus-differentia-definition'
    """
    return re.sub(r"[^a-z0-9]+", "-", term.lower()).strip("-")


def split(cell):
    return [part for part in cell.split(";") if part]


def load():
    with open(GLOSSARY, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def vocabulary_size():
    """The number of terms in the Governed RAG's own controlled vocabulary."""
    with open(VOCABULARY, encoding="utf-8", newline="") as f:
        return sum(1 for _ in csv.DictReader(f))


def build():
    terms = []
    for row in sorted(load(), key=lambda r: r["term"].lower()):
        terms.append({"id": term_id(row["term"]), "term": row["term"], "preferred_label": row["preferred_label"],
                      "alternative_labels": split(row["alternative_labels"]), "definition": row["definition"],
                      "in_this_book": row["in_this_book"],
                      "cite": row["cite_on_page"], "link_forms": split(row["link_forms"]),
                      "written_by": row["written_by"], "checked_by": row["checked_by"], "approved": row["approved"]})
    return {"note": "Written by tools/build_glossary.py from data/glossary.csv; do not edit by hand.",
            "reference": TALISMAN, "terms": terms}


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def appendix(data):
    """The book's glossary: one row per term, in the order of the page's glossary."""
    lines = ["# Glossary", "",
             f"One entry per term, {len(data['terms'])} terms in alphabetical order. The same entries appear in the "
             "page's glossary; both come from `data/glossary.csv` through `tools/build_glossary.py`. "
             "The glossary is run like a controlled vocabulary: each term has one preferred label and one definition, "
             "and other names are recorded beside it. It is separate from the Governed RAG's own controlled "
             f"vocabulary, which has {vocabulary_size()} terms.", "",
             "| Term | Meaning | Source |", "| --- | --- | --- |"]
    sources = {row["term"]: row["source"] for row in load()}
    for t in data["terms"]:
        name = f"**{cell(t['preferred_label'])}**"
        if t["alternative_labels"]:
            name += " (also: " + cell(", ".join(t["alternative_labels"])) + ")"
        meaning = cell(t["definition"])
        if t["in_this_book"]:
            meaning += " *In this book:* " + cell(t["in_this_book"])
        lines.append(f"| {name} | {meaning} | {cell(sources[t['term']])} |")
    return "\n".join(lines) + "\n"


def main():
    data = build()
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    BOOK.write_text(appendix(data), encoding="utf-8")
    linked = sum(1 for t in data["terms"] if t["link_forms"])
    print(f"Wrote {OUT.relative_to(REPO)}: {len(data['terms'])} terms, {linked} linked in the page text")
    print(f"Wrote {BOOK.relative_to(REPO)}")


if __name__ == "__main__":
    main()
