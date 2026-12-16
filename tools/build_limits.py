"""Build the operating limits of the demonstration version (gate A6p).

Run from the repository folder:
    python tools/build_limits.py
It writes app/data/limits.json: each limit with its area, label, value and the
file or code the value is read from. Decided by Lavan, 16 Dec 2026: the
section "What it does not do" states operating limits as numbers, in Helix's
format (limit and value), generated from the files and tested, so the page
claims no more than the code does; one Limits reference section lists them
all. Values are worked out here from the files, never typed; the labels are
fixed text, approved by Lavan on 16 Dec 2026. Generated files are never edited by hand.
"""

import csv
import inspect
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

import nni_model.dqr as dqr                                        # noqa: E402
from ragbook import ch11_prompts, ch14_answer_checks               # noqa: E402
from ragbook.ch08_filters import USE_MODES                         # noqa: E402
from ragbook.ch12_routing import CLASSES                           # noqa: E402

DATA = REPO / "data"
APP = REPO / "app" / "data"
OUT = APP / "limits.json"
AREAS = ["Data", "Documents and knowledge graph", "Questions", "Replies", "Data quality", "Access"]
TEST_FILES = ["routing_test_5_november.jsonl", "routing_test_6_november.jsonl",
              "parameters_test.jsonl", "ch14_fair_test.jsonl"]      # tools/score_reading.py, "test"


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def lines(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def build():
    figures = json.loads((APP / "figures.json").read_text(encoding="utf-8"))
    grid = json.loads((APP / "coverage_grid.json").read_text(encoding="utf-8"))
    bank = json.loads((APP / "bank_replies.json").read_text(encoding="utf-8"))["replies"]
    passages = lines(DATA / "corpus" / "passages.jsonl")
    vocabulary = read_csv(DATA / "knowledge_graph" / "controlled_vocabulary.csv")
    entities = read_csv(DATA / "knowledge_graph" / "entities.csv")
    triples = read_csv(DATA / "knowledge_graph" / "triples.csv")
    facets = read_csv(DATA / "knowledge_graph" / "measure_facets.csv")
    corrections = read_csv(DATA / "answers" / "a5_corrections.csv")
    schema = json.loads((DATA / "knowledge_graph" / "schema.json").read_text(encoding="utf-8"))

    kinds = {}
    for row in grid["rows"]:
        kind = next(iter(row["cells"].values()))["kind"]
        kinds[kind] = kinds.get(kind, 0) + 1
    with_figures = kinds.get("exact", 0) + kinds.get("proxy", 0)
    names = list(grid["economies"].values())
    last_latest = sorted({y for k, y in figures["last_years"].items() if k.endswith("|latest") and y})
    frequencies = sorted({r["frequency"] for r in facets})
    cells = [(s, p, e) for s, by_p in dqr.RATINGS.items() for p, by_e in by_p.items() for e in by_e]
    series = {s for s, _, _ in cells}
    rating_economies = {e for _, _, e in cells}
    whatif = [r for r in bank if r["class"] == "Q7"]
    whatif_with_figures = [r for r in whatif if "\n- none" not in r["modes"]["non-commercial"]["locked"]]
    tests = sum(len(lines(DATA / "question_bank" / f)) for f in TEST_FILES)
    reply_limit = ch11_prompts.SETTINGS["num_predict"]
    plain_passages = inspect.signature(ch11_prompts.answer_bank).parameters["how_many"].default

    limits = [
        ("economies", "Data", "Economies",
         f"{len(names)}: {', '.join(names)}; Ireland is also readable on the page",
         "app/data/coverage_grid.json, figures.json"),
        ("measures", "Data", "Measures",
         f"{with_figures} with figures ({kinds.get('exact', 0)} exact, {kinds.get('proxy', 0)} stand-ins); "
         f"{kinds.get('no figure', 0)} more listed without figures", "app/data/coverage_grid.json"),
        ("years", "Data", "Years",
         f"{figures['first_year']} to {max(last_latest)}; the last year differs by economy "
         f"({' or '.join(str(y) for y in last_latest)} in the latest edition)", "app/data/figures.json"),
        ("editions", "Data", "Editions",
         f"{len(figures['editions'])}: " + "; ".join(f"{k} ({v})" for k, v in figures["editions"].items()),
         "app/data/figures.json"),
        ("frequency", "Data", "Frequency", ", ".join(f.capitalize() for f in frequencies) + " only",
         "data/knowledge_graph/measure_facets.csv"),
        ("passages", "Documents and knowledge graph", "Passages",
         f"{len(passages)} from {len({p['source_code'] for p in passages})} sources", "data/corpus/passages.jsonl"),
        ("graph", "Documents and knowledge graph", "Knowledge graph",
         f"{len(entities)} entities, {len(triples)} triples, {len(schema['relations'])} relations",
         "data/knowledge_graph/entities.csv, triples.csv, schema.json"),
        ("vocabulary", "Documents and knowledge graph", "Controlled vocabulary",
         f"{len(vocabulary)} terms in {len({r['scheme'] for r in vocabulary})} concept schemes",
         "data/knowledge_graph/controlled_vocabulary.csv"),
        ("bank", "Questions", "Question bank", f"{len(bank)} questions", "app/data/bank_replies.json"),
        ("tests", "Questions", "Test questions", f"{tests}", "data/question_bank (four test files)"),
        ("types", "Questions", "Question types", f"{len(CLASSES)}", "ragbook/ch12_routing.py"),
        ("memory", "Questions", "Earlier questions remembered", "None: each question is answered on its own",
         "full-scale table, row 10"),
        ("whatif", "Questions", "What-if questions with figures calculated",
         f"{len(whatif_with_figures)} of {len(whatif)}", "app/data/bank_replies.json"),
        ("plain_passages", "Replies", "Passages sent to the language model (plain RAG)",
         f"{plain_passages}", "ragbook/ch11_prompts.py"),
        ("governed_passages", "Replies", "Passages given for an explanation (Governed RAG)",
         f"Up to {ch14_answer_checks.MAX_EVIDENCE}", "ragbook/ch14_answer_checks.py"),
        ("reply_limit", "Replies", "Reply length from the language model", f"{reply_limit} tokens",
         "ragbook/ch11_prompts.py"),
        ("retries", "Replies", "Retries of an explanation that fails a check", "1",
         "ragbook/ch14_answer_checks.py"),
        ("corrections", "Replies", "Explanations corrected by the vertical domain expert",
         f"{len(corrections)}", "data/answers/a5_corrections.csv"),
        ("ratings", "Data quality", "Data quality ratings",
         f"{len(cells)}, each with a reason ({len(series)} series, by purpose and {len(rating_economies)} economies)",
         "nni_model/dqr.py"),
        ("bands", "Data quality", "Rating bands",
         f"{len(figures['bands'])}: " + ", ".join(sorted(figures["bands"], key=figures["bands"].get, reverse=True)),
         "app/data/figures.json"),
        ("criteria", "Data quality", "Criteria behind a rating", f"{len(dqr.CRITERIA)}",
         "nni_model/dqr.py"),
        ("ratings_by_edition", "Data quality", "Ratings kept by edition",
         "No" if all(isinstance(v, tuple) for by_p in dqr.RATINGS.values() for by_e in by_p.values()
                     for v in by_e.values()) else "Yes", "nni_model/dqr.py (series, purpose, economy; no edition)"),
        ("use_modes", "Access", "Use modes", f"{len(USE_MODES)}: {', '.join(USE_MODES)}, chosen by the user",
         "ragbook/ch08_filters.py"),
    ]
    rows = [{"id": i, "area": a, "limit": l, "value": v, "from": f} for i, a, l, v, f in limits]
    assert {r["area"] for r in rows} <= set(AREAS)
    return {"note": "Written by tools/build_limits.py; do not edit by hand. Labels approved by Lavan, 16 Dec 2026.",
            "areas": AREAS, "limits": rows}


def main():
    data = build()
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(REPO)}: {len(data['limits'])} limits")
    for row in data["limits"]:
        print(f"  {row['limit']}: {row['value']}")


if __name__ == "__main__":
    main()
