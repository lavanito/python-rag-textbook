"""
Tests for Chapter 14: checking answers.

What this checks
    The locked block (definitions, directions, comparisons, the question's
    premise), each check on the explanation (numbers, direction words,
    words code decides, remarks about the passages, citations, support,
    miscitation), the evidence code chooses, and the retry and fall-back.
    A stand-in replaces the language model, so no Ollama is needed.

Chapter: 14.
"""
import csv
from pathlib import Path

import pytest
from nni_model import dqr

from ragbook.ch01_python_basics import load_passages
from ragbook.ch02_minimal_pipeline import load_corpus
from ragbook.ch11_prompts import ANSWERS_800_FILE, cited_ids, load_answers, sentences
from ragbook.ch12_routing import load_last_years
from ragbook.ch13_model_tool import MEASURES, PARAMETER_FILE, ToolResult, bank_model_questions
from ragbook.ch14_answer_checks import (
    CODE_WORDS, DEMONSTRATOR_WITHHELD, EXPLAIN_SETTINGS, DIRECTION_WORDS, EXPLANATION_HEADING, NO_EXPLANATION,
    EARLIER_REVISION, SIZE_CUTS, WITHHELD, between, check_explanation, check_sentences, comparisons,
    concepts_named, defining_passages, definition_line, direction, evidence_for, explain, fair_questions,
    invented_numbers, load_definitions, load_graph, load_judgements, locked_block, overlap,
    passed, premise_line, problems_in_words, recheck_passage_answers, reply_page, revision,
    support_agreement, words_found, explanation_sentences, size, size_note, sized)


REPO = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def corpus():
    return load_corpus()


@pytest.fixture(scope="module")
def by_id(corpus):
    return {p["id"]: p for p in corpus}


@pytest.fixture(scope="module")
def definitions():
    return load_definitions()


@pytest.fixture(scope="module")
def expected():
    return {row["id"]: row for row in load_passages(PARAMETER_FILE)}


@pytest.fixture(scope="module")
def bank():
    return {q["id"]: q for q in bank_model_questions()}


def result(economy, year, value, measure="gni_per_head_ppp", edition="WDI 2026-10-08", band="Medium"):
    """A stand-in ToolResult."""
    return ToolResult(economy=economy, year=year, measure=measure, edition=edition, value=value,
                      shown=str(value), unit=MEASURES[measure]["unit"], dqr_band=band,
                      dqr_reason="test")


def stand_in(*replies):
    """A stand-in for the language model that gives these replies in turn."""
    queue = list(replies)

    def ask(messages, options):
        ask.calls.append(messages)
        return {"answer": queue.pop(0), "prompt_tokens": 1, "reply_tokens": 1, "seconds": 0.1}
    ask.calls = []
    return ask


# 14.2  The locked block -----------------------------------------------------

def test_every_measure_with_figures_has_an_approved_definition(definitions, by_id):
    assert set(definitions) == set(MEASURES)
    for row in definitions.values():
        assert row["means"]
        assert all(passage_id in by_id for passage_id in row["passages"])


def test_unpaid_work_is_named_wherever_the_domain_expert_agreed(definitions):
    clause = "unpaid work at home, such as caring, cooking and cleaning, most of it done by women"
    named = {m for m, row in definitions.items() if clause in row["leaves_out"]}
    assert named == set(MEASURES) - {"population", "spending_components", "trend_gap"}


def test_definition_line_gives_meaning_what_is_left_out_and_passages(definitions):
    line = definition_line("gni", definitions)
    assert "What it means: Gross national income" in line
    assert "What it leaves out:" in line
    assert line.endswith("See esa10-8.94.")


def test_direction_counts_any_visible_change():
    assert direction(-0.3) == "down"
    assert direction(0.6) == "up"
    assert direction(0.004) == "none"           # shows as 0.00


