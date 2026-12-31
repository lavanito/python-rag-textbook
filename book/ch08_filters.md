# Chapter 8 — Filters: which passages may be used

## 8.1 The purpose of this chapter

The purpose of this chapter is to show how to choose which passages may be used to answer a question. The choice is made before the search, with **filters**: rules by which some passages are kept and the others are withheld. A withheld passage is not searched, so it does not reach the language model. There are two filters: one for the licence of each passage, and one for the edition of the *System of National Accounts* (SNA).

It is not enough to know where a passage comes from. It must also be from the correct edition, and its licence must allow it to be used.

The main sections of this chapter are:

1. **The licence filter** (8.2): each passage may be used only in the ways that its licence allows. The user states how the answers will be used (the **use mode**), and only the passages with a suitable licence are kept. For commercial use, 41 of the 57 passages are kept.
2. **The edition filter** (8.3): the corpus has passages from two editions of the SNA, 2008 and 2025. If an edition is mentioned in the question, it is used. If not, the latest edition with a passage on the topic is used.
3. **Both filters, and a log** (8.4): the two filters are used one after the other. Each withheld passage can be recorded in a log, a file with one line per passage, so that a reader can check what was left out and why.
4. **Searching only the passages that are kept** (8.5): the search of Chapter 5 (on hybrid search and the knowledge graph) is repeated in each use mode. In commercial use, eight of the 32 definition questions cannot be answered, because all their gold passages are withheld.
5. **The same filters in Chroma** (8.6): the purpose of this section is to show how, in a vector database, passages can be filtered by their metadata. With the same two filters, the top three passages in Chroma are the same as with exact nearest-neighbour search, for all 32 definition questions and in both use modes.

**No access rules in this demonstration version.** It is for one user, who chooses the use mode. There is no login, so the user's identity is not checked. A full-scale production version should have access rules, called **entitlements**: the access rights of each user or customer, set by contract (Chapter 17, on the full-scale production version). They should be checked each time passages are searched, and can be added as a third filter in the same way as the two in this chapter.

**Code file:** `ragbook/ch08_filters.py`

**Uses:** chromadb 1.5.9 (Chapter 7); Python's `json` and `datetime` modules. From earlier chapters: `load_corpus` (Chapter 2), `KeywordIndex` and `load_questions` (Chapter 3), `SemanticIndex` and `load_embeddings` (Chapter 4), `HybridIndex`, `KnowledgeGraph`, `hits_at` and `saved_question_embedder` (Chapter 5), `open_store` and `store_passages` (Chapter 7).

## 8.2 The licence filter

### 8.2.1 Principles

Each publisher sets its own terms for reuse. If a passage is quoted against these terms, the answer may break the law or a contract. In the corpus, the terms of each source are recorded as one of three **licence classes**, in the field `licence_class`. The terms, and where they were read, are listed in `data/corpus/SOURCES.md`.

| Licence class | Meaning | Sources | Passages |
| --- | --- | --- | --- |
| open | Reuse allowed with attribution, commercial use included | ESA10, BEA, CSO, PPP23, ONS, WB13 | 41 |
| non-commercial | Reuse allowed for non-commercial teaching and research only | QNA17 | 5 |
| quotation only | No open licence; short quotation with full citation only | SNA08, SNA25, UNA14 | 11 |

The **use mode** determines which passages are kept. The user chooses it according to how the answers will be used. There are two:

- **non-commercial**, as in this book and the demonstration version: passages of all three classes are kept.
- **commercial**: only open passages are kept.

Using the quotation-only passages for non-commercial use, and not for commercial use, is the author's choice; it is not legal advice. Anyone who reuses the code for another purpose is responsible for checking the terms of each source. In some full-scale production versions, it is very important to check each source, both for its terms and for security. This is work for specialists and is not covered in this book.

### 8.2.2 Code

`ragbook/ch08_filters.py`, `USE_MODES` and the function `licence_filter`

