"""
Build file B of the variation test: file 2 of round 2 without the NNI model's results.

Two changes, and nothing else:
1. The section "Model results (NNI model 0.9.0)" is removed.
2. Rule 1 no longer mentions that section.

Usage:
    python data/outcome_test/build_file_b.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE_C = HERE / "round-2" / "file-2-with-definitions-rules-ratings.md"
FILE_B = HERE / "round-3" / "file-b-with-definitions-rules-ratings-no-results.md"

RULE_1 = ("If it is not in the model results below, calculate it from the data "
          "and show the formula.")
RULE_1_WITHOUT_RESULTS = "Calculate it from the data and show the formula."
RESULTS_START = "# Model results (NNI model 0.9.0)\n"
RESULTS_END = "# Data quality ratings\n"


def build():
    text = FILE_C.read_text(encoding="utf-8")
    for part in (RULE_1, RESULTS_START, RESULTS_END):
        assert text.count(part) == 1, part
    start, end = text.index(RESULTS_START), text.index(RESULTS_END)
    return (text[:start] + text[end:]).replace(RULE_1, RULE_1_WITHOUT_RESULTS)


if __name__ == "__main__":
    FILE_B.write_text(build(), encoding="utf-8", newline="\n")
    print(f"Wrote {FILE_B.name}: {len(build()):,} characters")
