"""
Write the knowledge graph's entities.csv and triples.csv from the three boxes'
source files (gate A4c, option b2, Lavan, 29 November 2026).

Inputs (data/knowledge_graph/)
    CBox (controlled vocabulary and thesaurus):
        controlled_vocabulary.csv   every concept: preferred, alternative and
                                    hidden labels, definition, broader, related
        thesaurus.csv               each related link between two concepts,
                                    with its evidence and note
    ABox (individuals and facts):
        abox_entities.csv           every entity of the graph, in order, with
                                    its kind (a TBox class); label and aliases
                                    only for entities the vocabulary does not hold
        abox_facts.csv              every fact (triple) that is not a
                                    thesaurus link, with its evidence and note

Outputs
    data/knowledge_graph/entities.csv and triples.csv, rewritten. Both are read
    by Chapter 5's code unchanged; tests/test_graph_files.py fails if a rebuild
    differs from the files in the repository by one byte.

Rules
    - An entity in the vocabulary takes its label from prefLabel and its aliases
      from altLabel then hiddenLabel, joined by "; ".
    - A thesaurus link "related" is written as the graph relation related_to.
    - Until the A6 rerun (9 Dec 2026) a file, book_compatibility.csv, kept
      older values for the book; the rerun applied them all and the file was
      removed (Lavan, 9 Dec 2026).

Run
    python tools/build_graph_files.py
"""
import csv
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "data" / "knowledge_graph"
ENTITY_COLUMNS = ["id", "type", "label", "aliases"]
TRIPLE_COLUMNS = ["subject", "relation", "object", "evidence", "note"]
GRAPH_RELATION = {"related": "related_to"}


def read(folder, name):
    with open(folder / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def split(labels):
    """The parts of a " | "-separated list of labels."""
    return [part.strip() for part in labels.split("|") if part.strip()]


def entities(folder=FOLDER):
    """Rows of entities.csv, in order."""
    vocabulary = {row["id"]: row for row in read(folder, "controlled_vocabulary.csv")}
    rows = []
    for entity in read(folder, "abox_entities.csv"):
        row = {"id": entity["id"], "type": entity["type"],
               "label": entity["label"], "aliases": entity["aliases"]}
        term = vocabulary.get(entity["id"])
        if term is not None:
            if entity["label"] or entity["aliases"]:
                raise ValueError(f"{entity['id']}: label and aliases belong in the vocabulary only")
            row["label"] = term["prefLabel"]
            row["aliases"] = "; ".join(split(term["altLabel"]) + split(term["hiddenLabel"]))
        rows.append(row)
    return rows


def triples(folder=FOLDER):
    """Rows of triples.csv, in order."""
    numbered = {}
    for fact in read(folder, "abox_facts.csv"):
        numbered[int(fact["row"])] = {c: fact[c] for c in TRIPLE_COLUMNS}
    for link in read(folder, "thesaurus.csv"):
        numbered[int(link["row"])] = {"subject": link["concept"],
                                      "relation": GRAPH_RELATION[link["relation"]],
                                      "object": link["other"], "evidence": link["evidence"],
                                      "note": link["note"]}
    if sorted(numbered) != list(range(1, len(numbered) + 1)):
        raise ValueError("triple rows must be numbered 1, 2, 3 ... with no gaps")
    rows = [dict(numbered[n], row=str(n)) for n in sorted(numbered)]
    return [{c: row[c] for c in TRIPLE_COLUMNS} for row in rows]


def write(path, columns, rows):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, columns, lineterminator="\r\n")
        writer.writeheader()
        writer.writerows(rows)


def main(folder=FOLDER, out=None):
    out = Path(out or folder)
    write(out / "entities.csv", ENTITY_COLUMNS, entities(folder))
    write(out / "triples.csv", TRIPLE_COLUMNS, triples(folder))
    print(f"entities.csv and triples.csv written to {out}")


if __name__ == "__main__":
    main()
