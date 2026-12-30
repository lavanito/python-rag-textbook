"""
Tests for Chapter 12: keyword routing.

None needs the model. The rules were written with the bank in view, so the
count on the bank is a training score, not a test of new questions.
"""
from ragbook.ch01_python_basics import load_passages
from ragbook.ch02_minimal_pipeline import load_corpus
from ragbook.ch03_keyword_search import QUESTION_FILE
from ragbook.ch12_routing import (
    CLASSES, ESCALATION_REASONS, beyond_the_edge, beyond_the_edge_message, load_last_years,
    route_bank_ragged, EXAMPLE_IDS, FALL_BACK_RULES, combine, escalation_message, route_bank_revised, route_question_revised, ROUTER_FILE, ROUTER_SETTINGS, ROUTES, TEST_FILE, count_right,
    corpus_words, economies_named, load_titles, read_router_reply, route_bank, route_question,
    route_with_model, router_messages,
)

QUESTIONS = load_passages(QUESTION_FILE)
WORDS = corpus_words(load_corpus())
TITLES = load_titles()


def route(question):
    return route_question(question, WORDS, TITLES)


def test_titles():
    assert len(TITLES) == 17
    assert TITLES["NY.GNP.PCAP.PP.CD"] == "GNI per capita, PPP (current international $)"


def test_economies_are_whole_words():
    assert economies_named("Is China catching up with the United States?") == ["United States", "China"]
    assert economies_named("Can US and euro area growth be compared?") == ["United States", "euro area"]
    assert economies_named("Why is this so, because of prices?") == []
    assert economies_named("What is GDP in Indiana?") == []


def test_refusals_come_first():
    assert route("What will China's GDP be in 2030?") == ("OUT", "escalate", "forecast")
    assert route("Should the Bank of England cut interest rates?") == ("OUT", "escalate", "policy advice")
    assert route("Is the euro area's growth sustainable?") == ("OUT", "escalate", "judgement")
    # "Should" alone is not advice: this is a definition question.
    assert route("Should annual price and volume indices be chained?")[:2] == ("Q2", "R4")


def test_series_name_is_r1_only_for_a_known_code():
    assert route("What is the exact name of the World Bank series SP.POP.TOTL?") == ("Q1", "R1", "series name")
    assert route("What is the exact name of the World Bank series XX.NOT.REAL?")[1] != "R1"


def test_vague_unless_a_year_is_given():
    assert route("Is the UK falling behind?")[:2] == ("AMB", "clarify")
    assert route("Has the United Kingdom fallen behind the United States since 2007?")[:2] == ("Q5", "R2")


def test_outside_the_corpus_only_when_no_other_rule_matches():
    assert route("What is the best restaurant in Dublin?") == ("OUT", "escalate", "outside the corpus")
    assert route("What is double deflation?") == ("Q2", "R4", "definition (default)")


def test_bank_score():
    records = route_bank(QUESTIONS, WORDS, TITLES)
    # Every question is routed as labelled. q5-04 was relabelled Q2, R4 on
    # 3 November 2026; as Q5 it was the one miss, since it names no economy.
    assert count_right(records) == {"questions": 56, "class": 56, "route": 56, "both": 56}


def test_held_out_score_before_any_rule_change():
    # The vertical domain expert's 32 questions of 5 November 2026, scored with the rules as they
    # stood (commit a83ba07). This records the first score; later rule changes
    # are scored separately and do not change this test's file or rules.
    held_out = load_passages(QUESTION_FILE.parent / "routing_test_5_november.jsonl")
    assert len(held_out) == 32
    assert sum(question["class"] == "OUT" for question in held_out) == 5


def test_held_out_rules_score():
    # The first score on the test set, rules unchanged (5 November 2026).
    held_out = load_passages(TEST_FILE)
    assert count_right(route_bank(held_out, WORDS, TITLES)) == {
        "questions": 32, "class": 19, "route": 20, "both": 19}


def test_labels_use_the_agreed_codes():
    for question in QUESTIONS + load_passages(TEST_FILE):
        assert question["class"] in CLASSES, question["id"]
        assert question["route"] in ROUTES, question["id"]