def test_size_bands_are_equal_thirds_of_the_revisions():
    # The cuts are the 16.5th, 33rd, 67th and 83.5th percentiles of the
    # non-zero revisions in data/series/revisions.csv.
    rows = list(csv.DictReader(open(REPO / "data" / "series" / "revisions.csv", encoding="utf-8")))
    non_zero = sorted(float(r["revision"]) for r in rows if abs(float(r["revision"])) >= 0.005)
    counts = {"small": 0, "medium": 0, "large": 0}
    for value in non_zero:
        counts[size(value)] += 1
    for count in counts.values():
        assert abs(count / len(non_zero) - 1 / 3) < 0.02
    assert SIZE_CUTS == sorted(SIZE_CUTS)
    assert size(-2.48) == "large" and size(0.3) == "small"


def test_figures_on_revisions_in_14_2_1():
    rows = list(csv.DictReader(open(REPO / "data" / "series" / "revisions.csv", encoding="utf-8")))
    revised = [(r["measure"], r["economy"], float(r["revision"])) for r in rows if abs(float(r["revision"])) >= 0.005]
    assert len(revised) == 778
    assert sum(change > 0 for _, _, change in revised) == 506
    assert len({economy for _, economy, _ in revised}) == 5

    def share_large(measure):
        sizes = [size(change) for name, _, change in revised if name == measure]
        return round(100 * sizes.count("large") / len(sizes))
    assert share_large("real_gdp_growth") == 4
    assert share_large("real_nni_per_head_ppp") == 63


def test_sized_wording_names_how_often():
    assert sized("revised down", -2.48, "revision") == \
        "revised down (a large revision, which happens about one third of the time)"
    assert size_note(-31.2, "gap") == "a large gap: about one third of revisions are this large"


def test_revision_states_the_direction_and_size():
    # q4-01: India 2016, 5710 to 5570, -2.5 log points: a large downward revision.
    item = revision(result("IND", 2016, 5710, edition="WDI 2024-03", band="Low"),
                    result("IND", 2016, 5570, band="Low"))
    assert item["direction"] == "down"
    assert "revised down (a large revision" in item["text"]
    assert "about -140" in item["text"]
    same = revision(result("IND", 2016, 5710, edition="WDI 2024-03"), result("IND", 2016, 5710))
    assert same["direction"] == "none" and "unchanged" in same["text"]


def test_gap_by_ratio_in_log_points_over_a_span():
    uk = [result("GBR", 2007, 35360), result("GBR", 2024, 62220)]
    us = [result("USA", 2007, 48330), result("USA", 2024, 85270)]
    item = between(uk, us)
    assert item["kind"] == "gap"
    assert item["direction"] == "down"           # -0.3 log points: below the 16.5th percentile
    assert "73.2% of its level" in item["text"] and "73.0% of its level" in item["text"]
    assert "73.2% of its level; a large gap" in item["text"]
    assert "lost ground (-0.3 log points; a large change" in item["text"]


def test_comparisons_skip_economies_in_the_older_edition():
    groups = {("CHN", "gdp_per_head_ppp", "latest"): [result("CHN", 2022, 23028, "gdp_per_head_ppp")],
              ("IND", "gdp_per_head_ppp", "latest"): [result("IND", 2022, 8941, "gdp_per_head_ppp")],
              ("CHN", "gdp_per_head_ppp", "archive"): [result("CHN", 2022, 21483, "gdp_per_head_ppp")],
              ("IND", "gdp_per_head_ppp", "archive"): [result("IND", 2022, 8400, "gdp_per_head_ppp")]}
    kinds = [item["kind"] for item in comparisons(groups)]
    assert kinds.count("revision") == 2
    assert kinds.count("level") == 1


def test_premise_line_names_a_false_premise_f16():
    rise = [{"kind": "time", "direction": "up"}]
    assert premise_line("Why did China's GDP per head fall?", rise) == \
        "The question assumes a fall; the figures show a rise."
    # Two editions say nothing about a revision before the first of them (17 December 2026).
    revised = [{"kind": "revision", "direction": "up"}]
    assert premise_line("Why did China's GDP per head fall?", revised) == EARLIER_REVISION["down"]
    assert premise_line("Why did it rise?", [{"kind": "revision", "direction": "down"}]) == EARLIER_REVISION["up"]
    assert premise_line("Why did it rise?", revised) is None
    assert premise_line("Why did it fall?", [{"kind": "revision", "direction": "none"}]) is None
    assert premise_line("How did China's GDP per head change?", rise) is None


