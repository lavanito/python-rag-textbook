# Chapter 5 — Hybrid search and the knowledge graph

## 5.1 The purpose of this chapter

The purpose of this chapter is to show how to combine keyword search and semantic search, and then to add aliases from a knowledge graph. Keyword search finds passages that use the question's own words. Semantic search can also find passages that say the same thing in other words, but may rank a passage with the exact term lower. Combining them uses both kinds of match. The knowledge graph adds the other names of a concept (aliases), because manuals can differ: "consumption of fixed capital" in the 2008 SNA is "depreciation" in the 2025 SNA.

The same concept has different names in different manuals. If the names are recorded, passages from all of them can be found.

The main sections of this chapter are:

1. **Reciprocal rank fusion** (5.2): the two rankings are combined into one, using each passage's place in each ranking (first, second, third and so on, as in an Olympic race) instead of its score.
2. **The knowledge graph** (5.3): the concepts named in a question are found with the knowledge graph built for this book.
3. **Query expansion** (5.4): the other names of each concept are added to the question before the keyword search. A question about "GNI" can then find passages that say only "gross national income", for example.
4. **From a concept to its passages** (5.5): the passages about a concept are found in each manual without a search, by following the relations in the knowledge graph. Some relations record which passages define or discuss a concept; another records that two similar names mean different concepts.

Each method is tested on the 32 definition questions in this book. What matters for each question is how high the first gold passage (a passage that contains facts of the expected answer) is in the ranking. A good method puts one high up for as many questions as possible, so for each of the three measures a higher count is better, and 32 is the highest possible.

- **Questions with a gold passage in the top three.** This matters most here, because the first three passages are given to the language model (Chapters 2 and 11). If no gold passage is among them, the language model does not have the facts it needs.
- **Questions with a gold passage in first place.** This shows how often the best-ranked passage is a gold one.
- **Questions with a gold passage in the top ten.** This matters when the first ten passages are ranked again by a second method (Chapter 9, on reranking). A passage outside them cannot be moved up.

A difference of one or two questions is small: with 32 questions it could be chance (Chapter 10, on measuring how good a search is).

| Method | Gold passage in first place | Gold passage in the top three | Gold passage in the top ten |
| --- | --- | --- | --- |
| BM25 (Chapter 3) | 26 | 30 | 31 |
| Semantic search (Chapter 4) | 18 | 32 | 32 |
| Hybrid search | 27 | 30 | 32 |
| Hybrid search with query expansion | 24 | 31 | 32 |

No method is best on all three measures. Semantic search puts a gold passage in the top three for all 32 questions, but in first place for only 18. Hybrid search puts one in first place for 27 questions, the most of any method, but in the top three for only 30. Hybrid search with query expansion is between the two on both measures: 31 questions in the top three and 24 in first place. It is the method used in Chapter 8 (on filters). The questions behind these differences are discussed in 5.6.

All four methods do well in this test: each puts a gold passage in the top three for at least 30 of the 32 questions. But 32 questions and 57 passages are too few to show which method would be best for new questions at full scale. Moreover, the best method may be domain specific, and the costs of different types of errors might matter. For example, a wrong answer can lead to a wrong decision, while a question left unanswered takes an expert's time.

Hybrid search is still used in this book, for three reasons:

- **The two searches miss different passages.** Keyword search can miss a passage that uses other words. Semantic search can rank a passage with the exact term too low. When both are used, a passage missed by one can still be found by the other.
- **Combining rankings has worked in much larger tests.** The authors of reciprocal rank fusion combined the rankings of many search methods on standard test collections (sets of documents and questions for which the correct documents are known). The combined ranking was nearly always better than the best single one (Cormack, Clarke and Büttcher, 2009).
- **The best single method changes with the domain.** In a test on 18 collections from different domains, BM25 did well across them, while semantic search often did less well (Thakur and others, 2021). In this small test, semantic search does best in the top three. With hybrid search, there is no need to know in advance which of the two will suit a domain.

Query expansion is added because the manuals use different names for the same concept. It is worth testing in any domain where this happens, and a list of aliases is needed.

So the method can be used in other domains and at full scale, but this exercise should be repeated: new counts made, with many more questions from that domain, and then interpreted again.

**Code file:** `ragbook/ch05_hybrid_search.py`

**Uses:** Chapter 2 (`load_corpus`); Chapter 3 (`search_words`, `KeywordIndex`, `load_questions`); Chapter 4 (`SemanticIndex`, `load_embeddings`); Python's `csv` and `re` modules. The embeddings saved in Chapter 4 are used, so no embedding model or internet connection is needed.

