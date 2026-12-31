"""
Test: the part on the data product and its calculation model
(book/data_product.md), against the NNI model.

What this file does
    The worked example is calculated again from the rounded inputs printed in
    the book, with the formulas printed in the book, and compared with the
    printed results and with the NNI model. The inputs, settings, counts and
    checks in the text are compared with the model's code and data.
"""

import math
from pathlib import Path

import pytest
from nni_model.contracts import CONTRACTS
from nni_model.data import EURO_MEMBERS, latest_snapshot
from nni_model.decomposition import BREAKS, NNIDecomposition, YearResult, part_gaps
from nni_model.dqr import ECONOMIES
from nni_model.measures import BASE_YEAR

from ragbook.ch13_model_tool import MEASURES, call_model

TEXT = (Path(__file__).parent.parent / "book" / "data_product.md").read_text(encoding="utf-8")


def rows_after(heading):
    """The cells of the first table after a heading or sentence, without its two header lines."""
    lines = TEXT[TEXT.index(heading):].splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("|"))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip().strip("*") for cell in line.strip("|").split("|")])
    return rows


def number(text):
    return float(text.replace(",", "").replace("−", "-"))


@pytest.fixture(scope="module")
def snapshot():
    return latest_snapshot()


def test_worked_example_inputs_are_the_model_inputs(snapshot):
    series = {"GDP": ("NY.GDP.MKTP.CN", 1e12), "GDP volume": ("NY.GDP.MKTP.KN", 1e12),
              "Household consumption": ("NE.CON.PRVT.CN", 1e12),
              "Household consumption volume": ("NE.CON.PRVT.KD", 1e9),
              "GNI": ("NY.GNP.MKTP.CN", 1e12), "Population": ("SP.POP.TOTL", 1e6),
              "Persons in work": ("PWT.EMP", 1e6), "Hours per worker": ("PWT.AVH", 1)}
    rows = rows_after("## A worked example")
    assert [r[0] for r in rows] == list(series)
    for name, _, *values in rows:
        code, unit = series[name]
        for year, value in zip((2022, 2023), values):
            decimals = len(value.split(".")[1])
            exact = snapshot.get("JPN", code, year) / unit
            assert abs(number(value) - exact) <= 0.5001 * 10 ** -decimals, (name, year)
    nni, gni = (snapshot.get("JPN", s, 2021) / 1e9 for s in ("NY.ADJ.NNTY.CD", "NY.GNP.MKTP.CD"))
    assert f"NNI was {nni:,.3f} billion dollars and GNI was {gni:,.3f} billion dollars" in TEXT
    assert f"so the ratio is {nni / gni:.4f}" in TEXT


def test_worked_example_calculated_from_the_printed_inputs(snapshot):
    rows = rows_after("## A worked example")
    old, new = ({r[0]: number(r[2 + i]) for r in rows} for i in (0, 1))
    ratio = 3835.811 / 5466.431

    def levels(x):
        nni = x["GNI"] * ratio
        gdp_deflator = x["GDP"] / x["GDP volume"]
        household_deflator = x["Household consumption"] / x["Household consumption volume"]
        return {"share": nni / x["GDP"], "gdp_deflator": gdp_deflator, "household_deflator": household_deflator,
                "gdp_per_head": x["GDP volume"] / x["Population"],
                "real_nni": nni / household_deflator / x["Population"],
                "per_hour": x["GDP volume"] / (x["Persons in work"] * x["Hours per worker"]),
                "hours": x["Hours per worker"], "workers": x["Persons in work"] / x["Population"]}

    a, b = levels(old), levels(new)
    change = {k: 100 * (math.log(b[k]) - math.log(a[k])) for k in a}
    expected = [change["share"], change["gdp_deflator"] - change["household_deflator"], change["gdp_per_head"],
                change["per_hour"], change["hours"], change["workers"], change["real_nni"]]
    printed = [number(r[1]) for r in rows_after("| Result for 2023 |")]
    assert printed == [round(v, 2) for v in expected]
    result = NNIDecomposition(snapshot, "JPN").year(2023)
    model = [result.c1a, result.c2, result.c4, result.c4a, result.c4b, result.c4c, result.total]
    assert printed == [round(v, 2) for v in model]
    reply = call_model("Japan", 2023, "nni_growth")
    assert (reply.shown, reply.dqr_band) == ("2.2", "Medium") and reply.flags[0].startswith("nowcast")
    assert 'is "2.2 log points", with a data quality rating of Medium, the flag "nowcast"' in TEXT


def test_inputs_table_matches_the_data_contracts():
    codes = {"emp": "PWT.EMP", "avh": "PWT.AVH"}
    rows = rows_after("### Inputs")
    found = {}
    for row in rows:
        code = row[2].split("`")[1]
        found[codes.get(code, code)] = row
    assert set(found) == set(CONTRACTS) and len(rows) == 13
    for name, contract in CONTRACTS.items():
        first, last = contract.years[0], contract.years[-1]
        assert found[name][3].startswith(f"{first} to {last}"), name
    limits = {n: (c.low, c.high) for n, c in CONTRACTS.items() if c.high != float("inf")}
    assert limits == {"SP.POP.TOTL": (1e5, 2e9), "PWT.EMP": (0.05, 1000), "PWT.AVH": (1000, 3000)}


def test_counts_settings_and_checks_in_the_text(snapshot):
    results = [r for e in ECONOMIES for r in NNIDecomposition(snapshot, e).run()]
    assert f"there are {len(results)} results for the six economies" in TEXT
    assert max(abs(g) for r in results for g in part_gaps(r).values()) < 1e-12
    checks = {e: [abs(r.chk) for r in results if r.economy == e and r.chk is not None] for e in ECONOMIES}
    india = checks.pop("IND")
    assert round(max(max(v) for v in checks.values()), 2) == 0.04
    assert sum(v > 1 for v in india) == 13 and round(max(india), 1) == 8.2
    assert [e for e in ECONOMIES if NNIDecomposition(snapshot, e).year(2025)] == ["EA21", "GBR", "IND"]
    assert BASE_YEAR == 2021 and len(EURO_MEMBERS) == 21 and set(BREAKS) == {("IND", 2019), ("IND", 2022)}
    cover = [float(n.split("covering ")[1].split("%")[0]) for n in snapshot.notes]
    assert all(97.5 < c < 98.5 for c in cover[:6]) and all(round(c, 1) == 99.9 for c in cover[6:])
    assert len(MEASURES) == 15 and sum("proxy" in m for m in MEASURES.values()) == 3
    assert call_model("China", 2022, "gni_per_head_ppp", "archive").value == 21250
    assert call_model("China", 2022, "gni_per_head_ppp").value == 22840


def test_names_in_the_code_exist():
    for field in [r[1].strip("`") for r in rows_after("The short names are used in the code only.")]:
        assert field in YearResult.__dataclass_fields__