def test_examples_cover_every_class_and_are_not_in_the_test_set():
    examples = [question for question in QUESTIONS if question["id"] in EXAMPLE_IDS]
    assert len(examples) == len(EXAMPLE_IDS)
    assert {question["class"] for question in examples} == set(CLASSES)
    test_texts = {question["question"] for question in load_passages(TEST_FILE)}
    assert not test_texts & {question["question"] for question in examples}


def test_router_messages():
    examples = [{"question": "What is GDI?", "class": "Q2", "route": "R4"}]
    messages = router_messages("What is NDP?", examples, TITLES)
    assert [m["role"] for m in messages] == ["system", "user", "assistant", "user"]
    assert "SP.POP.TOTL" in messages[0]["content"]
    assert messages[2]["content"] == "Q2 R4"
    assert messages[-1]["content"] == "What is NDP?"


def test_read_router_reply():
    assert read_router_reply("Q6 R4+R2") == ("Q6", "R4+R2")
    assert read_router_reply("Class: Q7 R5>R2.") == ("Q7", "R5>R2")
    assert read_router_reply("AMB clarify") == ("AMB", "clarify")
    assert read_router_reply("I think this is a definition") == ("none", "none")


def test_router_settings():
    assert ROUTER_SETTINGS["temperature"] == 0
    assert ROUTER_SETTINGS["num_predict"] == 20
    assert ROUTER_SETTINGS["seed"] == 42


def test_model_router_with_a_stand_in():
    def stand_in(messages, options):
        return {"answer": "Q2 R4", "prompt_tokens": 900, "reply_tokens": 4,
                "seconds": 1.5, "done_reason": "stop"}
    records = route_with_model(QUESTIONS[:3], [], TITLES, stand_in, "bank")
    assert [r["found_class"] for r in records] == ["Q2", "Q2", "Q2"]
    assert all(r["class_right"] for r in records)


def test_saved_model_router_replies():
    # The horizontal domain expert's laptop run of 5 November 2026: 77 replies in 3.3 minutes.
    import pytest
    if not ROUTER_FILE.exists():
        pytest.skip("no saved router replies yet")
    from ragbook.ch11_prompts import load_answers
    records = load_answers(ROUTER_FILE)
    bank = [r for r in records if r["test_set"] == "bank"]
    test = [r for r in records if r["test_set"] == "test"]
    assert (len(bank), len(test)) == (45, 32)
    assert not {r["id"] for r in bank} & set(EXAMPLE_IDS)
    assert all(r["found_class"] != "none" for r in records)
    assert count_right(bank) == {"questions": 45, "class": 39, "route": 39, "both": 37}
    assert count_right(test) == {"questions": 32, "class": 17, "route": 17, "both": 15}
    # On the test set the rules and the model miss mostly different questions.
    rules = {r["id"]: r for r in route_bank(load_passages(TEST_FILE), WORDS, TITLES)}
    right = lambda r: r["class_right"] and r["route_right"]
    both_wrong = [r["id"] for r in test if not right(r) and not right(rules[r["id"]])]
    assert both_wrong == ["t-02", "t-03", "t-21", "t-26", "t-28", "t-31", "t-32"]


def test_combined_router_on_the_test_set():
    # Rules first; the model decides only where a fall-back rule decided.
    # Rule fixed on 5 November 2026 before the score was computed.
    import pytest
    if not ROUTER_FILE.exists():
        pytest.skip("no saved router replies yet")
    from ragbook.ch11_prompts import load_answers
    assert FALL_BACK_RULES == ["definition (default)", "outside the corpus"]
    model = [r for r in load_answers(ROUTER_FILE) if r["test_set"] == "test"]
    combined = combine(route_bank(load_passages(TEST_FILE), WORDS, TITLES), model)
    assert sum(r["decided_by"] == "model" for r in combined) == 21
    assert count_right(combined) == {"questions": 32, "class": 18, "route": 17, "both": 16}


