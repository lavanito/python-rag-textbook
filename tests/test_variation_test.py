"""The variation test: the frozen files, the run program and the marking code."""
import importlib.util
import io
import json
import urllib.error
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent.parent / "data" / "outcome_test"


def load(name):
    spec = importlib.util.spec_from_file_location(name, FOLDER / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


build, run, marks = load("build_file_b"), load("run_variation_test"), load("mark_variation_test")
PLAN = run.load_plan()


def answer(text="FINAL: 2.9 per cent", cost=0.1):
    return {"choices": [{"message": {"content": text}, "finish_reason": "stop"}], "usage": {"cost": cost}}


def test_file_b_is_file_c_without_the_results():
    assert build.FILE_B.read_text(encoding="utf-8") == build.build()
    assert "real_nni_per_head_ppp|latest" not in build.build()
    assert "nni_growth|latest" not in build.build()
    assert "deflator mix|latest" not in build.build()


def test_frozen_files_are_unchanged():
    run.check_frozen()


def test_data_are_the_same_in_the_three_files():
    data = [(run.FOLDER / name).resolve().read_text(encoding="utf-8").split("\n# Data\n")[1]
            for name in PLAN["files"].values()]
    assert data[0] == data[1] == data[2]


def test_each_round_has_every_request_once():
    order = run.requests_in_order(PLAN)
    assert len(order) == 360 and len({run.key_of(r) for r in order}) == 360
    assert all(r["round"] == 1 for r in order[:72])
    assert order == run.requests_in_order(PLAN)


def test_the_wording_differs_only_in_the_file():
    one, other = run.prompt_for(PLAN, "v-1", "X"), run.prompt_for(PLAN, "v-1", "Y")
    assert one[1] == other[1] and "FINAL: best =" in one[1]


def small_plan(**changes):
    return {**PLAN, "rounds": 1, "questions": PLAN["questions"][2:3], "models": ["m/one", "m/two"], **changes}


def test_finished_requests_are_not_repeated(tmp_path):
    path, calls = tmp_path / "r.jsonl", []
    caller = lambda *parts: calls.append(1) or answer()
    run.run(small_plan(), "key", path, caller)
    run.run(small_plan(), "key", path, caller)
    assert len(calls) == 6 and "key" not in path.read_text()


def test_no_request_after_the_spending_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "REQUESTS_AT_ONCE", 1)
    calls = []
    run.run(small_plan(spending_limit_dollars=0.25), "key", tmp_path / "r.jsonl",
            lambda *parts: calls.append(1) or answer())
    assert len(calls) == 3


def test_a_technical_failure_is_tried_again_and_a_refused_key_is_not():
    calls = []

    def failing(*parts):
        calls.append(1)
        if len(calls) < 3:
            raise TimeoutError("slow")
        return answer()
    assert run.ask("k", "m", ["q"], 10, failing, lambda s: None)["attempts"] == 3

    def refused(*parts):
        raise urllib.error.HTTPError("u", 401, "no", {}, io.BytesIO(b"bad key"))
    assert run.ask("k", "m", ["q"], 10, refused, lambda s: None)["attempts"] == 1


@pytest.mark.parametrize("question,reply,expected", [
    ("v-1", "x\n**FINAL: best = China; worst = the euro area**", "euro area"),
    ("v-1", "FINAL: best = China; worst = United Kingdom (UK)", "UK"),
    ("v-1", "FINAL: best = China; worst = UK or euro area", None),
    ("v-2", "FINAL: Yes; main number = 8 percentage points", "yes"),
    ("v-3", "FINAL: 2.9 per cent", 2.9),
    ("v-4", "FINAL: ~223%", 223.0),
    ("v-4", "FINAL: −12.5 per cent", -12.5),
    ("v-4", "about 223 per cent", None)])
def test_answers_are_read_from_the_last_line(question, reply, expected):
    assert marks.read_answer(question, reply) == expected


def rows(question, file, answers):
    return [{"id": f"{file}{i}", "question": question, "file": file, "model": f"m{i % 2}", "answer": a,
             "basis_stated": file == "B"} for i, a in enumerate(answers)]


def test_agreement_is_the_share_of_pairs():
    assert marks.agreement("v-4", rows("v-4", "A", [223, 224, 151, None])) == (1 / 3, 3)
    assert marks.agreement("v-1", rows("v-1", "A", ["UK", "UK", "US", "US"]), "same model") == (0, 2)