def test_fallen_behind_is_a_comparison_not_a_fall():
    found = [{"kind": "time", "direction": "up"}, {"kind": "gap", "direction": "none"}]
    assert premise_line("Has the United Kingdom fallen behind the United States?", found) is None
    gained = [{"kind": "gap", "direction": "up"}]
    assert "fell behind" in premise_line("Has the UK fallen behind the US?", gained)


def test_locked_block_for_q4_02_corrects_the_premise(bank, expected, definitions):
    locked = locked_block(bank["q4-02"]["question"], expected["q4-02"], load_last_years(), definitions)
    assert locked["text"].startswith(EARLIER_REVISION["down"])
    assert sum("revised up" in line for line in locked["comparisons"]) == 2
    assert "What it leaves out" in locked["text"]


def test_locked_block_for_q5_02_gives_the_size(bank, expected, definitions):
    locked = locked_block(bank["q5-02"]["question"], expected["q5-02"], load_last_years(), definitions)
    assert locked["premise"] is None
    assert any("United Kingdom lost ground (-0.3 log points; a large change" in line for line in locked["comparisons"])
    assert "Figures (calculated from the data)" in locked["text"]


def test_new_questions_on_a_near_measure_say_so(definitions):
    questions = {q["id"]: q for q in fair_questions()}
    assert {i for i, q in questions.items() if q.get("nearest")} == {"f-03", "f-04", "f-06"}
    for i in ("f-03", "f-04", "f-06"):
        locked = locked_block(questions[i]["question"], questions[i], load_last_years(), definitions)
        assert locked["text"].startswith("The exact measure asked for is not in the data.")


def test_ids_before_sentences_belong_to_the_sentence_after():
    # f-08 retry: every id before its sentence, and "i.e." inside a sentence.
    text = ("[sna08-2.144] By deducting the consumption of fixed capital from GNI, NNI is obtained. "
            "[esa10-8.94] National income is an income concept, more significant in net terms, "
            "i.e. after deduction of the consumption of fixed capital.")
    found = explanation_sentences(text)
    assert len(found) == 2
    assert found[1].startswith("[esa10-8.94] National income") and found[1].endswith("fixed capital.")


def test_ids_after_sentences_still_work():
    assert explanation_sentences("GDP is output [a-1]. GNI is income. [b-2]") == \
        ["GDP is output [a-1].", "GNI is income. [b-2]"]


def test_ids_are_compared_without_capitals(by_id):
    sentence = "Depreciation is the decline in the value of fixed assets [sna25-a4.59]."
    problems = check_sentences(sentence, [by_id["sna25-A4.59"]])
    assert not any("not given" in p for p in problems)


# 14.3  Numbers ----------------------------------------------------------------

def test_invented_numbers_ignore_passage_ids_f15():
    assert invented_numbers("It fell by 140 [esa10-8.94].", "5710 and 5570") == ["140"]
    assert invented_numbers("See [esa10-8.94] and [sna25-A4.10].", "") == []


# 14.4  Direction words and words code decides -------------------------------

def test_direction_words_are_found():
    text = "Prices rose, output fell, the gap narrowed and India caught up; revised down."
    assert words_found(DIRECTION_WORDS, text) == ["caught up", "fell", "narrowed", "revised down", "rose"]


def test_known_misses_and_false_alarms_of_the_word_list():
    # Misses: comparisons and rankings without the listed words (14.4.3 has them).
    assert words_found(DIRECTION_WORDS, "Income is more than in 2010 and above the trend.") == []
    ranking = "The US ranks first and Japan last."
    assert words_found(DIRECTION_WORDS, ranking) == [] and invented_numbers(ranking, "") == []
    # "Reduces" is not in the list either (14.4.4).
    assert words_found(DIRECTION_WORDS, "which reduces the estimated GDP per head") == []
    # False alarm: a negation still contains the word.
    assert words_found(DIRECTION_WORDS, "Neither fell.") == ["fell"]


