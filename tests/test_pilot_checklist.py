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
    assert all(r["approved"].startswith("yes (Lavan") for r in ROWS)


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


def test_scores_read_from_book():
    by_id = {r["id"]: r for r in ROWS}
    assert by_id["kci_check_misses"]["scores"] == ["19 of 20"]
    assert by_id["kci_wrong"]["scores"] == ["13 of 14"]


def test_sources():
    assert {s["id"] for s in BUILT["sources"]} == {"patil_species", "patil_speed"}