def test_the_three_results_against_us(monkeypatch):
    monkeypatch.setattr(marks, "SHUFFLES", 200)
    spread, close = [1, 50, 100, 150, 200, 250], [223] * 6
    def result(a, b, fact_a, fact_b):
        data = (rows("v-1", "A", ["UK", "US"] * 3) + rows("v-1", "B", ["UK"] * 6)
                + rows("v-2", "A", ["yes", "no"] * 3) + rows("v-2", "B", ["yes"] * 6)
                + rows("v-4", "A", a) + rows("v-4", "B", b)
                + rows("v-3", "A", fact_a) + rows("v-3", "B", fact_b))
        return marks.summarise(data, PLAN)["against_us"]
    good = result(spread, close, [2.9] * 6, [2.9] * 6)
    assert not any(value for name, value in good.items() if name[0].isdigit())
    assert good["chance_of_a_rise_this_large"]["v-4"] < 0.2
    assert result(spread, close, [2.9] * 6, [2.9] * 5 + [6.7])["2_rules_make_the_plain_fact_worse"]


def test_basis_stated():
    full = ("Real NNI per head, deflated by the household consumption deflator, 2000 to 2023 (WDI): 223 per cent.")
    assert marks.basis_stated("v-4", full)[1]
    assert not marks.basis_stated("v-4", "Real GDP growth was 223 per cent of it.\nFINAL: 2000")[1]
    assert marks.basis_stated("v-3", "Real GDP grew 2.9 per cent.")[1]


def test_the_sample_hides_the_model_and_the_file(tmp_path, monkeypatch):
    monkeypatch.setattr(marks, "SAMPLE", tmp_path / "s.md")
    monkeypatch.setattr(marks, "SAMPLE_KEY", tmp_path / "k.csv")
    records = [{**r, "reply": "Real GDP. FINAL: 2.9 per cent"} for r in run.requests_in_order(PLAN)]
    marks.write_sample(records, marks.mark(records), PLAN)
    text = (tmp_path / "s.md").read_text()
    assert text.count("# Reply ") == 36
    assert not any(model in text for model in PLAN["models"])


repeat = load("repeat_cut_off_replies")


def test_only_cut_off_replies_are_repeated(tmp_path):
    records = run.load_replies(repeat.FIRST_RUN)
    assert len(records) == 360 and len({run.key_of(r) for r in records}) == 360
    cut = repeat.to_repeat(records)
    assert len(cut) == 43 and [r["round"] for r in cut] == sorted(r["round"] for r in cut)
    path, limits = tmp_path / "r.jsonl", []
    caller = lambda key, model, parts, longest: limits.append(longest) or answer("FINAL: 1 per cent")
    repeat.run(PLAN, "key", records, path, caller)
    repeat.run(PLAN, "key", records, path, caller)
    assert limits == [80000] * 43
    result = repeat.combined(records, run.load_replies(path))
    assert len(result) == 360 and not any(repeat.cut_off(r) for r in result)
    assert sum(r.get("repeated", False) for r in result) == 43


def test_the_free_check(tmp_path, capsys):
    records, path = run.load_replies(repeat.FIRST_RUN), tmp_path / "replies-repeated.jsonl"
    path.write_text(json.dumps({**repeat.to_repeat(records)[0], "reply": "x"}) + "\n", encoding="utf-8")
    repeat.check("key", records, path, lambda key: {"limit_remaining": 20})
    shown = capsys.readouterr().out
    assert "1 of 43" in shown and "\nREADY" in shown
    assert (tmp_path / "replies-repeated-copy.jsonl").read_bytes() == path.read_bytes()
    with pytest.raises(SystemExit, match="limit is too low"):
        repeat.check("key", records, path, lambda key: {"limit_remaining": 5})

    def refused(key):
        raise urllib.error.HTTPError("u", 401, "no", {}, io.BytesIO(b""))
    with pytest.raises(SystemExit, match="refused the key"):
        repeat.check("key", records, path, refused)


def test_one_request_at_a_time_and_failures_are_sent_again(tmp_path):
    assert repeat.REQUESTS_AT_ONCE == 1
    records, path, calls = run.load_replies(repeat.FIRST_RUN), tmp_path / "r.jsonl", []

    def caller(*parts):
        calls.append(1)
        reply = answer("FINAL: 1 per cent")
        if len(calls) == 1:
            reply["choices"][0]["finish_reason"] = "error"
        if len(calls) == 2:
            reply["choices"][0]["finish_reason"] = "length"
        return reply
    repeat.run(PLAN, "key", records, path, caller)
    assert len(calls) == 43
    repeat.run(PLAN, "key", records, path, caller)
    assert len(calls) == 44