```python
# The licence classes allowed in each use mode.
USE_MODES = {
    "non-commercial": ["open", "non-commercial", "quotation only"],
    "commercial": ["open"],
}


def licence_filter(passages, use_mode):
    """
    Keep the passages whose licence class the use mode allows.

    Returns two lists: the passages kept, and one record for each passage
    withheld, giving its id and the reason.

    Example:
        kept, withheld = licence_filter(load_corpus(), "commercial")
        len(kept), len(withheld)
        returns (41, 16)
    """
    allowed = USE_MODES[use_mode]
    kept = []
    withheld = []
    for passage in passages:
        if passage["licence_class"] in allowed:
            kept.append(passage)
        else:
            reason = f"licence: '{passage['licence_class']}' is not allowed in {use_mode} use"
            withheld.append({"id": passage["id"], "filter": "licence", "reason": reason})
    return kept, withheld
```

### 8.2.3 Annotations

- `USE_MODES` maps each use mode to the licence classes it allows. A new use mode is one more line.
- Each withheld passage gets a record of three fields: `id`, `filter` and `reason`. The reason is written for a person reading the log (8.4).
- In commercial use, 41 passages are kept and 16 are withheld: five from QNA17 and eleven quotation-only passages.

## 8.3 The edition filter

### 8.3.1 Principles

The corpus has passages from two editions of the SNA: three from the 2008 SNA and six from the 2025 SNA. (In later chapters, "edition" can also mean a dated release of data.) The two differ. For example, to get from GNI to net national income, only consumption of fixed capital is deducted in the 2008 SNA. In the 2025 SNA, it is called "depreciation", and the depletion of natural resources is deducted as well. This matters for the question on how to get from GNI to net national income (question q2-02; ids are explained in Chapter 2).

Therefore, an answer should be based on one edition, or say which edition each part comes from. For example, suppose an answer gives the definition from the 2008 SNA next to a figure calculated as in the 2025 SNA. The figure is lower than the definition implies, because depletion has been deducted as well, and the user cannot see why.

The rule:

1. If an edition is mentioned in the question, only the SNA passages from that edition are kept.
2. If no edition is mentioned, the latest edition is used. A passage from an older edition is withheld only when the newer edition has a passage on the same topic (the field `topic`).
3. Passages from other sources are not affected. ESA 2010 follows the 2008 SNA closely, but it is a separate standard, and each of its passages has a note saying what it covers.

Rule 2 applied to the three 2008 SNA passages:

| 2008 SNA passage | Topic | 2025 SNA passage on the same topic | Result |
| --- | --- | --- | --- |
| sna08-2.144 | Net national income | sna25-3.145 | Withheld |
| sna08-12.26 | Depletion of natural resources | sna25-A4.59, sna25-11.238 | Withheld |
| sna08-15.187 | Real income and the terms of trade | None | Kept |

This is why rule 2 is about topics. If every passage from the 2008 SNA were withheld, the definition of the terms of trade in the 2008 SNA (id sna08-15.187) would be lost. It is the only SNA passage on the terms of trade and the trading gain, and a gold passage for two questions (q2-06, on the terms of trade, and q2-30, on real GDP growth and PPPs).

The filter recognises "2008 SNA", "SNA 2008", "2025 SNA" and "SNA 2025", in any mix of capitals. It does not recognise "the previous SNA" or "SNA08".

Two of the definition questions are answered differently because of rule 2:

- **How do you get from GNI to net national income? (question q2-02).** The answer depends on the edition, but the user has not said which one. The 2008 passage is withheld, so the question is answered from the 2025 SNA alone. A user who wants to compare the two editions has to mention both in the question.
- **What does the depletion of natural resources in the national accounts include? (question q2-03).** There is a gold passage in each edition, and the user has not said which one. The 2008 passage is withheld, so this question too is answered from the 2025 SNA.

### 8.3.2 Code

`ragbook/ch08_filters.py`, `EDITIONS`, `EDITION_NAMES` and the functions `editions_named` and `edition_filter`