def test_revised_rules():
    def revised(question):
        return route_question_revised(question, WORDS, TITLES)
    assert revised("https://data.worldbank.org/indicator/SP.POP.TOTL") == ("Q1", "R1", "series code")
    assert revised("What does the code XX.NOT.REAL mean?")[:2] == ("OUT", "escalate")
    assert revised("How does the UK compare with Norway?")[2] == "economy not in the data"
    assert revised("What was GDP in Japan in 2027?")[2] == "beyond the data"
    assert revised("What was Irish GNI in 2010?")[:2] == ("Q1", "R2")
    # The first-round rules still decide everything else.
    assert revised("What is double deflation?") == ("Q2", "R4", "definition (default)")


def test_revised_rules_scores():
    # Second round (5 November 2026). The bank is unchanged at 56 of 56; the
    # test-set score is a training score, since the rules were revised after
    # reading its misses.
    assert count_right(route_bank_revised(QUESTIONS, WORDS, TITLES))["both"] == 56
    records = route_bank_revised(load_passages(TEST_FILE), WORDS, TITLES)
    assert count_right(records) == {"questions": 32, "class": 26, "route": 26, "both": 26}
    wrong = [r["id"] for r in records if not (r["class_right"] and r["route_right"])]
    assert wrong == ["t-05", "t-08", "t-17", "t-19", "t-28", "t-31"]


def test_escalation_messages():
    # Every rule that escalates has a reason and a message (6 November 2026).
    escalating = {r["rule"] for r in route_bank_revised(QUESTIONS + load_passages(TEST_FILE), WORDS, TITLES)
                  if r["found_route"] == "escalate"}
    assert escalating <= set(ESCALATION_REASONS)
    reason, message = escalation_message("beyond the data", TITLES)
    assert reason == "beyond the data" and "end in 2025" in message
    reason, message = escalation_message("economy not in the data", TITLES)
    assert reason == "economy not in the data" and "India and Japan" in message
    assert "17 series" in escalation_message("series not in the data", TITLES)[1]


def test_second_test_set_scored_once():
    # The vertical domain expert's 16 questions of 6 November 2026, written after the revised rules
    # and scored once with them, unchanged: the fair score for the second round.
    second = load_passages(QUESTION_FILE.parent / "routing_test_6_november.jsonl")
    assert len(second) == 16
    # Labels confirmed by the vertical domain expert on 6 November 2026 (u-03 and u-13 escalated
    # as beyond the data; u-05 R4+R2; u-10 R6).
    assert count_right(route_bank(second, WORDS, TITLES))["both"] == 6
    records = route_bank_revised(second, WORDS, TITLES)
    assert count_right(records) == {"questions": 16, "class": 6, "route": 7, "both": 6}


LAST_YEARS = load_last_years()


def test_last_years_come_from_the_model():
    # Written by tools/build_last_year.py from nni-model 3124bfa (6 November 2026).
    assert LAST_YEARS[("JPN", "latest")] == 2024
    assert LAST_YEARS[("GBR", "latest")] == 2025
    assert LAST_YEARS[("USA", "archive")] == 2022
    assert LAST_YEARS[("IRL", "archive")] is None


def test_ragged_edge():
    edge = beyond_the_edge("How has Japan grown from 2010 to 2025?", LAST_YEARS)
    assert edge == ("JPN", "latest", 2024)
    assert beyond_the_edge_message(edge) == ("The data here for Japan end in 2024, "
                                             "so later years are not available.")
    assert beyond_the_edge("How has the UK grown from 2010 to 2025?", LAST_YEARS) is None
    edge = beyond_the_edge("How was Ireland's GDP for 2015 revised?", LAST_YEARS)
    assert edge == ("IRL", "archive", None)
    assert beyond_the_edge("What is GDP?", LAST_YEARS) is None


def test_ragged_edge_scores():
    # Third round (6 November 2026): written after both test sets were seen,
    # so both scores are training scores.
    assert count_right(route_bank_ragged(QUESTIONS, WORDS, TITLES, LAST_YEARS))["both"] == 56
    first = route_bank_ragged(load_passages(TEST_FILE), WORDS, TITLES, LAST_YEARS)
    assert count_right(first)["both"] == 26
    second = route_bank_ragged(load_passages(QUESTION_FILE.parent / "routing_test_6_november.jsonl"),
                               WORDS, TITLES, LAST_YEARS)
    assert count_right(second)["both"] == 9


