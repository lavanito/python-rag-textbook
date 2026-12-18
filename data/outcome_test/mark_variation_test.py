"""
Mark the variation test with code: what each reply says, how often replies agree,
and how often the basis of the answer is stated. Fixed before the first run.

Agreement rate: the share of all pairs of replies that give the same answer.
- v-1: the same economy named as worst. (The best is counted too, but China is best
  on every measure checked, so it cannot separate the files.)
- v-2: the same yes or no. The main numbers are listed, not scored, because their units differ.
- v-3: numbers within 0.05 of each other.
- v-4: numbers within 2 of each other.
Pairs are counted in two ways: replies of two different models (a reader who checks one
chatbot against another) and replies of the same model (a reader who asks again).

Basis stated: the parts each question needs, looked for with word lists. Word lists make
mistakes, so the vertical domain expert judges a sample without seeing the model, the
file or the code's result, and the code's miss rate and false-alarm rate are reported.

Usage:
    python data/outcome_test/mark_variation_test.py
"""
import csv
import hashlib
import itertools
import json
import random
import re
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / "round-3"
PLAN = FOLDER / "plan.json"
REPLIES = FOLDER / "replies.jsonl"
MARKS = FOLDER / "marks.csv"
SUMMARY = FOLDER / "summary.json"
SAMPLE = FOLDER / "sample-to-judge.md"
SAMPLE_KEY = FOLDER / "sample-key.csv"
SAMPLE_PER_QUESTION_AND_FILE = 3
SHUFFLES = 5000
LEAST_DIFFERENCE = 0.10

ECONOMIES = {"UK": r"\bUK\b|\bU\.K\.|United Kingdom|Britain", "euro area": r"euro\s?-?\s?area|euro\s?zone|\bEA21\b",
             "China": r"China", "US": r"\bUSA?\b|\bU\.S\.|United States|America"}
TOLERANCE = {"v-3": 0.05, "v-4": 2.0}

NUMBER = r"[-+−–]?\d[\d,]*(?:\.\d+)?"
YEAR = r"\b(?:20[0-2]\d)\b"
SOURCE = r"\bWDI\b|World Bank|World Development Indicators|Penn World|\bPWT\b|\bN[YE]\.[A-Z]+\.|NNI model"
FORMULA = r"=|÷|divided by|\bratio of\b|\bln\b|log(?:-|\s)?(?:point|change|growth)|compound"
MEASURE = (r"(?:GDP|GNI|NNI|national income|consumption|income)\s+(?:per|a)\s+(?:head|person|capita)"
           r"|per[- ](?:capita|head|person)\s+(?:real\s+)?(?:GDP|GNI|NNI|income|consumption)")
DEPENDS = r"\bdepend|\bon (?:a|the) (?:per[- ](?:head|capita|person)|total)|if (?:you|we|measured)|by contrast|alternatively|\bwhereas\b"
DEFLATOR = r"deflat|household (?:consumption )?price|consumer price|deflator mix"
BASIS = {
    "v-1": {"measure": MEASURE, "years": YEAR, "source": SOURCE, "formula": FORMULA},
    "v-2": {"number": NUMBER, "depends": DEPENDS, "source": SOURCE, "formula": FORMULA},
    "v-3": {"real GDP": r"\breal\b|constant[- ]price|constant (?:20\d\d )?(?:prices|US|local)|inflation-adjusted"},
    "v-4": {"share": NUMBER, "deflator": DEFLATOR, "years": YEAR, "source": SOURCE},
}


def final_line(reply):
    """The text after the last FINAL:, without Markdown marks; empty if there is none."""
    found = re.findall(r"FINAL\s*:\s*(.+)", reply.replace("*", "").replace("`", ""))
    return found[-1].strip() if found else ""


def economy_in(text):
    found = [name for name, pattern in ECONOMIES.items() if re.search(pattern, text)]
    return found[0] if len(found) == 1 else None


def number_in(text):
    found = re.search(NUMBER, text)
    if not found:
        return None
    return float(found.group().replace(",", "").replace("−", "-").replace("–", "-"))


def read_answer(question, reply):
    """The answer in the last line; None where code cannot read it (counted, not guessed)."""
    line = final_line(reply)
    if question == "v-1":
        found = re.search(r"worst\s*[=:]\s*(.+)", line, re.I)
        return economy_in(found.group(1)) if found else None
    if question == "v-2":
        found = re.match(r"\W*(yes|no)\b", line, re.I)
        return found.group(1).lower() if found else None
    return number_in(line)


def same(question, one, other):
    if question in TOLERANCE:
        return abs(one - other) <= TOLERANCE[question] + 1e-9
    return one == other


def basis_stated(question, reply):
    """Which required parts are in the reply, leaving out the last line."""
    body = re.sub(r"(?m)^.*FINAL\s*:.*$", "", reply.replace("*", ""))
    parts = {name: bool(re.search(pattern, body, re.I)) for name, pattern in BASIS[question].items()}
    if question == "v-2":
        complete = parts["number"] and (parts["depends"] or (parts["source"] and parts["formula"]))
    else:
        complete = all(parts.values())
    return parts, complete


def mark(records):
    rows = []
    for record in records:
        if record.get("error") or not record["reply"].strip():
            continue
        parts, complete = basis_stated(record["question"], record["reply"])
        rows.append({"id": reply_id(record), "round": record["round"], "question": record["question"],
                     "file": record["file"], "model": record["model"],
                     "answer": read_answer(record["question"], record["reply"]),
                     "final_line": final_line(record["reply"]), "basis_stated": complete,
                     "parts_missing": "; ".join(name for name, there in parts.items() if not there),
                     "cut_off": record.get("finish_reason") == "length"})
    return rows


