"""Build the concept pages' data from the approved records (gate A6p).

Run from the repository folder:
    python tools/build_concept_pages.py
It writes app/data/concept_pages.json from:
    data/concept_page_headings.csv  the section headings (Lavan's wording)
    app/data/limits.json            the operating limits ("What it does not do")
    data/concept_pages.csv          the 21 pages: titles (approved by Lavan,
                                    14 Dec 2026), glossary terms, example
                                    question, FAQ, full-scale rows, book
                                    sections, related pages, "what it does not do"
    data/glossary.csv               the one-line answer and the terms
    app/data/bank_replies.json      the Governed RAG reply to the example
    data/answers/ch11_answers.jsonl the plain RAG reply (Chapter 11), and
    data/answers/a6p_plain_rag.jsonl  for the questions Chapter 11 did not
                                    answer (laptop run, 14 Dec 2026)
    app/data/faq.json, app/data/at_full_scale.json, book/
Decided by Lavan, 14 Dec 2026 (decision log 9n, option (b)): the pages are
generated, so each definition is kept in one place; the only new text is
"What it does not do" (Helix's page type; Lavan, 15 Dec 2026), shown only
once Lavan has approved it. The errors-and-trade-offs text (column errors_and_tradeoffs, Lavan's, 15 Dec)
is material for the use cases, not shown on the concept pages. A plain RAG reply that
stopped at the reply limit is shown as it is, with a note giving the limit
(option (a), 14 Dec 2026). Generated files are never edited by hand.
"""

import csv
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PAGES = REPO / "data" / "concept_pages.csv"
GLOSSARY = REPO / "data" / "glossary.csv"
SUMMARY = REPO / "data" / "full_scale_summary.csv"  # gate V3, Lavan, 20 December 2026
BANK = REPO / "app" / "data" / "bank_replies.json"
CH11 = REPO / "data" / "answers" / "ch11_answers.jsonl"
PLAIN = REPO / "data" / "answers" / "a6p_plain_rag.jsonl"
FAQ = REPO / "app" / "data" / "faq.json"
FULL_SCALE = REPO / "app" / "data" / "at_full_scale.json"
BOOK = REPO / "book"
HEADINGS = REPO / "data" / "concept_page_headings.csv"
LIMITS = REPO / "app" / "data" / "limits.json"   # written by tools/build_limits.py
OUT = REPO / "app" / "data" / "concept_pages.json"
BOOK_URL = "https://github.com/lavanito/python-rag-textbook/blob/main/book/"
REPLY_LIMIT = 400          # Chapter 11's num_predict


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def split(text):
    return [part.strip() for part in text.split(";") if part.strip()]


def first_sentence(text):
    """The definition's first sentence, used as the page's one-line answer.

    Example:
        first_sentence("A rating. It is worked out by code.")
        returns 'A rating.'
    """
    match = re.match(r"(.+?[.!?])(\s|$)", text.strip())
    return match.group(1) if match else text.strip()


def book_headings():
    """Each numbered section of the book, and each heading of the front matter: {key: (file, heading)}."""
    found = {}
    for path in sorted(BOOK.glob("*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r"^#{2,3} (([A-Z]|\d+)\.\d+(\.\d+)?) (.+)$", line)
            if match:
                found.setdefault(match.group(1), (path.name, line.lstrip("# ").strip()))
            elif path.name == "front_matter.md" and line.startswith("## "):
                found["front_matter:" + line[3:].strip()] = (path.name, line[3:].strip())
    return found


def plain_rag_replies():
    """Plain RAG replies by question id: Chapter 11 (analyst, non-commercial), then the A6p run."""
    replies = {}
    for record in read_jsonl(CH11) + (read_jsonl(PLAIN) if PLAIN.exists() else []):
        if record.get("role", "analyst") == "analyst" and record.get("use_mode", "non-commercial") == "non-commercial":
            replies.setdefault(record["id"], record)
    return replies


def build():
    glossary = {row["term"]: row for row in read_csv(GLOSSARY)}
    bank = {reply["id"]: reply for reply in json.loads(BANK.read_text(encoding="utf-8"))["replies"]}
    faq = json.loads(FAQ.read_text(encoding="utf-8"))["questions"]
    full_scale = json.loads(FULL_SCALE.read_text(encoding="utf-8"))["rows"]
    headings = book_headings()
    plain = plain_rag_replies()
    limits = json.loads(LIMITS.read_text(encoding="utf-8"))["limits"]
    by_id = {row["id"]: row for row in limits}
    rows = read_csv(PAGES)
    titles = {row["page"]: row["title"] for row in rows}
    pages = []
    for row in rows:
        terms = split(row["glossary_terms"])
        page = {
            "page": int(row["page"]),
            "title": row["title"],
            "priority": row["priority"] == "yes",
            "answer": (row["opening"] if row["opening_status"] == "approved"
                       else first_sentence(glossary[terms[0]]["definition"])),
            "answer_from": "Lavan" if row["opening_status"] == "approved" else "glossary: " + terms[0],
            "terms": [{"term": t, "definition": glossary[t]["definition"],
                       "in_this_book": glossary[t]["in_this_book"]} for t in terms],
        }
        if row["example_question"]:
            qid = row["example_question"]
            record = plain[qid]
            cut_off = record["done_reason"] == "length"
            page["example"] = {
                "id": qid,
                "question": bank[qid]["question"],
                "governed_rag": bank[qid]["modes"]["non-commercial"]["locked"],
                "plain_rag": record["answer"],
                "plain_rag_passages": record["passage_ids"],
                "plain_rag_note": (f"The reply stopped at the reply limit of {REPLY_LIMIT} tokens (Chapter 11's setting)."
                                   if cut_off else None),
            }
        if row["faq"]:
            page["faq"] = faq[int(row["faq"]) - 1]
        if row["full_scale_rows"] == "all":
            page["full_scale"] = full_scale
            page["summary"] = read_csv(SUMMARY)
        elif row["full_scale_rows"]:
            page["full_scale"] = [full_scale[int(n) - 1] for n in split(row["full_scale_rows"])]
        page["book"] = []
        for key in split(row["book_sections"]):
            file, heading = headings[key]
            page["book"].append({"section": heading, "file": file, "url": BOOK_URL + file})
        page["related"] = [{"page": int(n), "title": titles[n]} for n in split(row["related_pages"])]
        page["limits"] = (limits if row["limits"] == "all"
                          else [by_id[i] for i in split(row["limits"])])
        if row["what_it_does_not_do_status"] == "approved":
            page["what_it_does_not_do"] = row["what_it_does_not_do"]
        pages.append(page)
    headings = {row["id"]: row["heading"] for row in read_csv(HEADINGS)}
    return {"note": "Written by tools/build_concept_pages.py from data/concept_pages.csv; do not edit by hand.",
            "headings": headings, "pages": pages}


def main():
    data = build()
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    shown = sum("what_it_does_not_do" in p for p in data["pages"])
    print(f"Wrote {OUT.relative_to(REPO)}: {len(data['pages'])} pages, {shown} with an approved 'What it does not do'")


if __name__ == "__main__":
    main()