def test_saved_model_replies_on_the_second_set():
    # The horizontal domain expert's laptop run on the 16 questions of 6 November 2026.
    import pytest
    from ragbook.ch12_routing import SECOND_ROUTER_FILE, SECOND_TEST_FILE
    if not SECOND_ROUTER_FILE.exists():
        pytest.skip("no saved replies for the second test set yet")
    from ragbook.ch11_prompts import load_answers
    records = load_answers(SECOND_ROUTER_FILE)
    assert len(records) == 16
    assert all(r["found_class"] != "none" for r in records)
    assert count_right(records) == {"questions": 16, "class": 7, "route": 7, "both": 6}
    # The first-round rules also score 6; combined as in 12.5, still 6.
    second = load_passages(SECOND_TEST_FILE)
    assert count_right(combine(route_bank(second, WORDS, TITLES), records))["both"] == 6


# Fourth round (17 November 2026): economy names from the knowledge graph.
# Written after the Chapter 14 fair questions were seen: training scores.

def test_economies_come_from_the_graph():
    from ragbook.ch12_routing import economies_in, load_economies
    economies = load_economies()
    assert economies["names"]["JPN"] == ["japan", "japanese"]
    assert economies["members"] == {"IRL": "EA21"}
    assert economies_in("Is the USA richer than the euroarea?", economies["names"]) == ["USA", "EA21"]
    assert economies_in("Why is this so, because of prices?", economies["names"]) == []


def test_tell_us_is_not_the_united_states():
    from ragbook.ch12_routing import economies_in, load_economies
    names = load_economies()["names"]
    assert economies_in("Can you tell us what Japan's GDP was in 2020?", names) == ["JPN"]
    assert economies_in("Give us the UK's population in 2019.", names) == ["GBR"]
    assert economies_in("Show US GDP in 2020.", names) == ["USA"]
    assert economies_in("us gdp in 2020", names) == ["USA"]


def test_revision_date_is_not_a_data_year():
    from ragbook.ch12_routing import data_years
    assert data_years("How much was Japanese GDP in 2020 revised by in 2023?") == [2020]
    assert data_years("Japan's growth from 2010 to 2025?") == [2010, 2025]


def test_fourth_round_rules():
    from ragbook.ch12_routing import load_economies, route_question_graph
    economies = load_economies()

    def graph_route(question):
        return route_question_graph(question, WORDS, TITLES, LAST_YEARS, economies)[:2]

    assert graph_route("Is the USA a better economy than China?") == ("AMB", "clarify")
    assert graph_route("How does the UK compare with the 50 states of the USA?") == ("OUT", "escalate")
    assert graph_route("Could the USA and euroarea comparison be affected by unpaid work?") == ("Q2", "R4")
    assert graph_route("What was the largest revision to USA real GDP?") == ("Q4", "R2")
    assert graph_route("How much was Japanese GDP in 2020 revised by in 2023?")[1] != "escalate"
    assert graph_route("Japanese growth from 2010 to 2025?") == ("OUT", "escalate")


def test_fourth_round_scores():
    from ragbook.ch12_routing import load_economies, route_bank_graph
    economies = load_economies()

    def score(questions):
        return count_right(route_bank_graph(questions, WORDS, TITLES, LAST_YEARS, economies))["both"]

    assert score(QUESTIONS) == 56
    first = route_bank_graph(load_passages(TEST_FILE), WORDS, TITLES, LAST_YEARS, economies)
    assert count_right(first)["both"] == 25
    t01 = [r for r in first if r["id"] == "t-01"][0]
    assert (t01["found_route"], t01["route"]) == ("escalate", "R4")   # label kept; see 12.5.7
    assert score(load_passages(QUESTION_FILE.parent / "routing_test_6_november.jsonl")) == 12
    assert score(load_passages(QUESTION_FILE.parent / "ch14_fair_test.jsonl")) == 10


def saved_test_replies():
    import pytest
    if not ROUTER_FILE.exists():
        pytest.skip("no saved router replies yet")
    from ragbook.ch11_prompts import load_answers
    return [r for r in load_answers(ROUTER_FILE) if r["test_set"] == "test"]


def is_correct(record):
    return record["class_right"] and record["route_right"]


