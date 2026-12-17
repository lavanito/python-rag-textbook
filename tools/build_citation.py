"""Build the two citation files from one record (gate A7).

Run from the repository folder, after tools/build_limits.py and tools/build_traces.py:
    python tools/build_citation.py
It writes, from data/release.json:
    CITATION.cff   read by GitHub ("Cite this repository")
    .zenodo.json   read by Zenodo when a release is archived; Zenodo does not
                   read CITATION.cff where both files are present
As on the page, a number about the demonstration version is never typed: each
{id} or {id.n} is read from app/data/limits.json, and the results from the
scores in app/data/traces.json. Neither file is edited by hand.
"""

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))

from build_pilot_checklist import fill                               # noqa: E402

RELEASE = REPO / "data" / "release.json"
CFF = REPO / "CITATION.cff"
ZENODO = REPO / ".zenodo.json"
APP = REPO / "app" / "data"


def results():
    """The two results in the abstract, read from the scores shown on the page."""
    scores = json.loads((APP / "traces.json").read_text(encoding="utf-8"))["scores"]

    def count(start):
        found = [s["result"] for s in scores if s["score"].startswith(start)]
        assert len(found) == 1, start
        return re.findall(r"\d+", found[0])
    typed, new = count("Typed questions with every part read right"), count("Explanations shown with their content, first run")
    return {"typed_right": typed[0], "typed_all": typed[1], "new_shown": new[0], "new_all": new[1]}


def abstract(release):
    limits = {x["id"]: x for x in json.loads((APP / "limits.json").read_text(encoding="utf-8"))["limits"]}
    return [fill(p, limits, results()) for p in release["abstract"]]


def build():
    """The text of CITATION.cff and of .zenodo.json."""
    r = json.loads(RELEASE.read_text(encoding="utf-8"))
    title, paragraphs, author = f"{r['title']}: {r['subtitle']}", abstract(r), r["author"]
    quoted = lambda text: json.dumps(text, ensure_ascii=False)       # a JSON string is also a YAML string
    cff = ["# Written by tools/build_citation.py from data/release.json; do not edit by hand.", "cff-version: 1.2.0",
           "message: If you use this work, please cite it as below.", "type: software", f"title: {quoted(title)}",
           f"version: {r['version']}", f"doi: {r['doi']}", "authors:", f"  - family-names: {author['family']}",
           f"    given-names: {author['given']}", f"    affiliation: {author['affiliation']}"]
    cff += [f"    orcid: https://orcid.org/{author['orcid']}"] if author["orcid"] else []
    cff += [f"repository-code: {r['repository']}", "license:", "  - MIT", "  - CC-BY-4.0",
            f"abstract: {quoted(chr(10).join(paragraphs))}", "keywords:"] + [f"  - {k}" for k in r["keywords"]]
    creator = {"name": f"{author['family']}, {author['given']}", "affiliation": author["affiliation"]}
    if author["orcid"]:
        creator["orcid"] = author["orcid"]
    zenodo = {"title": title, "version": r["version"], "upload_type": "software", "access_right": "open", "license": "mit",
              "creators": [creator], "description": "".join(f"<p>{p}</p>" for p in paragraphs), "keywords": r["keywords"],
              "related_identifiers": [{"identifier": r["requires"], "relation": "requires", "resource_type": "software"}]}
    return "\n".join(cff) + "\n", json.dumps(zenodo, ensure_ascii=False, indent=2) + "\n"


def main():
    cff, zenodo = build()
    CFF.write_text(cff, encoding="utf-8")
    ZENODO.write_text(zenodo, encoding="utf-8")
    print("wrote CITATION.cff and .zenodo.json")


if __name__ == "__main__":
    main()