```python
# Editions of one standard, oldest first, and the names a question may use.
EDITIONS = ["SNA08", "SNA25"]
EDITION_NAMES = {
    "SNA08": ["2008 SNA", "SNA 2008"],
    "SNA25": ["2025 SNA", "SNA 2025"],
}


def editions_named(question):
    """
    The editions a question names, as source codes, oldest first.

    Example:
        editions_named("What did the 2008 SNA call depreciation?")
        returns ["SNA08"]
    """
    named = []
    for code in EDITIONS:
        for name in EDITION_NAMES[code]:
            if name.lower() in question.lower():
                named.append(code)
                break
    return named


def edition_filter(passages, question):
    """
    Keep the edition of the SNA that the question asks for.

    If one or more editions are mentioned, passages from the other
    editions are withheld. If not, a passage from an older edition
    is withheld only when a newer edition has a passage on the same topic;
    an older passage with no newer counterpart stays. Passages from other
    sources are not affected.

    Example:
        kept, withheld = edition_filter(load_corpus(), "What is net national income?")
        [record["id"] for record in withheld]
        returns ["sna08-2.144", "sna08-12.26"]
    """
    named = editions_named(question)
    newest_topics = {}
    for passage in passages:
        if passage["source_code"] in EDITIONS:
            position = EDITIONS.index(passage["source_code"])
            if position > newest_topics.get(passage["topic"], -1):
                newest_topics[passage["topic"]] = position
    kept = []
    withheld = []
    for passage in passages:
        code = passage["source_code"]
        reason = ""
        if code in EDITIONS and named and code not in named:
            reason = f"edition: the question asks for the {' and '.join(EDITION_NAMES[c][0] for c in named)}"
        elif code in EDITIONS and not named and EDITIONS.index(code) < newest_topics[passage["topic"]]:
            newer = EDITION_NAMES[EDITIONS[newest_topics[passage["topic"]]]][0]
            reason = f"edition: the {newer} has a passage on '{passage['topic']}'"
        if reason:
            withheld.append({"id": passage["id"], "filter": "edition", "reason": reason})
        else:
            kept.append(passage)
    return kept, withheld
```

### 8.3.3 Annotations

- `EDITIONS` lists the editions oldest first, so a passage's position in the list says how new its edition is.
- `newest_topics` maps each SNA topic to the position of the newest edition with a passage on it: 0 for the 2008 SNA, 1 for the 2025 SNA. `.get(passage["topic"], -1)` counts a topic not yet seen as −1, so the first edition found on it is always newer.
- `break` stops checking an edition's other names once one is found, so an edition is listed once.
- `' and '.join(...)` writes "the 2008 SNA and 2025 SNA" when both are mentioned in the question.

## 8.4 Both filters, and a log

### 8.4.1 Principles

The licence filter is used first, then the edition filter. A passage withheld for its licence is not checked again for its edition, so each withheld passage is recorded once, with one reason. In commercial use, every SNA passage is withheld for its licence, so the edition filter has no effect.

The withheld passages can be written to a **log**: a file with one line per passage, giving the time, the use mode, the question, the passage, the filter and the reason. New lines are added at the end, and earlier lines stay. With the log, anyone can check why a passage was not used in an answer. This is done with a separate function, `record_withheld`, so that a search can also be run without writing a file.

This is enough for a demonstration version with one user. In a full-scale production version, the log should be written automatically for every question, because it is used for two purposes. In **governance**, it is evidence: if a customer or an auditor asks why a document was not used, or whether a licence was respected, the answer is in the log. In **product management**, it shows why a question was not answered: because of a licence, or because the search did not find a passage. The first can be solved with a new licence or source, the second with a better search. Because the log contains users' questions, there must be rules for who may read it and how long it is kept.

The file is `logs/withheld.jsonl`. The folder `logs/` is on the reader's own computer only; it is not in the GitHub repository, because it can contain users' questions. The traces of Chapter 15 (on token cost) are saved there too.

### 8.4.2 Code

`ragbook/ch08_filters.py`, the functions `filter_passages` and `record_withheld`

```python
def filter_passages(passages, question, use_mode):
    """
    Apply the licence filter, then the edition filter.

    Returns the passages kept and every withheld record. A passage withheld
    by the licence filter is not checked again for its edition.

    Example:
        kept, withheld = filter_passages(load_corpus(), "What is net national income?", "commercial")
        len(kept)
        returns 41
    """
    kept, withheld_by_licence = licence_filter(passages, use_mode)
    kept, withheld_by_edition = edition_filter(kept, question)
    return kept, withheld_by_licence + withheld_by_edition


def record_withheld(question, use_mode, withheld, log_file=LOG_FILE):
    """
    Add one line to the log for each withheld passage.

    Each line is a JSON record: date and time, use mode, question, passage
    id, filter and reason. New lines are added at the end; earlier lines stay.

    Example:
        record_withheld("What is net national income?", "commercial", withheld)
    """
    log_file = Path(log_file)
    log_file.parent.mkdir(parents=True, exist_ok=True)
    when = datetime.datetime.now().isoformat(timespec="seconds")
    with open(log_file, "a", encoding="utf-8") as file:
        for record in withheld:
            line = {"time": when, "use_mode": use_mode, "question": question}
            line.update(record)
            file.write(json.dumps(line, ensure_ascii=False) + "\n")
```

