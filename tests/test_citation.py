"""
Test: the citation files (gate A7).

What this checks
    - CITATION.cff and .zenodo.json are what tools/build_citation.py writes.
    - CITATION.cff is valid YAML with the fields the format requires, and has
      the same title, version and abstract as .zenodo.json.
    - The weak results and the terms of the quoted passages are in the abstract.
"""

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_citation as b                                           # noqa: E402


def test_saved_files_equal_build():
    assert (b.CFF.read_text(encoding="utf-8"), b.ZENODO.read_text(encoding="utf-8")) == b.build()


def test_both_files_agree():
    yaml = pytest.importorskip("yaml")
    cff, zenodo = yaml.safe_load(b.CFF.read_text(encoding="utf-8")), json.loads(b.ZENODO.read_text(encoding="utf-8"))
    assert {"cff-version", "message", "title", "authors"} <= set(cff)
    assert cff["title"] == zenodo["title"] and str(cff["version"]) == zenodo["version"]
    assert cff["doi"] == json.loads(b.RELEASE.read_text(encoding="utf-8"))["doi"] and cff["doi"] in (ROOT / "README.md").read_text(encoding="utf-8")
    assert "".join(f"<p>{p}</p>" for p in cff["abstract"].split("\n")) == zenodo["description"]
    assert "orcid" not in zenodo["creators"][0] or re.fullmatch(r"(\d{4}-){3}\d{3}[\dX]", zenodo["creators"][0]["orcid"])


def test_abstract_states_the_weak_results_and_the_terms():
    text = json.loads(b.ZENODO.read_text(encoding="utf-8"))["description"]
    assert "read correctly for 32" in text and "was shown for 0" in text
    assert "not production software" in text and "AI coding assistant" in text and "non-commercial" in text
    assert "{" not in text


def test_title_is_the_books():
    release = json.loads(b.RELEASE.read_text(encoding="utf-8"))
    book = (ROOT / "book" / "front_matter.md").read_text(encoding="utf-8")
    assert book.startswith(f"# {release['title']}\n\n*{release['subtitle']}*\n")