def test_words_that_code_decides_f17_f18():
    text = "The figure is estimated and a proxy. DQR Medium. Passed to an analyst."
    assert words_found(CODE_WORDS, text) == ["dqr", "estimated", "passed to an analyst", "proxy"]


# 14.5  Citations, support and miscitation -----------------------------------

def test_strict_citation_rule(by_id):
    evidence = [by_id["ppp23-1.31"]]
    problems = check_sentences("PPPs are statistical constructs [ppp23-1.31]. They are useful.", evidence)
    assert problems == ["Sentence 2 has no passage id: 'They are useful.'"]
    problems = check_sentences("PPPs are statistical constructs [esa10-11.2.7].", evidence)
    assert problems == ["Sentence 1 cites esa10-11.2.7, which you were not given."]


def test_support_is_word_overlap_with_the_passage_text_only(by_id):
    assert overlap("PPPs are statistical constructs [ppp23-1.31].", by_id["ppp23-1.31"]) == 1.0
    # The scope note says GDI is not real gross domestic income; the BEA text does not.
    assert overlap("real gross domestic income", by_id["bea-ch2-ndp-gni"]) < \
        overlap("real gross domestic income", {"text": by_id["bea-ch2-ndp-gni"]["scope_note"]})


def test_miscitation_is_found_domain_expert_row_7(by_id):
    sentence = ("The theory of purchasing power parity assumes that all goods are internationally "
                "tradable and that currency demand is driven solely by trade, but in reality, these "
                "assumptions do not hold. [ppp23-1.17]")
    evidence = [by_id[i] for i in ("ppp23-1.14", "ppp23-1.13", "ppp23-1.17")]
    problems = check_sentences(sentence, evidence)
    assert any("its words are in ppp23-1.13" in p for p in problems)


def test_first_sentence_must_cite_the_defining_passage(by_id):
    evidence = [by_id["sna08-15.187"], by_id["ppp23-1.13"]]
    problems = check_sentences("PPP theory needs arbitrage [ppp23-1.13].", evidence,
                               must_cite_first=["sna08-15.187"])
    assert "Sentence 1 must cite the defining passage: sna08-15.187." in problems


def test_no_explanation_passes_and_remarks_about_passages_fail(by_id):
    locked = {"text": ""}
    assert passed(check_explanation(NO_EXPLANATION, "q", locked, []))
    checks = check_explanation("The passage does not define it [ppp23-1.13].", "q", locked,
                               [by_id["ppp23-1.13"]])
    assert checks["passage_talk"] == ["passage"]


def test_chapter_11_answers_rechecked_without_a_model(corpus):
    found = recheck_passage_answers(load_answers(ANSWERS_800_FILE), corpus)
    assert len(found) == 32
    assert any("esa10-11.2.7" in p for p in found["q2-31"])
    assert found["q2-10"] == []                  # every sentence cited and supported


def test_citations_in_the_chapter_11_answers():
    counts = []
    for record in load_answers(ANSWERS_800_FILE):
        pieces = sentences(record["answer"])
        counts.append((sum(not cited_ids(piece) for piece in pieces), len(pieces)))
    assert (sum(none for none, _ in counts), sum(total for _, total in counts)) == (122, 262)
    assert sum(none == 0 for none, _ in counts) == 3


def test_the_three_runs_are_as_printed_in_14_7_and_14_8():
    folder = REPO / "data" / "answers"
    shown = {}
    for name in ("ch14_explanations", "ch14_explanations_review", "a5_explanations"):
        records = load_answers(folder / f"{name}.jsonl")
        assert len(records) == 24
        table = {}
        for fair in (False, True):
            statuses = [r["status"] for r in records if r["id"].startswith("f-") == fair]
            table[fair] = [statuses.count(s) for s in ("lookup", "passed", "passed on retry", "dropped")]
        shown[name] = {r["id"] for r in records if r["status"].startswith("passed")
                       and r["attempts"][-1]["reply"].strip() != NO_EXPLANATION}
        if name == "ch14_explanations":
            assert table == {False: [2, 2, 0, 10], True: [1, 4, 1, 4]}
        if name == "ch14_explanations_review":
            assert table == {False: [2, 3, 2, 7], True: [1, 5, 2, 2]}
    assert shown == {"ch14_explanations": set(), "ch14_explanations_review": {"f-07", "f-08"},
                     "a5_explanations": {"f-08", "f-09"}}