### 8.4.3 Annotations

- `withheld_by_licence + withheld_by_edition` joins two lists into one.
- `open(log_file, "a", ...)` opens the file to add lines at its end; `"w"` would empty it first.
- `ensure_ascii=False` writes characters such as "é" as they are, so the log stays readable.
- `mkdir(parents=True, exist_ok=True)` makes the folder, and any folder above it, if missing, and does nothing if it exists.

One line of the log, for "How do you get from GNI to net national income?" in commercial use:

```json
{"time": "2026-10-25T19:41:19", "use_mode": "commercial", "question": "How do you get from GNI to net national income?", "id": "qna17-12.1", "filter": "licence", "reason": "licence: 'non-commercial' is not allowed in commercial use"}
```

## 8.5 Searching only the passages that are kept

### 8.5.1 Principles

The filters are used before the search, not after it, for two reasons. First, if passages were removed from a finished top three, fewer than three would be left for the language model. Secondly, BM25 gives more weight to words that are rare in the corpus (Chapter 3, on keyword search). If the filters come first, only the passages that may be used are counted.

For each question, the keyword, semantic and hybrid indexes of Chapter 5 are built again from the passages that are kept (the class `FilteredSearch`). With 57 passages, this takes a few milliseconds.

An **answerable question** is one with at least one gold passage left after filtering (in the code it is called "reachable"). If all the gold passages for a question are withheld, the question cannot be answered from the passages that are left, however good the search is. Therefore, the search is judged only on the answerable questions.

### 8.5.2 Code

`ragbook/ch08_filters.py`, the class `FilteredSearch` and the function `reachable`

```python
class FilteredSearch:
    """
    Chapter 5's hybrid search, run on the passages that pass the filters.

    The indexes are rebuilt for each question from the kept passages, so a
    withheld passage cannot appear in a ranking and does not count in the
    BM25 word statistics. At 57 passages this takes a few milliseconds.

    Example:
        search = FilteredSearch(load_corpus(), load_embeddings(), embed_question)
        results, withheld = search.rank("What is net national income?", "commercial")
    """

    def __init__(self, passages, saved, embed_question):
        self.passages = passages
        self.saved = saved
        self.embed_question = embed_question

    def rank(self, question, use_mode, how_many=3, expand=True):
        kept, withheld = filter_passages(self.passages, question, use_mode)
        vectors = [self.saved[passage["id"]] for passage in kept]
        keyword_index = KeywordIndex(kept)
        semantic_index = SemanticIndex(kept, vectors, self.embed_question)
        hybrid_index = HybridIndex(keyword_index, semantic_index, KnowledgeGraph(kept))
        return hybrid_index.rank(question, how_many=how_many, expand=expand), withheld


def reachable(questions, passages, use_mode):
    """
    The questions that keep at least one gold passage after filtering.

    A question whose gold passages are all withheld cannot be answered from
    the corpus in that use mode, however good the search.

    Example:
        len(reachable(load_questions(), load_corpus(), "commercial"))
        returns 24
    """
    kept_questions = []
    for question in questions:
        kept, withheld = filter_passages(passages, question["question"], use_mode)
        kept_ids = [passage["id"] for passage in kept]
        if any(gold_id in kept_ids for gold_id in question["gold_passages"]):
            kept_questions.append(question)
    return kept_questions
```

### 8.5.3 Annotations

- `rank` returns two things: the ranked passages and the withheld records. The caller can log the second (8.4).
- `expand=True` turns on query expansion from the knowledge graph, as in the last row of Chapter 5's results (5.6).
- `any(...)` is true if at least one gold passage is among the kept ids.

### 8.5.4 Results

