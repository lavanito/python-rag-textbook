"""
Test: the replies corrected on 17 December 2026 answer the questions asked.

What this checks
    Earlier tests compared each reply with its label, and three labels were
    wrong. Here, the four replies are compared with what the question bank's
    "expected" field asks for, worked out again from the World Bank series.

Also: the ratings of the two new measures come from the ratings already
approved for their inputs, and the nearest-measure sentence opens a reply
only where its label says so.

Chapters 13 and 14. Runs on every change.
"""

import json
import math
from pathlib import Path

import pytest
from nni_model import dqr

from ragbook.ch12_routing import load_last_years
from ragbook.ch13_model_tool import (MEASURES, call_model, gdp_growth_parts, load_edition, reply_parameters)
from ragbook.ch14_answer_checks import NEAREST, load_definitions, locked_block

ROOT = Path(__file__).resolve().parent.parent
REPLIES = {r["id"]: r for r in json.loads((ROOT / "app" / "data" / "bank_replies.json").read_text(
    encoding="utf-8"))["replies"]}
SIX = ["USA", "EA21", "GBR", "JPN", "CHN", "IND"]


def locked(question_id):
    return REPLIES[question_id]["modes"]["non-commercial"]["locked"]


def test_q6_03_gives_the_size_of_the_gap():
    s = load_edition("latest")
    last = max(y for y in s.years("EA21", "NY.ADJ.NNTY.CD"))
    ratio = s.get("EA21", "NY.ADJ.NNTY.CD", last) / s.get("EA21", "NY.GNP.MKTP.CD", last)
    share = 100 * ratio * s.get("EA21", "NY.GNP.MKTP.CN", 2025) / s.get("EA21", "NY.GDP.MKTP.CN", 2025)
    assert f"NNI as a share of GDP: {share:.1f} per cent of GDP in 2025" in locked("q6-03")
    assert "100 less this share is the gap between GDP and NNI" in locked("q6-03")


def test_q3_02_splits_growth_into_prices_and_volumes():
    s = load_edition("latest")
    nominal, real = ([s.get("GBR", code, y) for y in (2024, 2025)] for code in ("NY.GDP.MKTP.CN", "NY.GDP.MKTP.KN"))
    total, volumes = (100 * math.log(new / old) for old, new in (nominal, real))
    assert f"{total:.1f} log points from 2024 to 2025; made up of prices {total - volumes:.1f}, " \
           f"volumes {volumes:.1f}" in locked("q3-02")
    assert "deflator mix" not in locked("q3-02")


def test_q6_02_gives_the_level_and_the_change():
    change = call_model("IND", 2023, "nni_growth").parts["C4a"]
    assert "Real GDP per hour worked" in locked("q6-02")
    assert f"output per hour worked about {change:.1f}" in locked("q6-02")


def test_q4_02_quotes_the_earlier_revision():
    for mode in REPLIES["q4-02"]["modes"].values():
        assert "$6,757" in mode["locked"] or "6,757" in mode["locked"]


@pytest.mark.parametrize("economy", SIX)
def test_ratings_of_the_new_measures_come_from_approved_ratings(economy):
    gdp = dqr.RATINGS["real_gdp"]
    assert call_model(economy, 2018, "gdp_growth_split").dqr_band == dqr.NAMES[gdp["P1"][economy][0]]
    share = call_model(economy, 2018, "nni_share_of_gdp")
    assert share.dqr_band == dqr.NAMES[min(gdp["P4"][economy][0], dqr.RATINGS["gni_nni"]["P4"][economy][0])]
    assert share.flags == []                                        # published for all six to 2018
    nowcast = call_model(economy, 2022, "nni_share_of_gdp")
    assert nowcast.flags and nowcast.dqr_band in ("Medium", "Low")


def test_a_missing_year_gives_no_split():
    assert gdp_growth_parts(load_edition("latest"), "GBR", 2000) is None


def test_nearest_sentence_only_where_the_label_says_so():
    label = {"economies": ["CHN"], "years": ["2020"], "measures": ["real_nni_per_head_ppp"],
             "editions": ["latest"], "change": False}
    plain = locked_block("China's real NNI?", label, load_last_years(), load_definitions())["text"]
    near = locked_block("China's real NNI?", dict(label, nearest=True), load_last_years(), load_definitions())["text"]
    sentence = NEAREST.format(measures=MEASURES["real_nni_per_head_ppp"]["description"])
    assert near == f"{sentence}\n\n{plain}"
    assert not any(p.get("nearest") for p in reply_parameters().values())


def test_corrected_explanations_belong_to_the_replies_as_they_are_now():
    """Each saved explanation was written from the figures shown now, or shows the date it was written."""
    path = ROOT / "data" / "answers" / "corrected_explanations.jsonl"
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
    assert {(r["id"], r["use_mode"]) for r in records} == {
        (i, m) for i in ("q6-02", "q6-03", "q3-02", "q4-02") for m in ("non-commercial", "commercial")}
    for r in records:
        shown = REPLIES[r["id"]]["modes"][r["use_mode"]]
        same = shown["locked"].startswith(r["locked"]["text"].split("\n\nWhat the measures mean")[0])
        # q3-02 has the recent-year rating of 20 December 2026; its explanation is test data, kept as written.
        assert same or r["id"] == "q3-02"
        if not same and r["status"].startswith("passed"):
            assert "Written on 17 December 2026" in shown["explanation"]["text"]
        assert shown["explanation"]["status"] == r["status"] and shown["evidence"] == r["evidence"]