def test_domain_experts_judgements_are_kept_and_scored(corpus):
    judgements = load_judgements()
    assert len(judgements) == 20
    assert sum(row["support"] == "Supported" for row in judgements) == 19
    rows = support_agreement(judgements, load_answers(ANSWERS_800_FILE), corpus)
    failing = {row["row"] for row in rows if not row["code_passes"]}
    assert {"7", "15"} <= failing                # both miscited
    # The check passes 17 sentences but agrees with him on 16: three he judged Supported fail, and one he judged
    # Partly passes. Chapter 15 printed 17 until 16 December 2026.
    assert sum(row["code_passes"] for row in rows) == 17
    assert sum((row["expert_support"] == "Supported") == row["code_passes"] for row in rows) == 16


# 14.6  Evidence, retry and fall-back ---------------------------------------

def test_concepts_named_finds_the_longest_name_first():
    things, triplets = load_graph()
    assert concepts_named("What are the terms of trade?", things) == ["terms_of_trade"]
    assert defining_passages(["terms_of_trade"], triplets) == (["sna08-15.187"], [])


def test_evidence_respects_the_licence_filter_and_the_cap(bank, expected, definitions, corpus):
    question = bank["q5-03"]
    locked = locked_block(question["question"], expected["q5-03"], load_last_years(), definitions)
    graph = load_graph()
    evidence, _, _ = evidence_for(question["question"], locked, question["route"], question["class"],
                                  corpus, graph, definitions)
    assert len(evidence) <= 5
    commercial, _, _ = evidence_for(question["question"], locked, question["route"], question["class"],
                                    corpus, graph, definitions, use_mode="commercial")
    assert all(p["licence_class"] == "open" for p in commercial)


def test_lookups_get_no_explanation():
    ask = stand_in()
    assert explain("q", "Q1", {"text": ""}, [], [], ask) == {"status": "lookup", "shown": None,
                                                             "attempts": []}
    assert ask.calls == []


def test_one_retry_names_the_problems_then_passes(by_id):
    evidence = [by_id["ppp23-1.31"]]
    ask = stand_in("PPPs rose by 140 [ppp23-1.31].", "PPPs are statistical constructs [ppp23-1.31].")
    outcome = explain("How precise are PPPs?", "Q3", {"text": ""}, evidence, [], ask)
    assert outcome["status"] == "passed on retry"
    retry_note = ask.calls[1][-1]["content"]
    assert "140" in retry_note and "rose" in retry_note


def test_two_failures_drop_the_explanation(by_id):
    locked = {"text": "Figures (calculated from the data)"}
    ask = stand_in("It fell.", "It fell again.")
    outcome = explain("q", "Q3", locked, [by_id["ppp23-1.31"]], [], ask)
    assert outcome["status"] == "dropped"
    page = reply_page(locked, outcome)
    assert WITHHELD in page and DEMONSTRATOR_WITHHELD in page
    assert EXPLANATION_HEADING not in page


def test_problems_in_words_for_the_retry():
    lines = problems_in_words({"numbers": ["140"], "directions": ["fell"], "code_words": [],
                               "passage_talk": [], "citations": ["Sentence 1 has no passage id: 'x'"]})
    assert lines[0] == "It contains numbers not in the locked block: 140."
    assert lines[-1].startswith("Sentence 1")


def test_explanation_settings_fit_the_longest_prompt():
    # The longest prompt used 4087 tokens on 16 November 2026; the new DQR reasons made it longer.
    assert EXPLAIN_SETTINGS["num_ctx"] == 8192 and EXPLAIN_SETTINGS["temperature"] == 0
