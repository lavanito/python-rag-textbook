"""
Copy each term's alternative labels from the controlled vocabulary into the
knowledge graph's aliases, so aliases are written in one place only.

Since gate A4c (29 November 2026) the whole of entities.csv and triples.csv
is generated from the three boxes' source files by
tools/build_graph_files.py; this tool runs it, and is kept so the old command
still works.

Inputs
    data/knowledge_graph/controlled_vocabulary.csv: the governed list of
    terms. Alternative and hidden labels are separated by " | " (the import
    format of Talisman's SKOS editor).

Outputs
    data/knowledge_graph/entities.csv and triples.csv, rewritten by
    tools/build_graph_files.py: for every entity whose id is in the
    vocabulary, the aliases are its alternative labels then its hidden
    labels, separated by "; ", except where data/knowledge_graph/
    book_compatibility.csv keeps an older value until the A6 rerun.

Run
    python tools/sync_vocabulary_aliases.py

    Edit the vocabulary, never the aliases in entities.csv.
    tests/test_graph_files.py fails if a rebuild differs.
"""
import csv
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "data" / "knowledge_graph"


def vocabulary_aliases(folder=FOLDER):
    """
    Each vocabulary id and its aliases in the knowledge graph's form.

    Example:
        vocabulary_aliases()["japan"] returns "Japanese"
    """
    with open(folder / "controlled_vocabulary.csv", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    return {row["id"]: "; ".join(a.strip() for a in (row["altLabel"] + "|" + row["hiddenLabel"]).split("|")
                                 if a.strip())
            for row in rows}


def main(folder=FOLDER):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_graph_files
    build_graph_files.main(folder)


if __name__ == "__main__":
    main()
