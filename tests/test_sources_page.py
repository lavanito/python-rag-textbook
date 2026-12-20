"""
Test: the figures in SOURCES.md equal the stored reply behind the pictures.

What this checks
    SOURCES.md gives the source of each figure in the pictures (Lavan,
    20 December 2026: always state the edition and where the full sources
    are). Its six figures, years, edition and ratings are compared with the
    three replies to question amb-01.

Chapter: none (pictures, gates V2 and V3).
"""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent


def test_figures_equal_the_stored_reply():
    text = (ROOT / "SOURCES.md").read_text(encoding="utf-8")
    bank = json.loads((ROOT / "app/data/bank_replies.json").read_text(encoding="utf-8"))["replies"]
    options = {o["aspect"]: o for r in bank if r["id"] == "amb-01"
               for o in r["modes"]["non-commercial"]["options"]}
    for aspect, name in {"living standards": "Real NNI per head", "growth": "Growth in real GDP",
                         "productivity": "Real GDP per hour worked"}.items():
        reply = options[aspect]["locked"].split("Comparisons")[0]
        year = options[aspect]["parameters"]["years"][0]
        values = re.findall(r": ([\d.]+) (?:constant|log points)", reply)
        rating = re.search(r"DQR (\w+)", reply).group(1)
        row = next(line for line in text.splitlines() if line.startswith(f"| {name}, {year} |"))
        assert [c.strip() for c in row.split("|")[2:4]] == values
        assert row.rstrip(" |").endswith(rating)
        assert "edition WDI 2026-10-08" in reply
    assert "edition of 8 October 2026" in text


def test_spreadsheet_shows_the_same_figures():
    """Our figures in data/figures_check.xlsx equal the six on the page."""
    openpyxl = pytest.importorskip("openpyxl")
    sheet = openpyxl.load_workbook(ROOT / "data/figures_check.xlsx", data_only=True)["Summary"]
    text = (ROOT / "SOURCES.md").read_text(encoding="utf-8")
    page = [float(c) for line in text.splitlines() if re.match(r"\| (Real|Growth).*, \d{4} \|", line)
            for c in line.split("|")[2:4]]
    shown = [sheet[f"C{r}"].value for r in range(6, 12)]
    recalculated = [sheet[f"D{r}"].value for r in range(6, 12)]
    assert shown == page
    for value, figure in zip(recalculated, page):
        decimals = 2 if figure < 10 else 0
        assert round(value, decimals) == figure
