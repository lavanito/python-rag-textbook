"""
The formulas that link measures (data/knowledge_graph/measure_formulas.csv),
checked on every figure the page holds (app/data/figures.json).

Decision 15 (Lavan, 9 Dec 2026): each built_from fact in the knowledge graph
carries its formula, and each formula marked as an identity is checked here
on the stored figures, for every economy, year and edition where the inputs
exist. A formula that cannot be checked from the stored figures says why.
"""

import csv
import json
import math
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FORMULAS = list(csv.DictReader(open(ROOT / "data" / "knowledge_graph" / "measure_formulas.csv",
                                    encoding="utf-8", newline="")))
VOCABULARY = {row["id"]: row for row in csv.DictReader(
    open(ROOT / "data" / "knowledge_graph" / "controlled_vocabulary.csv", encoding="utf-8", newline=""))}
RESULTS = json.load(open(ROOT / "app" / "data" / "figures.json", encoding="utf-8"))["results"]
KINDS = {"identity", "identity except the euro area", "publisher's definition"}
EXACT = 1e-9                       # log points, or a share for ratios: rounding error only
EURO_AREA_LIMIT = 0.19             # log points: the stated bound for row 5 (valid_for)


def value(economy, year, measure, edition):
    found = RESULTS.get(f"{economy}|{year}|{measure}|{edition}")
    return None if found is None else found["value"]


def growth_records():
    for key, found in RESULTS.items():
        economy, year, measure, edition = key.split("|")
        if measure == "nni_growth" and found["value"] is not None:
            yield economy, int(year), edition, found


def log_change(economy, year, measure, edition):
    old, new = value(economy, year - 1, measure, edition), value(economy, year, measure, edition)
    return None if None in (old, new) else 100 * (math.log(new) - math.log(old))


def test_every_formula_names_measures_and_a_known_kind():
    for row in FORMULAS:
        assert VOCABULARY[row["measure"]]["scheme"] == "measure", row["row"]
        for source in row["built_from"].split("|"):
            assert VOCABULARY[source.strip()]["scheme"] == "measure", row["row"]
        assert row["kind"] in KINDS, row["row"]
        assert row["formula"].split("[")[0].strip(), row["row"]
        assert row["check"] and row["evidence"], row["row"]


def test_row_1_real_nni_per_hour():
    checked = 0
    for key, found in RESULTS.items():
        economy, year, measure, edition = key.split("|")
        if measure != "real_nni_per_hour" or found["value"] is None:
            continue
        per_head = value(economy, year, "real_nni_per_head_ppp", edition)
        rate = value(economy, year, "employment_rate", edition)
        hours = value(economy, year, "average_hours", edition)
        if None in (per_head, rate, hours):
            continue
        assert found["value"] == pytest.approx(per_head / (rate / 100 * hours), rel=EXACT), key
        checked += 1
    assert checked > 100


@pytest.mark.parametrize("row, part, measure", [("2", None, "real_nni_per_head_ppp"),
                                                ("3", "C4b", "average_hours"),
                                                ("4", "C4c", "employment_rate")])
def test_rows_2_to_4_growth_parts_are_log_changes_of_measures(row, part, measure):
    checked = 0
    for economy, year, edition, found in growth_records():
        stated = found["value"] if part is None else found["parts"].get(part)
        change = log_change(economy, year, measure, edition)
        if None in (stated, change):
            continue
        assert abs(stated - change) < EXACT, (row, economy, year, edition)
        checked += 1
    assert checked > 100


def test_row_5_output_per_hour_matches_except_the_euro_area():
    largest = {}
    for economy, year, edition, found in growth_records():
        change = log_change(economy, year, "gdp_per_hour", edition)
        if None in (found["parts"].get("C4a"), change):
            continue
        gap = abs(found["parts"]["C4a"] - change)
        largest[economy] = max(largest.get(economy, 0.0), gap)
    assert set(largest) >= {"USA", "GBR", "CHN", "IND", "JPN", "IRL", "EA21"}
    assert all(gap < EXACT for economy, gap in largest.items() if economy != "EA21")
    assert EXACT < largest["EA21"] <= EURO_AREA_LIMIT


def test_parts_add_up_to_the_total():
    for economy, year, edition, found in growth_records():
        parts = found["parts"]
        assert abs(parts["C1a"] + parts["C2"] + parts["C4"] - found["value"]) < EXACT
        if parts.get("C4a") is not None:
            assert abs(parts["C4a"] + parts["C4b"] + parts["C4c"] - parts["C4"]) < EXACT


def test_row_12_income_gap_is_the_log_change_of_nni_as_a_share_of_gdp():
    checked = 0
    for economy, year, edition, found in growth_records():
        change = log_change(economy, year, "nni_share_of_gdp", edition)
        if change is None:
            continue
        assert abs(found["parts"]["C1a"] - change) < EXACT, (economy, year, edition)
        checked += 1
    assert checked > 100


def test_row_13_prices_and_volumes_add_up_and_volumes_are_real_gdp_growth():
    checked = 0
    for key, found in RESULTS.items():
        economy, year, measure, edition = key.split("|")
        if measure != "gdp_growth_split":
            continue
        parts = found["parts"]
        assert abs(parts["prices"] + parts["volumes"] - found["value"]) < EXACT, key
        assert abs(parts["volumes"] - value(economy, int(year), "real_gdp_growth", edition)) < EXACT, key
        checked += 1
    assert checked > 100


def test_row_5_the_euro_area_gap_comes_from_the_weights():
    """The members' growth is the same in both series; only the weights used to add them differ."""
    from nni_model.crosschecks import load_inputs
    from nni_model.data import EURO_MEMBERS
    inputs = load_inputs()

    def growth(economy, series, year):
        return 100 * math.log(inputs.get(economy, series, year) / inputs.get(economy, series, year - 1))

    years = []
    for economy, year, edition, found in growth_records():
        change = log_change(economy, year, "gdp_per_hour", edition)
        if economy != "EA21" or None in (found["parts"].get("C4a"), change):
            continue
        for member in EURO_MEMBERS:
            assert abs(growth(member, "NY.GDP.MKTP.KN", year) - growth(member, "NY.GDP.MKTP.PP.KD", year)) < 1e-6
        weights = growth(economy, "NY.GDP.MKTP.KN", year) - growth(economy, "NY.GDP.MKTP.PP.KD", year)
        assert abs(found["parts"]["C4a"] - change - weights) < 1e-6
        years.append(year)
    assert years == list(range(2001, 2024))
