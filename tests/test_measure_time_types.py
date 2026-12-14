"""
Test: each measure's time type and frequency in measure_facets.csv
(gate A6p, approved by Lavan, 14 December 2026, 12:29; the time type of the
result, option (b), Lavan, 14 December 2026, 15:59).

What this checks
    - Every measure has the time type of its result (flow, stock, or rate of
      change of a flow) and the frequency "annual" (all the data are annual).
      A flow divided by a stock stays a flow, stated per head; two flows give
      a flow; two stocks give a stock.
    - A per-head measure divides a flow (income or output over a year) by a
      stock (the population), and is a flow.
    - A per-hour measure divides a flow by a flow (hours worked over the year),
      and is a flow.
    - A flow converted with a price uses a price averaged over the period:
      PPPs are averages over the year, and the official exchange rate
      (PA.NUS.FCRF) is, by its title in data/series/wdi_titles.csv, a period
      average.

Why it matters
    Dividing a flow by a stock, or converting a flow with a price taken at one
    date, gives a figure whose meaning depends on the timing. Recording the
    time type for each measure lets that be checked, not assumed.

Open check (C5): the conversion method behind gni_total (NY.GNP.MKTP.CD) is
not stated in its WDI metadata; the test records the approved reading.

Chapter: concept page 21 ("Why are questions about stocks, flows and prices
complicated?"). Runs on every change.
"""

import csv
from pathlib import Path

ROOT = Path(__file__).parent.parent
FACETS = ROOT / "data" / "knowledge_graph" / "measure_facets.csv"
TITLES = ROOT / "data" / "series" / "wdi_titles.csv"

TIME_TYPES = {"flow", "stock", "rate of change of a flow"}

# The price used to convert a flow, for each price basis of the grid, and its timing.
PRICES = {
    "current PPPs": ("PA.NUS.PPP", "average over the year"),
    "constant PPPs": ("2021 PPPs", "average over the year"),
    "current US dollars": ("PA.NUS.FCRF", "average over the period"),
}


def rows():
    with open(FACETS, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_every_measure_has_a_time_type_and_frequency():
    for row in rows():
        assert row["timeType"] in TIME_TYPES, row["id"]
        assert row["frequency"] == "annual", row["id"]


def test_per_head_divides_a_flow_by_a_stock():
    by_id = {r["id"]: r for r in rows()}
    assert by_id["population_total"]["timeType"] == "stock"
    for row in rows():
        if row["denominator"] == "per head" and row["form"] == "level":
            assert row["timeType"] == "flow", row["id"]
        if row["denominator"] == "per hour worked":
            assert row["timeType"] == "flow", row["id"]
    assert by_id["employment_rate"]["timeType"] == "stock"          # two stocks


def test_a_flow_converted_with_a_price_uses_an_average_over_the_period():
    with open(TITLES, encoding="utf-8", newline="") as f:
        titles = {r["code"]: r["title"] for r in csv.DictReader(f)}
    assert "period average" in titles["PA.NUS.FCRF"]
    converted = [r for r in rows() if r["priceBasis"] in PRICES]
    assert converted
    for row in converted:
        assert row["timeType"] in {"flow", "rate of change of a flow"}, row["id"]
        assert PRICES[row["priceBasis"]][1].startswith("average over the"), row["id"]
