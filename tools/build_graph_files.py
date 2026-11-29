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
    book_compatibility.csv          each value the generated files keep from
                                    before A4c, so that Chapter 5's measured
                                    results stay as printed until the A6 rerun

Outputs
    data/knowledge_graph/entities.csv and triples.csv, rewritten. Both are read
    by Chapter 5's code unchanged; tests/test_graph_files.py fails if a rebuild
    differs from the files in the repository by one byte.

Rules
    - An entity in the vocabulary takes its label from prefLabel and its aliases
      from altLabel then hiddenLabel, joined by "; ".
    - A thesaurus link "related" is written as the graph relation related_to.
    - Each row of book_compatibility.csv replaces one generated value. The
      value the sources give must equal its `source` column, so a row whose
      difference has gone stops the build.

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


def apply_compatibility(rows, key_column, file_name, compatibility):
    """Replace each kept value; stop if the sources no longer give the recorded value."""
    by_key = {row[key_column]: row for row in rows}
    for change in compatibility:
        if change["file"] != file_name:
            continue
        row = by_key[change["key"]]
        if row.get(change["column"], "") != change["source"]:
            raise ValueError(f"{file_name} {change['key']} {change['column']}: the sources give "
                             f"{row.get(change['column'], '')!r}, the record says {change['source']!r}")
        row[change["column"]] = change["generated"]


def entities(folder=FOLDER):
    """Rows of entities.csv, in order."""
    vocabulary = {row["id"]: row for row in read(folder, "controlled_vocabulary.csv")}
    compatibility = read(folder, "book_compatibility.csv")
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
    apply_compatibility(rows, "id", "entities.csv", compatibility)
    return rows


def triples(folder=FOLDER):
    """Rows of triples.csv, in order."""
    compatibility = read(folder, "book_compatibility.csv")
    numbered = {}
    for fact in read(folder, "abox_facts.csv"):
        numbered[int(fact["row"])] = {c: fact[c] for c in TRIPLE_COLUMNS}
    for link in read(folder, "thesaurus.csv"):
        numbered[int(link["row"])] = {"subject": link["concept"],
                                      "relation": GRAPH_RELATION[link["relation"]],
                                      "object": link["other"], "evidence": link["evidence"],
                                      "note": link["note"]}
    for change in compatibility:          # a row the sources no longer hold at all
        if change["file"] == "triples.csv":
            numbered.setdefault(int(change["key"]), {c: "" for c in TRIPLE_COLUMNS})
    if sorted(numbered) != list(range(1, len(numbered) + 1)):
        raise ValueError("triple rows must be numbered 1, 2, 3 ... with no gaps")
    rows = [dict(numbered[n], row=str(n)) for n in sorted(numbered)]
    apply_compatibility(rows, "row", "triples.csv", compatibility)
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