def test_the_two_routers_compared():
    # The counts in 12.4.4: too few questions to show that the rules are better.
    from ragbook.ch10_evaluation import sign_test
    model = saved_test_replies()
    rules = {r["id"]: r for r in route_bank(load_passages(TEST_FILE), WORDS, TITLES)}
    only_rules = [r["id"] for r in model if is_correct(rules[r["id"]]) and not is_correct(r)]
    only_model = [r["id"] for r in model if is_correct(r) and not is_correct(rules[r["id"]])]
    both = [r["id"] for r in model if is_correct(r) and is_correct(rules[r["id"]])]
    assert (len(both), len(only_rules), len(only_model)) == (9, 10, 6)
    assert round(sign_test(10, 6), 2) == 0.45
    escalated = [r for r in model if r["found_route"] == "escalate"]
    assert (len(escalated), sum(r["route"] != "escalate" for r in escalated)) == (7, 4)
    assert sum(r["route"] != "escalate" and r["class"] == "Q2" for r in escalated) == 2
    assert sum(r["class"] == "Q2" and r["found_class"] == "Q3" for r in model) == 3
    out = [r for r in model if r["class"] == "OUT"]
    assert (len(out), sum(r["found_route"] == "escalate" for r in out)) == (5, 3)
    assert sum(rules[r["id"]]["found_route"] == "escalate" for r in out) == 1


def test_the_two_methods_on_the_second_set():
    # The counts in 12.4.4, and the example of a side effect in 12.5.4.
    import pytest
    from ragbook.ch12_routing import SECOND_ROUTER_FILE, SECOND_TEST_FILE
    if not SECOND_ROUTER_FILE.exists():
        pytest.skip("no saved replies for the second test set yet")
    from ragbook.ch11_prompts import load_answers
    second = load_passages(SECOND_TEST_FILE)
    assert sum(q["class"] == "Q2" for q in second) == 5
    rules = {r["id"]: is_correct(r) for r in route_bank(second, WORDS, TITLES)}
    model = {r["id"]: is_correct(r) for r in load_answers(SECOND_ROUTER_FILE)}
    assert [i for i in rules if rules[i] and model[i]] == ["u-01", "u-08", "u-11", "u-12"]
    assert [i for i in rules if rules[i] and not model[i]] == ["u-09", "u-15"]
    assert [i for i in rules if model[i] and not rules[i]] == ["u-02", "u-07"]
    assert sum(not rules[i] and not model[i] for i in rules) == 8
    revised = {r["id"]: r for r in route_bank_revised(second, WORDS, TITLES)}
    assert (revised["u-01"]["found_class"], revised["u-01"]["rule"]) == ("Q7", "scenario (if ... had)")


def test_other_counts_for_the_combined_router():
    # The counts in 12.5.3.
    model = saved_test_replies()
    rules = route_bank(load_passages(TEST_FILE), WORDS, TITLES)
    default = [r for r in rules if r["rule"] == "definition (default)"]
    assert (len(default), sum(is_correct(r) for r in default)) == (17, 12)
    combined = combine(rules, model)
    assert sum(is_correct(a) and not is_correct(b) for a, b in zip(rules, combined)) == 7
    assert sum(is_correct(b) and not is_correct(a) for a, b in zip(rules, combined)) == 4
    # The language model's route is used for any question if its reply is OUT: 20 of 32.
    replies = {r["id"]: r for r in model}
    chosen = [replies[r["id"]] if replies[r["id"]]["found_class"] == "OUT" else r for r in rules]
    assert sum(is_correct(r) for r in chosen) == 20


def test_known_faults():
    # Two faults described in 12.5.4 and 12.5.7. If one is corrected, change the text too.
    from ragbook.ch12_routing import load_economies, route_question_graph
    economies = load_economies()

    def graph_route(question):
        return route_question_graph(question, WORDS, TITLES, LAST_YEARS, economies)[:2]

    assert graph_route("What was GDP in Chile in 2020?") == ("Q2", "R4")
    assert graph_route("What was Japan's GNI per head in 2019?") == ("Q1", "R2")
    assert graph_route("What was Japan\u2019s GNI per head in 2019?") == ("Q2", "R4")
