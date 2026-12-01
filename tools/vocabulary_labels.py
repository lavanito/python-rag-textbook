"""
Alternative labels of the controlled vocabulary used in the book's prose (gate B3s).

What this tool does
    The book should use each concept's preferred label. This tool lists every
    use, in the book's prose, of an alternative label from
    data/knowledge_graph/controlled_vocabulary.csv: whole words, outside
    fenced code, inline code, quotation marks and block quotes. "US", "UK"
    and "GDP growth" are allowed as short forms in running prose (Lavan,
    23 Nov 2026), so they are not listed. A label with a capital letter is
    matched in exact case; one in lower case in any case.

    python tools/vocabulary_labels.py          prints the uses
    python tools/vocabulary_labels.py --write  rewrites the record

    The record is data/review/alternative_labels_book.csv. A test fails on a
    use that is not in the record, and on a row whose use has gone, as for
    data/review/terms_for_readability_edit.csv. Some uses are plain English
    rather than the controlled term (for example "estimated" as an ordinary
    word, not the old flag): the readability edit decides each one.

    Only the first set is listed (schemes measure, economy and input_flag),
    as when the record was made. The concepts added at gate A4c (scheme
    concept, 29 Nov 2026) have short forms the book uses hundreds of times,
    such as GDP and GNI; whether they join this check is decided at B3s.

Chapter: none (gate B3s).
"""

import csv
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from readability_terms import prose_lines  # noqa: E402

ROOT = Path(__file__).parent.parent
VOCABULARY = ROOT / "data" / "knowledge_graph" / "controlled_vocabulary.csv"
RECORD = ROOT / "data" / "review" / "alternative_labels_book.csv"
ALLOWED = {"US", "UK", "GDP growth"}
SCHEMES = {"measure", "economy", "input_flag"}


def alternative_labels():
    """(alternative label, preferred label, concept id) for every concept."""
    labels = []
    with open(VOCABULARY, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if row["scheme"] not in SCHEMES:
                continue
            for label in [part.strip() for part in row["altLabel"].split("|") if part.strip()]:
                if label not in ALLOWED:
                    labels.append((label, row["prefLabel"], row["id"]))
    return labels


def without_quotations(line):
    """The line with quoted text and block quotes removed: quotations are exempt."""
    if line.lstrip().startswith(">"):
        return ""
    return re.sub(r'"[^"]*"|“[^”]*”', " ", line)


def found():
    """Every use in the book: (file, alternative label, concept id) with a count."""
    labels = alternative_labels()
    uses = Counter()
    for path in sorted((ROOT / "book").glob("*.md")):
        if path.name in ("README.md", "appB_glossary.md"):  # Appendix B shows the labels on purpose
            continue
        for line in prose_lines(path.read_text(encoding="utf-8")):
            line = without_quotations(line)
            for label, _, concept in labels:
                flags = 0 if any(ch.isupper() for ch in label) else re.I
                pattern = r"(?<![\w-])" + re.escape(label) + r"(?![\w-])"
                uses[(f"book/{path.name}", label, concept)] += len(re.findall(pattern, line, flags))
    return +uses


def recorded():
    with open(RECORD, encoding="utf-8", newline="") as file:
        return Counter((row["file"], row["label"], row["concept"]) for row in csv.DictReader(file))


def write():
    preferred = {concept: pref for _, pref, concept in alternative_labels()}
    with open(RECORD, "w", encoding="utf-8", newline="") as file:
        out = csv.writer(file)
        out.writerow(["file", "label", "concept", "preferred_label"])
        for (name, label, concept), count in sorted(found().items()):
            for _ in range(count):
                out.writerow([name, label, concept, preferred[concept]])


if __name__ == "__main__":
    if "--write" in sys.argv:
        write()
    uses = found()
    print(f"{sum(uses.values())} uses of {len({label for _, label, _ in uses})} alternative labels")
    for (name, label, _), count in sorted(uses.items()):
        print(f"  {name}: {label} ({count})")