## 5.2 Reciprocal rank fusion

### 5.2.1 Principles

**Hybrid search** runs keyword search and semantic search on the same question and combines the two rankings. The difficulty is the scores: a BM25 score has no upper limit, while a cosine similarity runs from −1 to 1, so the two cannot simply be added.

**Reciprocal rank fusion** (RRF) uses each passage's place in the ranking instead of its score. A ranking is the whole list in order; a place is where one passage is in that list. In economists' terms, a score is cardinal (its size matters) and a place is ordinal (only the order matters). A passage in place r of a ranking scores 1 / (k + r); its scores from each ranking are added:

```latex
\text{RRF}(p) = \sum_{\text{rankings}} \frac{1}{k + r(p)}
```

- **k** is a constant, set to 60 as in the paper that proposed the method (Cormack, Clarke and Büttcher, 2009; 5.8.3).
- With k = 60, first place scores 1/61 and second 1/62, which is almost the same. So a passage ranked high by both methods scores more than one ranked first by one method and low by the other.
- A passage missing from one ranking scores nothing from it. Keyword search leaves out passages that share no word with the question (3.6); they can still score from semantic search.

An election has the same problem: how strongly two voters feel cannot be compared, but the order of their choices can be. RRF is like an election decided on points: each search is a voter, each place in its ranking scores points, and the points are added. Thus, RRF only combines rankings. It does not measure how good they are. Naoero (called Nauru until July 2026) elects its parliament on points: a first choice scores 1, a second 1/2 and a third 1/3, which is RRF with k = 0.

RRF is simple, and no training examples are needed. In a full-scale production version, adding weighted scores is also worth testing (Bruch, Gai and Ingber, 2023).

### 5.2.2 Code

`ragbook/ch05_hybrid_search.py`, function `reciprocal_rank_fusion`

```python
def reciprocal_rank_fusion(rankings, k=60, how_many=3):
    """
    Combine several rankings of passages into one.

    Each passage scores 1 / (k + rank) in each ranking it appears in, and the
    scores are added. Only places count, not the original scores, so BM25
    scores and cosine similarities can be combined although their scales
    differ. k = 60 is the value used in the method's original paper; it stops
    first place from counting for much more than second or third.

    Equal totals keep the order in which passages were first met.

    Example:
        reciprocal_rank_fusion([[a, b, c], [b, c, a]], how_many=1)
        returns [b]: 1/62 + 1/61 beats a's 1/61 + 1/63
    """
    totals = {}
    passages_by_id = {}
    for ranking in rankings:
        for rank, passage in enumerate(ranking, start=1):
            passage_id = passage["id"]
            totals[passage_id] = totals.get(passage_id, 0.0) + 1 / (k + rank)
            passages_by_id[passage_id] = passage
    order = sorted(totals, key=lambda passage_id: -totals[passage_id])
    best = []
    for passage_id in order[:how_many]:
        best.append(passages_by_id[passage_id])
    return best
```

### 5.2.3 Annotations

- `enumerate(ranking, start=1)` gives each passage with its place, counting from 1, not 0.
- `totals.get(passage_id, 0.0)` starts a passage at zero the first time it is met, as `document_frequencies` did in Chapter 3 (3.4.2).
- `passages_by_id` keeps each passage itself, so the function can return passages, not only ids.
- `sorted(totals, ...)` sorts the ids. A dictionary keeps the order in which keys were added, and `sorted` keeps equal items in their original order, so equal totals keep the order in which passages were first met.

## 5.3 The knowledge graph, and the concepts a question names

### 5.3.1 Principles

The **knowledge graph** is a small, hand-built record of the ideas in the corpus and how they relate, kept in `data/knowledge_graph/`. This chapter is its first use.

Two of its three parts are used here: an **ontology**, the rules that say which kinds of entity exist and which relations are allowed between them, and the facts that follow those rules. The third part, the agreed terms, and how all three were built are explained in Chapter 16 (on the ontology pipeline). The terms are defined in the [glossary](appB_glossary.md).