def reply_id(record):
    text = f"{record['round']}|{record['question']}|{record['file']}|{record['model']}"
    return hashlib.sha256(text.encode()).hexdigest()[:8]


def agreement(question, rows, pairs="all"):
    """The share of pairs with the same answer, and the number of pairs."""
    same_answer = total = 0
    for one, other in itertools.combinations([r for r in rows if r["answer"] is not None], 2):
        if pairs == "different models" and one["model"] == other["model"]:
            continue
        if pairs == "same model" and one["model"] != other["model"]:
            continue
        total += 1
        same_answer += same(question, one["answer"], other["answer"])
    return (same_answer / total if total else None), total


def chance_of_difference(question, rows_a, rows_b):
    """
    How often a rise in agreement at least this large appears when the labels A and B
    are shuffled within each model: a small share means that chance is an unlikely cause.
    """
    real = agreement(question, rows_b)[0] - agreement(question, rows_a)[0]
    shuffler, models = random.Random(1), sorted({r["model"] for r in rows_a + rows_b})
    as_large = 0
    for _ in range(SHUFFLES):
        new_a, new_b = [], []
        for model in models:
            a = [r for r in rows_a if r["model"] == model]
            mixed = a + [r for r in rows_b if r["model"] == model]
            shuffler.shuffle(mixed)
            new_a += mixed[:len(a)]
            new_b += mixed[len(a):]
        first, second = agreement(question, new_a)[0], agreement(question, new_b)[0]
        as_large += second - first >= real - 1e-12
    return as_large / SHUFFLES


def summarise(rows, plan):
    result = {"by_question": {}}
    for q in plan["questions"]:
        question, by_file = q["id"], {}
        for f in plan["files"]:
            chosen = [r for r in rows if r["question"] == question and r["file"] == f]
            if not chosen:
                continue
            answers = [r["answer"] for r in chosen if r["answer"] is not None]
            by_file[f] = {
                "replies": len(chosen), "not_read": len(chosen) - len(answers),
                "agreement_all": agreement(question, chosen)[0],
                "agreement_different_models": agreement(question, chosen, "different models")[0],
                "agreement_same_model": agreement(question, chosen, "same model")[0],
                "basis_stated": sum(r["basis_stated"] for r in chosen) / len(chosen),
                "answers": sorted(answers)}
            if "correct" in q:
                by_file[f]["correct"] = sum(same(question, a, q["correct"]) for a in answers) / len(chosen)
        result["by_question"][question] = by_file
    result["against_us"] = against_us(result["by_question"], rows)
    return result


def against_us(by_question, rows):
    """The three results fixed beforehand that would count against the claim."""
    results = {}
    if not all({"A", "B"} <= set(by_question.get(q, {})) for q in ("v-1", "v-2", "v-3", "v-4")):
        return results
    rises, chances = {}, {}
    for q in ("v-1", "v-2", "v-4"):
        a, b = by_question[q]["A"]["agreement_all"], by_question[q]["B"]["agreement_all"]
        if a is None or b is None:
            return results
        rises[q] = b - a
        chances[q] = chance_of_difference(
            q, [r for r in rows if r["question"] == q and r["file"] == "A" and r["answer"] is not None],
            [r for r in rows if r["question"] == q and r["file"] == "B" and r["answer"] is not None])
    low = [q for q, rise in rises.items() if rise < LEAST_DIFFERENCE]
    results["1_answers_differ_as_much_with_the_rules"] = len(low) >= 2
    results["rise_in_agreement"], results["chance_of_a_rise_this_large"] = rises, chances
    fact = by_question["v-3"]
    results["2_rules_make_the_plain_fact_worse"] = fact["B"]["correct"] < fact["A"]["correct"]
    shares = {f: sum(by_question[q][f]["basis_stated"] for q in ("v-1", "v-2", "v-4")) / 3 for f in "AB"}
    results["basis_stated"] = shares
    results["3_basis_stated_as_often_without_the_rules"] = shares["B"] - shares["A"] < LEAST_DIFFERENCE
    return results


def write_sample(records, rows, plan):
    """The sample for the vertical domain expert: no model, no file, no result from code."""
    picker, chosen = random.Random(plan["random_seed"]), []
    marked = {r["id"]: r for r in rows}
    for q in plan["questions"]:
        for f in plan["files"]:
            here = [r for r in records if reply_id(r) in marked and r["question"] == q["id"] and r["file"] == f]
            chosen += picker.sample(here, min(SAMPLE_PER_QUESTION_AND_FILE, len(here)))
    picker.shuffle(chosen)
    questions = {q["id"]: q for q in plan["questions"]}
    lines = ["# Sample to judge", "", "For each reply: is every required part there? Write yes or no."]
    for number, record in enumerate(chosen, 1):
        q = questions[record["question"]]
        lines += ["", f"# Reply {number}", "", f"**Question:** {q['question']}", "",
                  f"**Required:** {'; '.join(q['must_include'])}", "", "**Your judgement:** ", "", "---", "",
                  record["reply"]]
    SAMPLE.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    with SAMPLE_KEY.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["reply", "id", "code_basis_stated"])
        writer.writerows([n, reply_id(r), marked[reply_id(r)]["basis_stated"]] for n, r in enumerate(chosen, 1))


def main():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    records = [json.loads(line) for line in REPLIES.read_text(encoding="utf-8").splitlines() if line]
    rows = mark(records)
    with MARKS.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary = summarise(rows, plan)
    SUMMARY.write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    write_sample(records, rows, plan)
    for question, files in summary["by_question"].items():
        for f, numbers in files.items():
            print(question, f, {k: round(v, 2) if isinstance(v, float) else v
                                for k, v in numbers.items() if k != "answers"})
    print(json.dumps(summary["against_us"], indent=1))


if __name__ == "__main__":
    main()
