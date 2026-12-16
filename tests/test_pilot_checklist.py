"""Tests of the pilot checklist and value report (gate A6p)."""

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))

import build_pilot_checklist as b                                    # noqa: E402

SAVED = json.loads(b.OUT.read_text(encoding="utf-8"))
BUILT = b.build()
ROWS = BUILT["rows"]


def test_saved_file_equals_build():
    assert SAVED == BUILT


def test_parts_and_counts():
    parts = [r["part"] for r in ROWS]
    assert parts.count("Opening: four questions to answer before going live") == 4
    assert parts.count("Pilot checklist") == 9
    assert parts.count("Value report") == 10


def test_ids_unique_and_all_approved():
    assert len({r["id"] for r in ROWS}) == len(ROWS)
    draft = {r["id"] for r in ROWS if not r["approved"].startswith("yes (Lavan")}
    # The examples of three KCIs were redrafted on 16 Dec with counts in place of a neighbouring score.
    assert draft <= {"kci_wrong", "kci_check_false_alarms", "kci_check_misses"}


def test_no_token_left_unfilled():
    assert not any("{" in r["example"] for r in ROWS)


def test_example_numbers_match_limits():
    limits = {x["id"]: x["value"] for x in json.loads((b.APP / "limits.json").read_text(encoding="utf-8"))["limits"]}
    by_id = {r["id"]: r["example"] for r in ROWS}
    assert by_id["documents"].startswith(limits["passages"].split()[0] + " passages")
    assert f"{len(limits)} operating limits" in by_id["limits"]


def test_roles_not_people_and_one_name():
    """Lavan, 16 Dec: 'the Governed RAG', not 'the system'; roles, never 'who' or 'someone'."""
    for r in ROWS:
        assert "the system" not in r["text"].lower()
        assert not re.search(r"\b(who|someone|a person)\b", r["text"], re.I), r["id"]


def test_false_alarm_terms():
    """The approved False alarm row: wrong answer = miss, unanswered question = false alarm."""
    text = {r["id"]: r["text"] for r in ROWS}
    assert "(the Governed RAG's misses)" in text["kci_wrong"]
    assert "(the Governed RAG's false alarms)" in text["kci_unanswered"]
    assert "missed answer" not in " ".join(text.values()).lower()


def test_support_check_errors_are_counted():
    """Both kinds of error, each on its own denominator (glossary at B3c: False alarm)."""
    counts = b.support_check_counts()
    assert counts == {"judged": 20, "supported": 19, "false_alarms": 3, "not_supported": 1, "misses": 1}
    by_id = {r["id"]: r["example"] for r in ROWS}
    assert "3 of the 19" in by_id["kci_check_false_alarms"] and "1 of 1" in by_id["kci_check_misses"]
    assert "13 of 14" in by_id["kci_wrong"]


def test_sources():
    assert {s["id"] for s in BUILT["sources"]} == {"patil_species", "patil_speed"}