These are the results of the hybrid search with query expansion (Chapter 5), on the 32 definition questions. Higher is better. The shares show how good the search is among the questions that can be answered; the column "Answerable questions" shows what is lost through the filters.

| Use mode | Passages kept (of 57) | Answerable questions (of 32) | Gold passage in first place | Gold passage in the top three | Gold passage in the top ten |
| --- | --- | --- | --- | --- | --- |
| No filter (Chapter 5) | 57 | 32 | 24 (75%) | 31 (97%) | 32 (100%) |
| non-commercial | 55 | 32 | 25 (78%) | 31 (97%) | 32 (100%) |
| commercial | 41 | 24 | 19 (79%) | 23 (96%) | 24 (100%) |

In non-commercial use, all 57 passages have a suitable licence, but only 55 are kept. This is because of the edition filter: no edition of the SNA is mentioned in any of the 32 questions, so the two passages from the 2008 SNA that have a newer one on the same topic are withheld (8.3).

- **Non-commercial use.** Only the edition filter has an effect, and only one result changes: for "What is real gross domestic income, and how does it lead to real national income?" (question q2-25), the gold passage moves from second place to first. The gold passage is third in both the keyword and the semantic ranking, as before. But with two passages fewer, BM25 gives slightly different weights to words, and the passage that was in first place falls one place in the keyword ranking. A change of one question is too small to say that filtering improves the search.
- **Commercial use.** For all 24 answerable questions, a gold passage is in the top ten. The other eight (questions q2-02, q2-03, q2-06, q2-08, q2-16, q2-18, q2-19 and q2-32) cannot be answered, because their gold passages are only in sources that may not be used commercially. A better search does not solve this. Either permission is needed, or open sources are added to the corpus, or the user is told that no passage may be used to answer the question.

## 8.6 The same filters in Chroma

### 8.6.1 Principles

In most vector databases, a search can be limited by a **condition** on the metadata (a rule that each passage must meet), so that only the passages that meet it are returned. In Chroma, the condition is applied before the passages are ranked. This is not so in every vector database: if it is applied after the search, fewer passages than needed may be left (8.5.1). Check this before choosing one.

In Chapter 7 (on vector databases), the source, reference, edition, scope and licence of each passage were stored. Two fields are added here: `licence_class` and `passage_id`.

Any number of conditions can be combined. In this demonstration version there are two, one for each filter:

- **Licence filter:** `licence_class` is one of the classes allowed in the use mode. The same condition can be used for any collection with this field, such as the chunks of Chapter 6 (on chunking), if the licence class of their source is added.
- **Edition filter:** `passage_id` is not one of the passages withheld by the edition filter in 8.3.

### 8.6.2 Code

`ragbook/ch08_filters.py`, the functions `add_filter_fields`, `chroma_filter`, `search_store_filtered` and `compare_with_filtered_exact`

```python
def add_filter_fields(collection, passages):
    """
    Add the fields the filters read to each stored passage's metadata.

    Chapter 7 stored source, reference, edition, scope and licence. Chroma merges
    new fields into the metadata already stored, so nothing else changes.

    Example:
        add_filter_fields(collection, load_corpus())
    """
    collection.update(
        ids=[passage["id"] for passage in passages],
        metadatas=[{"licence_class": passage["licence_class"], "passage_id": passage["id"]}
                   for passage in passages],
    )


def chroma_filter(use_mode, withheld):
    """
    Turn the use mode and the edition filter's withheld ids into a Chroma
    "where" condition.

    The licence condition reads licence_class, so it works on any collection
    whose items have that field. The edition condition lists the passages
    to leave out.

    Example:
        chroma_filter("commercial", [])
        returns {"licence_class": {"$in": ["open"]}}
    """
    licence = {"licence_class": {"$in": USE_MODES[use_mode]}}
    edition_ids = [record["id"] for record in withheld if record["filter"] == "edition"]
    if not edition_ids:
        return licence
    return {"$and": [licence, {"passage_id": {"$nin": edition_ids}}]}


def search_store_filtered(collection, question_vector, where, how_many=3):
    """
    Chapter 7's search, with Chroma checking the condition before it ranks.

    Example:
        search_store_filtered(collection, vector, chroma_filter("commercial", []))
        returns only passages whose licence_class is "open"
    """
    answer = collection.query(query_embeddings=[np.asarray(question_vector).tolist()],
                              n_results=how_many, where=where)
    results = []
    for passage_id, metadata, distance in zip(answer["ids"][0], answer["metadatas"][0], answer["distances"][0]):
        result = {"id": passage_id, "similarity": 1 - distance}
        result.update(metadata)
        results.append(result)
    return results


def compare_with_filtered_exact(collection, passages, saved, questions, use_mode, how_many=3):
    """
    For each question, compare Chroma's filtered top passages with an exact
    semantic ranking of the passages that pass the same filters.

    Returns the number of questions that agree and the ids of any that do not.
    """
    same = 0
    different = []
    for question in questions:
        kept, withheld = filter_passages(passages, question["question"], use_mode)
        vector = saved[question["id"]]
        index = SemanticIndex(kept, [saved[p["id"]] for p in kept], lambda text: vector)
        exact_ids = [p["id"] for p in index.rank(question["question"], how_many)]
        where = chroma_filter(use_mode, withheld)
        chroma_ids = [r["id"] for r in search_store_filtered(collection, vector, where, how_many)]
        if chroma_ids == exact_ids:
            same += 1
        else:
            different.append(question["id"])
    return same, different
```

