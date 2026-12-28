"""
Figures in the book's prose and tables (gate B3s, for the readability edit B3c).

What this tool does
    Lists every figure in the book's text outside code: in running prose,
    and in tables. A figure is a number written in digits, with its sign,
    decimal places, thousands commas and a per cent sign if it has them.
    Digits inside an identifier (q2-15, sna25-A4.10, P@3, F1) are not
    figures: they are names. Fenced code blocks and inline code are skipped,
    because the code blocks are checked against the tested files
    (tests/test_book_code_matches.py). Headings are skipped.

    Prose figures are counted per section (the section number of the
    nearest heading above, such as 10.7.4), so a sentence can be reworded or
    moved within its section. Table figures are kept in order per table,
    so two cells swapped are caught.

    python tools/book_figures.py          prints the counts per file
    python tools/book_figures.py --write  rewrites the record

    The record is data/review/book_figures.csv. tests/test_book_figures.py
    fails when a figure is added, removed or changed. When the vertical
    domain expert changes a figure on purpose, the record is rewritten with
    --write in the same pull request, so the change is shown in the diff.

Chapter: none (gate B3s).
"""

import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent.parent
RECORD = ROOT / "data" / "review" / "book_figures.csv"
SKIPPED = ("README.md", "appB_glossary.md")  # the glossary is built from data/glossary.csv

FIGURE = re.compile(r"(?<![\w@./\-−])(?:[−-](?=\d))?\d+(?:[.,]\d+)*%?(?![\w@])")
HEADING = re.compile(r"^(#+)\s+(.*)$")
SECTION_NUMBER = re.compile(r"^(?:Chapter\s+)?([A-Z]?\d+(?:\.\d+)*|[A-Z]\.\d+(?:\.\d+)*)\b")


def figures_in(line):
    """
    The figures in one line, in order.

    Example:
        figures_in("MRR 0.80 for q2-15, hits at 1 24, −0.41 and 18.8%")
        gives ["0.80", "1", "24", "−0.41", "18.8%"]
    """
    return FIGURE.findall(line)


def section_label(heading_text, current):
    """The section a heading starts: its number if it has one, else the heading text."""
    match = SECTION_NUMBER.match(heading_text.strip())
    return match.group(1) if match else heading_text.strip()


def parts(text):
    """
    Yield (section, place, figures) for each line of prose or table outside code.

    place is "prose", or "table N" (N counts the tables of the section from 1).
    """
    inside_code = False
    section = "(start)"
    table_number = 0
    in_table = False
    for line in text.splitlines():
        if line.startswith("```"):
            inside_code = not inside_code
            continue
        if inside_code:
            continue
        heading = HEADING.match(line)
        if heading:
            section = section_label(heading.group(2), section)
            table_number = 0
            in_table = False
            continue
        line = re.sub(r"`[^`]*`", "", line)
        if line.lstrip().startswith("|"):
            if not in_table:
                table_number += 1
                in_table = True
            if re.match(r"^\s*\|[\s:|-]+\|?\s*$", line):  # the row under the header
                continue
            yield section, f"table {table_number}", figures_in(line)
        else:
            in_table = False
            yield section, "prose", figures_in(line)


def found():
    """
    Every figure: prose figures as counts per (file, section), table figures in order.

    Returns a Counter of (file, section, place, position, figure), where position
    is the figure's place in its table (1, 2, ...) and 0 for prose.
    """
    figures = Counter()
    for path in sorted((ROOT / "book").glob("*.md")):
        if path.name in SKIPPED:
            continue
        positions = Counter()
        for section, place, values in parts(path.read_text(encoding="utf-8")):
            for value in values:
                if place == "prose":
                    figures[(f"book/{path.name}", section, place, 0, value)] += 1
                else:
                    positions[(section, place)] += 1
                    figures[(f"book/{path.name}", section, place, positions[(section, place)], value)] += 1
    return figures


def recorded():
    with open(RECORD, encoding="utf-8", newline="") as file:
        return Counter(
            {(row["file"], row["section"], row["place"], int(row["position"]), row["figure"]): int(row["count"])
             for row in csv.DictReader(file)}
        )


def write():
    with open(RECORD, "w", encoding="utf-8", newline="") as file:
        out = csv.writer(file, lineterminator="\r\n")
        out.writerow(["file", "section", "place", "position", "figure", "count"])
        for key, count in sorted(found().items(), key=lambda item: (item[0][0], item[0][1], item[0][2], item[0][3], item[0][4])):
            out.writerow([*key, count])


if __name__ == "__main__":
    if "--write" in sys.argv:
        write()
    figures = found()
    by_file = Counter()
    for (name, _, place, _, _), count in figures.items():
        by_file[(name, "table" if place != "prose" else "prose")] += count
    total = sum(figures.values())
    print(f"{total} figures")
    for (name, kind), count in sorted(by_file.items()):
        print(f"  {name} {kind}: {count}")