- `entities.csv` lists 68 entities: concepts, manuals, economies and measures. Each has an id, a kind, a label and other names (**aliases**). For example, the concept `gni` has the label "gross national income" and the aliases "GNI" and "national income".
- `triples.csv` contains 136 **triples**. A triple is one statement in three parts: subject, relation and object. For example, `nni, defined_in, sna08-2.144` says that paragraph 2.144 of the 2008 SNA defines net national income. Every triple records its evidence: a passage, or `author` for the author's own framing.
- `schema.json` is the ontology. It lists the five kinds of entity (the four above, and passages, which are in the corpus file) and the thirteen relations allowed between them.

To use the knowledge graph, the concepts that a question names must be found first. The question and each name in the knowledge graph (the latter being a concept's label or one of its aliases) are split into lower-case words, without common words such as "of" (`search_words`, Chapter 3). A concept is found if all the words of one of its names are in the question, next to each other and in the same order. This is an exact match: no BM25 score or embedding is used, so a name with a spelling mistake is not found. For example, "What is the consumption of fixed capital?" becomes "consumption", "fixed", "capital", which are the words of one of the names.

In three cases, an exact match alone would find the wrong concept or miss the correct one, so a rule is needed:

- **One concept inside another.** "Net national income" contains "national income", which can also mean GNI. A question about net national income would find both concepts. So where one match is inside a longer one, only the longer one is used.
- **Notes in brackets.** The concept "gross domestic income (BEA)" has a note to show whose term it is. A question will rarely include the note, so "(BEA)" is left out of the match.
- **The asterisk in GNI\*.** This is Ireland's modified GNI. The asterisk is lost when the text is split into words, so every question about GNI would also find modified GNI. So "GNI*" is matched only if the question has the asterisk too.

Apart from the asterisk, a test checks that the same words never lead to two unrelated concepts (5.8.1).

### 5.3.2 Code

`ragbook/ch05_hybrid_search.py`, functions `read_csv` and `phrase_positions`, and class `KnowledgeGraph`

```python
def read_csv(file_path):
    """
    Read a CSV file into a list of dictionaries, one per row.

    Example:
        read_csv(GRAPH_FOLDER / "entities.csv")[0]["id"]
        returns "terms_of_trade"
    """
    with open(file_path, encoding="utf-8") as file:
        return list(csv.DictReader(file))
```

```python
def phrase_positions(phrase, words):
    """
    Find where a phrase appears in a list of search words.

    The phrase is cleaned exactly as the words were (Chapter 3's
    search_words), then looked for word by word. Each match is returned as
    (start, end) positions.

    Example:
        phrase_positions("national income", ["net", "national", "income"])
        returns [(1, 3)]
    """
    phrase_words = search_words(phrase)
    if phrase_words == []:
        return []
    size = len(phrase_words)
    found = []
    for start in range(len(words) - size + 1):
        if words[start:start + size] == phrase_words:
            found.append((start, start + size))
    return found
```

```python
# Relations that read the same in both directions.
TWO_WAY_RELATIONS = ["same_as", "differs_from", "related_to"]
```

```python
class KnowledgeGraph:
    """
    The knowledge graph: what each concept is called, and how entities are related.

    Example:
        knowledge_graph = KnowledgeGraph(load_corpus())
        knowledge_graph.concepts_in("What is GDI?")
        returns ["bea_gdi"]
    """

    def __init__(self, passages, folder=GRAPH_FOLDER):
        self.entities = {}
        for row in read_csv(folder / "entities.csv"):
            self.entities[row["id"]] = row
        self.triples = read_csv(folder / "triples.csv")
        self.passages = {}
        for passage in passages:
            self.passages[passage["id"]] = passage

    def names(self, concept_id):
        """
        Every name of a concept: its label, then its aliases.

        A note in brackets at the end of a label, such as "(BEA)", says whose
        term it is; it is not part of the name, so it is dropped.

        Example:
            names("bea_gdi")
            returns ["gross domestic income", "GDI", "income-side GDP"]
        """
        entity = self.entities[concept_id]
        label = re.sub(r"\s*\([^)]*\)$", "", entity["label"])
        names = [label]
        for alias in entity["aliases"].split(";"):
            alias = alias.strip()
            if alias != "":
                names.append(alias)
        return names

    def concepts_in(self, question):
        """
        List the concepts a question names, by label or alias.

        When one concept's name lies inside a longer name found in the same
        place, only the longer one counts: "net national income" is NNI, not
        also "national income" (GNI).

        A name with an asterisk, such as "GNI*", counts only where the
        question writes the asterisk: cleaning drops it, and "GNI*" would
        otherwise read as "GNI".

        Example:
            concepts_in("How do you get from GNI to net national income?")
            returns ["gni", "nni"]
        """
        words = search_words(question)
        matches = {}
        for concept_id, entity in self.entities.items():
            if entity["type"] != "Concept":
                continue
            places = []
            for name in self.names(concept_id):
                if "*" in name and name.lower() not in question.lower():
                    continue
                places.extend(phrase_positions(name, words))
            if places != []:
                matches[concept_id] = places

        found = []
        for concept_id, places in matches.items():
            if not self.always_inside_longer_name(concept_id, places, matches):
                found.append(concept_id)
        return found

    def always_inside_longer_name(self, concept_id, places, matches):
        """True if every place a concept was found lies inside a longer match of another concept."""
        for start, end in places:
            inside = False
            for other_id, other_places in matches.items():
                if other_id == concept_id:
                    continue
                for other_start, other_end in other_places:
                    longer = other_end - other_start > end - start
                    if longer and other_start <= start and end <= other_end:
                        inside = True
            if not inside:
                return False
        return True

    def linked(self, concept_id, relation):
        """
        Everything with a given relation to a concept, and the note on each relation.

        same_as, differs_from and related_to read both ways, so they are
        followed from either end.

        Example:
            linked("chained_dollars", "related_to")
            returns [("chain_linking", "BEA's name for chain-linked volumes ...")]
        """
        found = []
        for triple in self.triples:
            if triple["relation"] != relation:
                continue
            if triple["subject"] == concept_id:
                found.append((triple["object"], triple["note"]))
            elif triple["object"] == concept_id and relation in TWO_WAY_RELATIONS:
                found.append((triple["subject"], triple["note"]))
        return found
```

### 5.3.3 Annotations

- `csv.DictReader` reads a CSV file row by row, each row a dictionary keyed by the column names in the first line.
- `re.sub(r"\s*\([^)]*\)$", "", ...)` removes a note in brackets at the end of a label. `re` is Python's module for **regular expressions**, patterns that describe text: `\(` is an opening bracket, `[^)]*` any characters except a closing bracket, `$` the end of the text.
- `words[start:start + size] == phrase_words` compares a slice of the question's words with the phrase, one position at a time.
- `matches` maps each concept to every place its names were found, as (start, end) pairs; `always_inside_longer_name` is then used to keep only the longer match.
- `linked` reads the triples each time it is called. With 136 triples that takes no noticeable time; a larger graph would be indexed once, as `KeywordIndex` does for words.

## 5.4 Widening the keyword search with aliases

### 5.4.1 Principles

**Query expansion** adds words to a question before searching. Here, the added words are the preferred label and the aliases of each concept mentioned in the question, including those used in other manuals.

Chapter 4 showed why this might help (4.7.1). The question "What is the difference between GDP and GNI?" failed with BM25 because the passage that defines GNI writes "gross national income" in full. Query expansion adds that phrase.

The expanded question is used for keyword search only. Semantic search keeps the original question, for two reasons: its saved embedding can be reused, and the embedding model already places many synonyms close together (4.2.1).

Query expansion has a disadvantage. "Gross domestic product" and "domestic product" are added to every question about GDP, and each of these words is in 10 or 11 of the 57 passages, so many passages that do not answer the question score higher. The effect is measured in 5.6.

`HybridIndex` puts the parts together: it ranks every passage both ways, optionally with the expanded question for BM25, then combines the two rankings with RRF.

### 5.4.2 Code

`ragbook/ch05_hybrid_search.py`, function `expand_question` and class `HybridIndex`

```python
def expand_question(knowledge_graph, question):
    """
    Add the other names of each concept the question names to the question.

    Names of concepts with the relation same_as are added too: they are
    second entries for the same concept. The longer question is then used
    for keyword search only; semantic search keeps the original.

    Example:
        expand_question(knowledge_graph, "What is the difference between GDP and GNI?")
        returns the question followed by "gross domestic product GDP domestic
        product gross national income GNI national income"
    """
    extra_names = []
    for concept_id in knowledge_graph.concepts_in(question):
        same_concepts = [concept_id]
        for other_id, note in knowledge_graph.linked(concept_id, "same_as"):
            same_concepts.append(other_id)
        for same_id in same_concepts:
            for name in knowledge_graph.names(same_id):
                if name not in extra_names:
                    extra_names.append(name)
    if extra_names == []:
        return question
    return question + " " + " ".join(extra_names)
```

```python
class HybridIndex:
    """
    Keyword and semantic search combined by reciprocal rank fusion, with an
    option to widen the keyword search from the knowledge graph.

    Example:
        index = HybridIndex(keyword_index, semantic_index, knowledge_graph)
        index.rank("What is the difference between GDP and GNI?", expand=True)
        returns the three best passages after RRF
    """

    def __init__(self, keyword_index, semantic_index, knowledge_graph):
        self.keyword_index = keyword_index
        self.semantic_index = semantic_index
        self.knowledge_graph = knowledge_graph

    def rank(self, question, how_many=3, expand=False):
        """
        Rank every passage both ways, then combine the two rankings with RRF.

        With expand=True the keyword ranking uses the expanded question.
        """
        everything = len(self.keyword_index.passages)
        keyword_question = question
        if expand:
            keyword_question = expand_question(self.knowledge_graph, question)
        keyword_ranking = self.keyword_index.rank(keyword_question, "bm25", how_many=everything)
        semantic_ranking = self.semantic_index.rank(question, how_many=everything)
        return reciprocal_rank_fusion([keyword_ranking, semantic_ranking], how_many=how_many)
```

### 5.4.3 Annotations

- `for other_id, note in knowledge_graph.linked(...)` unpacks each (id, note) pair into two names; the note is not needed here.
- `if name not in extra_names` stops a name being added twice when two matched concepts share it.
- `" ".join(extra_names)` joins the names with spaces, as in Chapter 1 (1.6).
- `everything = len(self.keyword_index.passages)` asks both methods for a full ranking. For RRF, the whole order of each method is used: a passage in fifth place still adds to its total.

## 5.5 From a concept to its passages, in each manual

### 5.5.1 Principles

A search ranks passages by how well they match the question. In the knowledge graph, the passages about each concept are already recorded, manual by manual, so they can be found without a search. This is **traversal**: following relations from one entity to the next.

From a concept, these relations are followed:

- `defined_in` and `discussed_in` to its passages, grouped by the manual each passage comes from (definitions first);
- `same_as` to a second entry for the same concept, and on to its passages;
- `differs_from` to a concept with a similar name that an answer must not mix up with this one.

The relation `same_as` is supported by the code but not used in the demonstration version: each concept has one entry, and the names used in other manuals are recorded as its aliases. In a full-scale production version the relation is important. Several teams or data providers may each have their own entry for the same concept. The relation records that the entries mean the same, so that the names and passages of all of them are used.

Two examples show what traversal adds:

- **Consumption of fixed capital.** The 2025 SNA renames it depreciation. With the question "What is consumption of fixed capital?", keyword search does not find the 2025 SNA paragraph on net national income (id sna25-3.145; ids are explained in Chapter 2), which writes only "depreciation", and semantic search ranks it thirteenth. In the knowledge graph this passage is recorded under the concept, with the relation `discussed_in`, so it is found directly.
- **GDI.** BEA's gross domestic income is GDP measured from incomes. Real gross domestic income in the SNA is a different measure: it adds the trading gain. The letters are the same. The `differs_from` relation leads to the ESA 2010 passage on real income and the terms of trade, with a note, so the answer can say which GDI it means.

Only what is recorded in the knowledge graph can be found by traversal. A passage that is in no triple is missed, so traversal is used with search, not in its place. The `defined_in` relations are used again in Chapter 14 (on checking answers), to choose the passages for an explanation.

### 5.5.2 Code

`ragbook/ch05_hybrid_search.py`, functions `passages_by_manual` and `concept_trail`

```python
def passages_by_manual(knowledge_graph, concept_id):
    """
    The passages that define or discuss a concept, grouped by manual.

    Each manual maps to a list of (passage id, relation) pairs, definitions
    first. The manual is the passage's source_code in the corpus.

    Example:
        passages_by_manual(knowledge_graph, "nni")
        returns {"SNA08": [("sna08-2.144", "defined_in")],
                 "SNA25": [("sna25-3.145", "defined_in")],
                 "ESA10": [("esa10-8.94", "discussed_in")]}
    """
    grouped = {}
    for relation in ["defined_in", "discussed_in"]:
        for passage_id, note in knowledge_graph.linked(concept_id, relation):
            manual = knowledge_graph.passages[passage_id]["source_code"]
            if manual not in grouped:
                grouped[manual] = []
            grouped[manual].append((passage_id, relation))
    return grouped
```

```python
def concept_trail(knowledge_graph, concept_id):
    """
    A concept's passages, then those of the concepts it is the same as or
    differs from.

    Returns a list of (concept id, relation that led there, note, passages
    by manual). same_as leads to a second entry for the same concept;
    differs_from leads to a concept an answer must not mix up with this one.

    Example:
        concept_trail(knowledge_graph, "bea_gdi")
        returns BEA's GDI passages, then real GDI (SNA) under differs_from
    """
    trail = [(concept_id, "asked", "", passages_by_manual(knowledge_graph, concept_id))]
    for relation in ["same_as", "differs_from"]:
        for other_id, note in knowledge_graph.linked(concept_id, relation):
            trail.append((other_id, relation, note, passages_by_manual(knowledge_graph, other_id)))
    return trail
```

### 5.5.3 Annotations

- The manual comes from the passage's `source_code` field in the corpus, not from the knowledge graph, so the two never disagree.
- `if manual not in grouped: grouped[manual] = []` creates an empty list the first time a manual is met.
- The loop over `["defined_in", "discussed_in"]` puts definitions first within each manual.
- `concept_trail` returns a list of four-part tuples; the worked example (5.7) prints them.

## 5.6 Measuring the first place, the top three and the top ten

### 5.6.1 Principles

In Chapters 3 and 4, the measure was the number of questions with a gold passage in the top three. Here it is also measured as the number in first place and in the top ten, and in all cases the maximum is 32. As shares, these are called "the hit rates at one, three and ten". For example, hybrid search has a gold passage in first place for 27 of the 32 questions, so its hit rate at one is 84%. The questions are counted with the function `hits_at`; its argument `depth` is the number of passages checked from the top of the ranking.

| Method | Gold passage in first place | Gold passage in the top three | Gold passage in the top ten | Questions missed (no gold passage in the top three) |
| --- | --- | --- | --- | --- |
| BM25 (Chapter 3) | 26 | 30 | 31 | q2-04, q2-30 |
| Semantic search (Chapter 4) | 18 | 32 | 32 | None |
| Hybrid search | 27 | 30 | 32 | q2-04, q2-30 |
| Hybrid search with query expansion | 24 | 31 | 32 | q2-30 |

**Hybrid search puts a gold passage in first place for the most questions.** It does so for 27 questions, more than either method alone. In the top ten it finds one for all 32, the same as semantic search and one more than BM25.

**Hybrid search puts a gold passage in the top three for two questions fewer than semantic search.** This is the measure that matters most for the answer. With RRF, a passage ranked fairly high by both methods scores more than a passage ranked second by one method and far down by the other. For "What is the difference between GDP and GNI?" (question q2-04), semantic search ranks a gold passage second and BM25 nineteenth; the hybrid ranking puts it ninth, so semantic search alone finds the question and hybrid search does not. For the long question on real GDP growth and PPPs (question q2-30), McCarthy's passage on extrapolating PPPs (id wb13-mccarthy-ipd) comes second; it is not a gold passage for this question. The gold passage on comparisons across countries and across time comes fifth.

**With query expansion, the question on GDP and GNI is found, but some gold passages rank lower.** BM25 now ranks a gold passage for this question (q2-04) fifth instead of nineteenth, and hybrid search ranks it third. For "Why are GDP estimates revised?" (question q2-17), hybrid search ranks the BEA passage on why estimates are revised (id bea-ch1-revisions) fourth, behind Deaton's passage on the 2005 revisions of PPPs. Query expansion adds "gross domestic product" and "domestic product", words which are in other passages too, so the BEA passage falls to sixth. The question counts as found either way, because the IMF passage on revision policy (id qna17-10.48) comes first. With query expansion, first places also fall from 27 to 24: four questions lose a gold passage in first place and one gains it. The question on real GDP growth and PPPs is still missed: its gold passages rise only to fourth and fifth.

These figures are for the corpus of 57 passages and the gold passages of 28 October 2026. The results change when passages or gold passages are added, so in Chapter 10 retrieval is measured again after each such change.

Several rules to limit query expansion were tried: expanding only concepts named in few passages, and giving added words less weight. With each of these rules, one more question was found and another was lost. If a rule is chosen because it scores best on these 32 questions, it may not work on new ones. So the plain rule is kept, and its results are reported. These difficulties are not particular to national accounts. In any domain, added words can bring up the passage that answers the question, but also others that do not (Manning, Raghavan and Schütze, 2008). So query expansion should be tested before it is used.

Query expansion is measured separately, with more measures, in Chapter 10. Three points from Chapter 3 (3.8.1) apply here too:

- The counts show whether a gold passage was found, not whether the answer is correct.
- The gold passages were judged by the author.
- There are only 32 questions, so one question is about three percentage points.

### 5.6.2 Code

`ragbook/ch05_hybrid_search.py`, functions `hits_at`, `saved_question_embedder` and `build_indexes`

```python
def hits_at(rank_function, questions, depth):
    """
    Count the questions with at least one gold passage in the first `depth` places.

    Chapter 3's top_three_hits is hits_at(..., depth=3); rank_function must
    return at least `depth` passages for the count to be fair.

    Example:
        hits_at(lambda q: index.rank(q, how_many=10), questions, depth=1)
        counts the questions whose first passage is a gold one
    """
    hits = 0
    for question in questions:
        found_ids = []
        for passage in rank_function(question["question"])[:depth]:
            found_ids.append(passage["id"])
        for gold_id in question["gold_passages"]:
            if gold_id in found_ids:
                hits = hits + 1
                break
    return hits
```

```python
def saved_question_embedder(questions, saved):
    """
    A function that returns the saved embedding of a question in the question bank, so the
    chapter runs without the model. Questions outside the bank are refused.

    Example:
        embed = saved_question_embedder(load_questions(), load_embeddings())
        embed("What is GDI?").shape
        returns (384,)
    """
    ids_by_text = {}
    for question in questions:
        ids_by_text[question["question"]] = question["id"]

    def embed_question(text):
        if text not in ids_by_text:
            raise KeyError(f"No saved embedding for: {text} (load the model as in Chapter 4)")
        return saved[ids_by_text[text]]

    return embed_question
```

```python
def build_indexes():
    """
    Build the keyword, semantic and hybrid indexes and the knowledge graph from
    the saved files.

    Example:
        keyword_index, semantic_index, hybrid_index, questions = build_indexes()
    """
    passages = load_corpus()
    questions = load_questions()
    saved = load_embeddings()
    passage_vectors = []
    for passage in passages:
        passage_vectors.append(saved[passage["id"]])
    keyword_index = KeywordIndex(passages)
    semantic_index = SemanticIndex(passages, passage_vectors,
                                   saved_question_embedder(questions, saved))
    hybrid_index = HybridIndex(keyword_index, semantic_index, KnowledgeGraph(passages))
    return keyword_index, semantic_index, hybrid_index, questions
```

### 5.6.3 Annotations

- `rank_function(question["question"])[:depth]` keeps the first `depth` passages; the ranking function must return at least that many.
- `saved_question_embedder` builds and returns a function, `embed_question`, that remembers `ids_by_text`. A function defined inside another and returned this way is a **closure**.
- `raise KeyError(...)` stops with a clear message if a question has no saved embedding. For a new question, the embedding model is used, as in Chapter 4 (4.4).
- `build_indexes` returns four things at once; `keyword_index, semantic_index, hybrid_index, questions = build_indexes()` unpacks them.

## 5.7 Running the worked example

From the repository folder:

```text
python -m ragbook.ch05_hybrid_search
```

The output on 28 December 2026:

```text
5.2  Reciprocal rank fusion on two short rankings
     [a, b, c] and [b, c, a] give ['b', 'a', 'c']

5.3  Concepts named in a question
     How do you get from GNI to net national income?
       -> ['gni', 'nni']
     What is GDI?
       -> ['bea_gdi']
     What is real gross domestic income, and how does it lead to real gross national income?
       -> ['real_gdi', 'gni']

5.4  What is the difference between GDP and GNI?
     expanded: What is the difference between GDP and GNI? gross domestic product GDP domestic product gross national income GNI national income
     hybrid search: ['cso-gnistar-6', 'cso-gnistar-3', 'cso-gnistar-1']
     hybrid search + query expansion: ['cso-gnistar-6', 'bea-ch2-ndp-gni', 'bea-ch2-gnp']

5.5  From 'consumption of fixed capital' to its passages
     asked: consumption_of_fixed_capital
       ESA10: esa10-3.139 [defined_in]
       SNA08: sna08-2.144 [discussed_in]
       SNA25: sna25-3.145 [discussed_in]

5.5  From 'gross domestic income' to its passages
     asked: bea_gdi
       BEA: bea-ch2-ndp-gni [defined_in]
     differs_from: real_gdi  (Same letters: the SNA measure adds the trading gain; BEA's GDI is GDP measured from incomes)
       ESA10: esa10-10.47 [discussed_in]

5.6  Questions with a gold passage within the first 1, 3 and 10 places (of 32)
     BM25 (Chapter 3)                  26  30  31
     Semantic search (Chapter 4)       18  32  32
     Hybrid search                     27  30  32
     Hybrid search + query expansion   24  31  32
```

Three points stand out.

- **RRF on two short rankings.** In [a, b, c] and [b, c, a], b is second and first: 1/62 + 1/61. a is first and third: 1/61 + 1/63. The passage both rankings place well comes first.
- **The GDP and GNI question.** Without query expansion, all three places go to passages from the CSO's page on modified GNI, which use "GNI" often. With query expansion, BEA's passages on GDP, GNP and GNI enter, including the one on gross national product (id bea-ch2-gnp), a gold passage.
- **The trails.** Consumption of fixed capital leads directly to its passages in three manuals, including the 2025 SNA, which calls it depreciation. BEA's GDI leads to the ESA 2010 passage on real income through `differs_from`, with the note that says why the two must not be mixed.

Only saved files are used, so every computer gives the same output.

## 5.8 Tests, glossary and links

### 5.8.1 Tests

The file `tests/test_ch05_hybrid_search.py` has 17 tests. The first fourteen use small examples or the knowledge graph; the last three read the saved embeddings and fix the results reported in this chapter. Run them with `python -m pytest tests/test_ch05_hybrid_search.py -v`.

| Test | What is checked |
| --- | --- |
| RRF scores passages higher when both rankings agree | [a, b, c] and [b, c, a] give b, a, c |
| RRF counts a passage missing from one ranking | A passage still scores from the other ranking |
| RRF keeps first-met order for equal totals | Ties are broken the same way every time |
| Phrase positions | A phrase is cleaned like the question and found word by word |
| Bracket note dropped | "gross domestic income (BEA)" is matched as "gross domestic income" |
| Only the longer match is used | "net national income" gives NNI only |
| Label with a bracket note is found | Real gross domestic income is recognised |
| The same words never lead to two unrelated concepts | Names with an asterisk are left out; they have their own rule (5.3.1) |
| Two-way relations | `related_to` is followed from either end |
| Query expansion adds full names | "GNI" adds "gross national income"; a question with no concept is unchanged |
| Query expansion adds the name used in another manual | Consumption of fixed capital adds "depreciation" |
| Passages grouped by manual | Net national income: 2008 SNA, 2025 SNA, ESA 2010, definitions first |
| Trail crosses manuals and flags differences | BEA's GDI leads to real GDI through `differs_from` |
| Only the first places are counted | `hits_at` counts only the first `depth` places |
| Counts for first place, the top three and the top ten | The table in 5.6 |
| Questions missed | The question ids in 5.6 |
| GDP and GNI ranking | The two rankings shown in 5.7 |

### 5.8.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Reciprocal rank fusion, traversal and the Python terms are explained where they are first used.

### 5.8.3 Links

- [Cormack, Clarke and Büttcher (2009), "Reciprocal rank fusion outperforms Condorcet and individual rank learning methods", SIGIR 2009 (DOI 10.1145/1571941.1572114)](https://dl.acm.org/doi/10.1145/1571941.1572114)
- [The same paper, free copy from the University of Waterloo](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)
- [Thakur, Reimers, Rücklé, Srivastava and Gurevych (2021), "BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models", NeurIPS 2021 (arXiv 2104.08663)](https://arxiv.org/abs/2104.08663)
- [Bruch, Gai and Ingber (2023), "An Analysis of Fusion Functions for Hybrid Retrieval", ACM Transactions on Information Systems (arXiv 2210.11934)](https://arxiv.org/abs/2210.11934)
- ["An evaluation of Borda count variations using ranked choice voting data", Social Choice and Welfare (2025), on the voting system of Nauru](https://link.springer.com/article/10.1007/s00355-025-01638-2)
- [Manning, Raghavan and Schütze (2008), Introduction to Information Retrieval, chapter 9, on query expansion](https://nlp.stanford.edu/IR-book/html/htmledition/query-expansion-1.html)
- [Python `csv` module](https://docs.python.org/3/library/csv.html)
- [Python `re` module](https://docs.python.org/3/library/re.html)
- [Knowledge graph files on GitHub](https://github.com/lavanito/python-rag-textbook/tree/main/data/knowledge_graph)
- [Chapter 5 code on GitHub](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/ch05_hybrid_search.py)