### 8.6.3 Annotations

- `$in`, `$nin` and `$and` are Chroma's words for "is one of", "is not one of" and "all of these".
- `where=` is the condition on the metadata. In Chroma, it is applied before the passages are ranked.
- `lambda text: vector` is a one-line function that returns the question's saved embedding whatever text it is given, so the embedding model is not used.
- In `compare_with_filtered_exact`, the semantic index of Chapter 4 is built from the kept passages only, and its top three passages are compared with those from Chroma, in order.

For all 32 definition questions, and in both use modes, the top three passages in Chroma are the same as with exact nearest-neighbour search on the passages that are kept, in the same order.

## 8.7 Tests, glossary and links

### 8.7.1 Tests

The file `tests/test_ch08_filters.py` has 12 tests. They can be run without the embedding model. For the tests on Chroma, the database is made in a temporary folder. Run them with `python -m pytest tests/test_ch08_filters.py -v`.

| Test | What is checked |
| --- | --- |
| Non-commercial use | All 57 passages are kept by the licence filter. |
| Commercial use | Only open passages are kept: 41 of the 57. The other 16 are withheld, each with a reason. |
| Editions mentioned in a question | "2008 SNA" is found in a question, and so are both editions when both are mentioned. If no edition is mentioned, the list of editions is empty. |
| No edition mentioned | sna08-2.144 and sna08-12.26 are withheld, because there is a newer passage on the same topic. sna08-15.187 is kept (8.3.1). |
| One edition mentioned | If the 2008 SNA is mentioned, only the passages from the 2025 SNA are withheld. The passages from the 2008 SNA, ESA 2010 and BEA are kept. |
| Both filters | For every question, in both use modes, each of the 57 passages is either kept or withheld, not both. |
| Log | One line with six fields is written for each withheld passage. If the same question is asked again, new lines are added and the earlier ones stay. |
| Filtered search | For every question in commercial use, the first ten results do not include a withheld passage. |
| Answerable questions | In commercial use, the eight questions listed in 8.5.4 cannot be answered. |
| Condition for Chroma | The condition on the metadata is checked for commercial use, and for non-commercial use with one passage withheld by the edition filter (8.6.1). |
| Licence filter in Chroma | In commercial use, all ten passages returned for one question are open. |
| Chroma against exact nearest-neighbour search | For all 32 definition questions, in both use modes, the top three passages are the same, in the same order (8.6.3). |

### 8.7.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Filter and log are explained where they are first used.

### 8.7.3 Links

- [Chroma documentation](https://docs.trychroma.com/)
- [Python `json` module](https://docs.python.org/3/library/json.html)
- [Python `datetime` module](https://docs.python.org/3/library/datetime.html)
- [Creative Commons licences](https://creativecommons.org/licenses/)
- [Chapter 8 code on GitHub](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/ch08_filters.py)
- [Pan, J. J., Wang, J. and Li, G. (2023), "Survey of Vector Database Management Systems", arXiv:2310.14021](https://arxiv.org/abs/2310.14021)
