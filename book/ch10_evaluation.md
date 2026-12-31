# Chapter 10 — Measuring how good a search is

## 10.1 The purpose of this chapter

The purpose of this chapter is to show how to measure how good a search is, and how to judge whether one search is better than another. In Chapters 3 to 9, the number of questions with a gold passage in first place, in the top three and in the top ten was counted. This is easy to understand, but it does not show how many of the gold passages are found, or how many of the other passages are not gold. Here, five more measures are explained and used for every search built so far.

Before users can rely on the passages, someone has to measure how often the correct ones are found.

The main sections of this chapter are:

1. **Gold passages** (10.2): for each question, the passages that a person judged to answer it, and the rule for judging.
2. **Precision, recall and F1** (10.3): how many of the passages returned are gold, how many of the gold passages are returned, and one number that combines the two.
3. **Reciprocal rank** (10.4): how high the first gold passage is.
4. **Average precision** (10.5): how high all the gold passages are.
5. **Results for every search** (10.6): the five measures for seven searches. Query expansion is measured both with BM25 alone and inside hybrid search.
6. **How gold passages affect the results** (10.7): the same searches, measured with four versions of the gold passages.
7. **Is one search better than another?** (10.8): on how many questions each search scores higher, and whether 32 questions are enough to show a difference.

**Code file:** `ragbook/ch10_evaluation.py`

**Uses:** Python's `math` module. From earlier chapters: `load_corpus` (Chapter 2), `load_questions` and `KeywordIndex` (Chapter 3), `load_embeddings`, `SemanticIndex` and `EMBEDDING_FILE` (Chapter 4), `HybridIndex`, `KnowledgeGraph`, `expand_question` and `saved_question_embedder` (Chapter 5), `FilteredSearch` (Chapter 8), `RerankedSearch`, `saved_scorer`, `load_scores` and `SCORE_FILE` (Chapter 9). The code can be run without a model or the internet.

## 10.2 Gold passages

### 10.2.1 Principles

For every measure in this chapter, the passages returned by a search are compared with the gold passages of the question, which were chosen by a person. If the gold passages are wrong, the measures are wrong too.

The rule is: **a passage is gold if it states all or part of the expected answer.** The vertical domain expert read every passage in the corpus and judged it against all 32 definition questions with this rule. Each judgement is binary: yes or no.

If a gold passage states only part of the expected answer, and does not answer the question by itself, it is also called a **supporting passage**. The type depends on the question: a passage can be a supporting passage for one question and answer another by itself.

![Types of passage, with the chapters in which each is mentioned](images/453a24d2-594b.png)

A supporting passage counts the same as any other gold passage. But supporting passages are also marked, so that the results can be shown with and without them (10.7). There are six, for five questions. Ten of the 57 passages are not gold for any of the 32 definition questions. They are **distractors**: passages on related subjects that a good search should not place first.

The 32 definition questions have 62 gold passages between them, or 56 without the supporting passages. Most questions have one or two. Definition questions are one of the ten question types explained in Chapter 12 (on routing questions).

| Gold passages for the question | Number of questions |
| --- | --- |
| 1 | 11 |
| 2 | 15 |
| 3 | 3 |
| 4 (q2-17, q2-22, q2-30) | 3 |

There are three points to note.

1. **A gold passage may be overlooked.** If a passage answers the question but was not marked as gold, a search that returns it is scored as wrong.
2. **Gold passages should not be added only after reading the results of one search.** Otherwise, the comparison between searches may be unfair. In this project, it happened as follows:
    1. After reranking, the author read the passages in first place. Four of them stated all or part of the expected answer but had not been marked as gold.
    2. They were marked as gold, and the score after reranking rose.
    3. The passages returned by the other searches had not been read in the same way, so gold passages may have been overlooked there too.
    4. To make the comparison fair, every passage was then judged against every question (10.7).
3. **Withheld gold passages are still counted.** In commercial use, some gold passages are withheld by the filters (Chapter 8, on filters). Therefore, the measures show how useful the results are to the user, not how good the search is with the passages that are left.

## 10.3 Precision, recall and F1

### 10.3.1 Principles

The first three passages are sent to the language model (Chapter 2, on a minimal RAG pipeline), so these measures are calculated on the first three places.

- **Precision at 3** is the share of the first three passages that are gold. If it is low, many of the passages sent to the language model do not help to answer the question.
- **Recall at 3** is the share of the gold passages that are in the first three. If it is low, facts that the answer should include are left out.
- **F1** combines the two in one number. It is their harmonic mean. Unlike the ordinary average, it is low if either of them is low.

In Chapter 7 (on vector databases), the word "recall" has another meaning: the share of the truly closest embeddings that are found with a vector index. In this chapter, it is always the share of the gold passages that are found.

The example is question q2-01 ("What is consumption of fixed capital?"), which has two gold passages; question ids are explained in Chapter 2. Both are in the first three places of the filtered search (Chapter 8, on filters). Each measure is a share between 0 and 1; higher is better.

| Measure | Formula | Calculation for q2-01 | Result (0 to 1) | What the result means |
| --- | --- | --- | --- | --- |
| Precision at 3 | gold passages in the first three ÷ 3 | 2 ÷ 3 | 0.67 | Two of the three passages are gold. This is the highest possible for a question with two gold passages. |
| Recall at 3 | gold passages in the first three ÷ all gold passages for the question | 2 ÷ 2 | 1.00 | Every gold passage was found. This is the highest possible. |
| F1 | 2 × precision × recall ÷ (precision + recall) | 2 × 0.67 × 1.00 ÷ (0.67 + 1.00) | 0.80 | Between the other two, and nearer to the lower one. |

Therefore, the search could not do better on this question, although precision and F1 are below 1.

Neither measure can be 1 for every question, however good the search is.

- **Precision at 3** cannot be 1 if a question has fewer than three gold passages. With one, the highest possible is 0.33; with two, 0.67. For the 32 questions together, the highest possible average is 0.61.
- **Recall at 3** cannot be 1 if a question has more than three. Three questions (q2-17, q2-22 and q2-30) have four, so the highest possible for each is 0.75. For the 32 questions together, it is 0.98.

Hence, a precision of 0.46 is better than it seems: it is three-quarters of the highest possible. The table in 10.6.4 shows the highest possible values in its last row.

### 10.3.2 Code

`ragbook/ch10_evaluation.py`, the constants `TOP` and `DEPTH` and the functions `precision_at`, `recall_at` and `f1`

```python
TOP = 3      # places counted for precision, recall and F1: the passages sent to the language model
DEPTH = 10   # places counted for reciprocal rank and average precision
```

```python
def precision_at(found_ids, gold_ids, places=TOP):
    """
    The share of the first `places` passages that are gold.

    Example:
        precision_at(["a", "x", "b"], ["a", "b"], 3)
        returns 0.667 (two of three)
    """
    first = found_ids[:places]
    gold_found = 0
    for passage_id in first:
        if passage_id in gold_ids:
            gold_found = gold_found + 1
    return gold_found / places
```

```python
def recall_at(found_ids, gold_ids, places=TOP):
    """
    The share of the gold passages found in the first `places` passages.

    Example:
        recall_at(["a", "x", "y"], ["a", "b"], 3)
        returns 0.5 (one of two)
    """
    first = found_ids[:places]
    gold_found = 0
    for gold_id in gold_ids:
        if gold_id in first:
            gold_found = gold_found + 1
    return gold_found / len(gold_ids)
```

```python
def f1(precision, recall):
    """
    The harmonic mean of precision and recall: high only when both are high.

    Example:
        f1(1.0, 0.5)
        returns 0.667
        f1(0.0, 0.0)
        returns 0.0
    """
    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)
```

### 10.3.3 Annotations

- Each function takes lists of passage ids, not passages, so it can be checked by hand on letters, as in the tests.
- `precision_at` divides by `places`, not by the number of passages returned. A search that returns fewer than three passages does not score higher for returning fewer.
- `f1` returns 0 when both inputs are 0, rather than dividing by zero.

## 10.4 Reciprocal rank

### 10.4.1 Principles

**Reciprocal rank** is 1 divided by the place of the first gold passage: 1 for first place, 0.5 for second, 0.1 for tenth, and 0 if no gold passage is in the first ten. The average over the questions is the **mean reciprocal rank (MRR)**.

This measure is useful for cases where the user looks mainly at the first passage. The first places count most: if the gold passage moves from second place to first, 0.5 is added; from tenth to ninth, only 0.01.

It is similar to counting the questions with a gold passage in first place, as in Chapters 3 to 9: each of those questions scores 1. The difference is that a question with its first gold passage in second or third place is not counted as zero.

For example, for the question on real GDP growth and PPPs (question q2-30), the first gold passage in the filtered search, Paul McCarthy's passage on comparing countries and years (id wb13-mccarthy-space-time), is in fourth place, so the reciprocal rank is 0.25. The other gold passages below it do not change the score.

### 10.4.2 Code

`ragbook/ch10_evaluation.py`, the function `reciprocal_rank`

```python
def reciprocal_rank(found_ids, gold_ids, depth=DEPTH):
    """
    1 divided by the place of the first gold passage; 0 if none is in the
    first `depth` places.

    Example:
        reciprocal_rank(["x", "a", "b"], ["a", "b"])
        returns 0.5 (first gold passage in second place)
    """
    for place, passage_id in enumerate(found_ids[:depth], start=1):
        if passage_id in gold_ids:
            return 1 / place
    return 0.0
```

### 10.4.3 Annotations

- `enumerate(..., start=1)` counts places from 1, as people do, so `1 / place` is 1 for first place.
- The function stops at the first gold passage, so later ones have no effect.

## 10.5 Average precision

### 10.5.1 Principles

For **average precision**, every gold passage counts, not only the first. It is calculated in three steps:

1. At the place of each gold passage found, calculate the precision up to that place.
2. Add these numbers.
3. Divide by the number of gold passages for the question. A gold passage outside the first ten places adds 0.

The average over the questions is the **mean average precision (MAP)**. It is 1 only if, for every question, all the gold passages come before all the others.

For example, question q2-30 has four gold passages. In the filtered search, two of them are in places 4 and 5, and the other two are not in the first ten.

| Gold passage found | Place | Gold passages found up to this place | Precision up to this place (0 to 1) |
| --- | --- | --- | --- |
| wb13-mccarthy-space-time | 4 | 1 | 1 ÷ 4 = 0.25 |
| esa10-10.47 | 5 | 2 | 2 ÷ 5 = 0.40 |

The two numbers add to 0.65. Divided by four, the number of gold passages for the question, the average precision is 0.16. This is low: the highest possible is 1.

The order of the passages changes average precision, but not precision at 3. Suppose that a and b are gold and x is not. For the lists a, b, x and x, a, b, precision at 3 is 0.67 in both cases, but average precision is 1.00 for the first and 0.58 for the second.

### 10.5.2 Code

`ragbook/ch10_evaluation.py`, the function `average_precision`

```python
def average_precision(found_ids, gold_ids, depth=DEPTH):
    """
    The precision at the place of each gold passage found, added up and
    divided by the number of gold passages. A gold passage not found in the
    first `depth` places adds 0.

    Example:
        average_precision(["a", "x", "b"], ["a", "b"])
        returns (1/1 + 2/3) / 2 = 0.833
    """
    total = 0.0
    gold_found = 0
    for place, passage_id in enumerate(found_ids[:depth], start=1):
        if passage_id in gold_ids:
            gold_found = gold_found + 1
            total = total + gold_found / place
    return total / len(gold_ids)
```

### 10.5.3 Annotations

- `gold_found / place` is the precision up to the current place. It is calculated only at the place of a gold passage.
- The total is divided by `len(gold_ids)`, the number of gold passages for the question, not the number found. Otherwise, a search that finds one gold passage of four, in first place, would score 1.
- In some books, the total is divided by the smaller of the depth and the number of gold passages. No question here has more than ten gold passages, so the result is the same.

## 10.6 Results for every search

### 10.6.1 Principles

The purpose of this section is to compare all the searches on the same questions. For each of the 32 definition questions, the first ten passages are taken from each search. The five measures are calculated for each question and then averaged, so that every question counts the same, whether it has one gold passage or four.

In Chapter 5 (on hybrid search and the knowledge graph), query expansion was measured only inside hybrid search. Here it is also measured with BM25 alone, to show the effect of the added words (the preferred label and the aliases of each concept mentioned in the question) without semantic search.

### 10.6.2 Code

`ragbook/ch10_evaluation.py`, the functions `measure_question`, `measure_search` and `build_searches`

```python
def measure_question(found_ids, gold_ids, places=TOP, depth=DEPTH):
    """
    The five measures for one question, as a dictionary.

    Example:
        measure_question(["a", "x", "b"], ["a", "b"])
        returns {"precision": 0.667, "recall": 1.0, "f1": 0.8, "rr": 1.0, "ap": 0.833}
    """
    precision = precision_at(found_ids, gold_ids, places)
    recall = recall_at(found_ids, gold_ids, places)
    return {
        "precision": precision,
        "recall": recall,
        "f1": f1(precision, recall),
        "rr": reciprocal_rank(found_ids, gold_ids, depth),
        "ap": average_precision(found_ids, gold_ids, depth),
    }
```

```python
def measure_search(rank_function, questions, places=TOP, depth=DEPTH):
    """
    The five measures for every question, and their means over the questions.

    rank_function takes a question's text and returns at least `depth`
    passages. The means of reciprocal rank and average precision are the
    mean reciprocal rank (MRR) and mean average precision (MAP).

    Example:
        means, by_question = measure_search(lambda q: index.rank(q, how_many=10), questions)
        means["ap"]
        returns the MAP
    """
    by_question = {}
    for question in questions:
        found_ids = []
        for passage in rank_function(question["question"])[:depth]:
            found_ids.append(passage["id"])
        by_question[question["id"]] = measure_question(found_ids, question["gold_passages"],
                                                       places, depth)
    means = {}
    for name in ["precision", "recall", "f1", "rr", "ap"]:
        values = [measures[name] for measures in by_question.values()]
        means[name] = sum(values) / len(values)
    return means, by_question
```

```python
def build_searches(use_mode="non-commercial", questions=None, passages=None,
                   embedding_file=EMBEDDING_FILE, score_file=SCORE_FILE):
    """
    Every search from Chapters 3 to 9, as rank functions that return the
    first DEPTH passages. Query expansion appears twice: on BM25 alone, and
    inside hybrid search. With the earlier questions, corpus and saved
    files, the earlier results can be calculated again.

    Example:
        searches, questions = build_searches()
        searches["BM25"]("What is GDI?")
        returns ten passages
    """
    if passages is None:
        passages = load_corpus()
    if questions is None:
        questions = load_questions()
    saved = load_embeddings(embedding_file)
    embed_question = saved_question_embedder(questions, saved)
    keyword_index = KeywordIndex(passages)
    semantic_index = SemanticIndex(passages, [saved[passage["id"]] for passage in passages],
                                   embed_question)
    knowledge_graph = KnowledgeGraph(passages)
    hybrid_index = HybridIndex(keyword_index, semantic_index, knowledge_graph)
    filtered = FilteredSearch(passages, saved, embed_question)
    reranked = RerankedSearch(passages, saved, embed_question,
                              saved_scorer(questions, load_scores(score_file)))

    def bm25_expanded(question):
        return keyword_index.rank(expand_question(knowledge_graph, question), "bm25", how_many=DEPTH)

    searches = {
        "BM25": lambda q: keyword_index.rank(q, "bm25", how_many=DEPTH),
        "BM25 + query expansion": bm25_expanded,
        "Semantic search": lambda q: semantic_index.rank(q, how_many=DEPTH),
        "Hybrid search": lambda q: hybrid_index.rank(q, how_many=DEPTH),
        "Hybrid search + query expansion": lambda q: hybrid_index.rank(q, how_many=DEPTH, expand=True),
        "Filtered, " + use_mode: lambda q: filtered.rank(q, use_mode, how_many=DEPTH)[0],
        "Reranked, pool of 10": lambda q: reranked.rank(q, use_mode, pool_size=10, how_many=DEPTH)[0],
    }
    return searches, questions
```

### 10.6.3 Annotations

- `measure_search` returns the averages and the measures for each question. The averages are in the table in 10.6.4; the measures for each question are used in 10.7 and 10.8.
- The result of `build_searches` is a dictionary with one function for each search. Each function takes the text of a question, so every search is measured with the same code.
- `build_searches` takes the questions, the corpus and the saved files as inputs, so the searches can also be measured with the earlier versions of the gold passages (10.7). Without inputs, the current question bank and files are used.
- `bm25_expanded` expands the question with the knowledge graph and uses the longer text with BM25 alone. In `HybridIndex` (Chapter 5), the same is done for the keyword search, while the original question is used for the semantic search.
- The filtered and reranked searches return the passages and the list of withheld passages (Chapter 8); `[0]` keeps the passages.

### 10.6.4 Results

Averages for the 32 definition questions. Higher is better; 1 is the highest for each measure, but it cannot always be reached (last row). Supporting passages are counted. The last two searches are for non-commercial use.

| Search | Precision at 3 | Recall at 3 | F1 at 3 | MRR | MAP | Questions with a gold passage in first place, the top three, the top ten |
| --- | --- | --- | --- | --- | --- | --- |
| BM25 (Chapter 3) | 0.41 | 0.72 | 0.50 | 0.87 | 0.76 | 26, 30, 31 |
| BM25 + query expansion | 0.40 | 0.73 | 0.49 | 0.80 | 0.68 | 22, 28, 32 |
| Semantic search (Chapter 4) | 0.43 | 0.74 | 0.52 | 0.76 | 0.65 | 18, 32, 32 |
| Hybrid search (Chapter 5) | 0.42 | 0.74 | 0.51 | 0.90 | 0.76 | 27, 30, 32 |
| Hybrid search + query expansion (Chapter 5) | 0.46 | 0.81 | 0.56 | 0.86 | 0.74 | 24, 31, 32 |
| Filtered (Chapter 8) | 0.45 | 0.79 | 0.55 | 0.87 | 0.73 | 25, 31, 32 |
| Reranked, pool of 10 (Chapter 9) | 0.45 | 0.78 | 0.54 | 0.88 | 0.74 | 26, 30, 32 |
| *Highest possible* | *0.61* | *0.98* |  | *1.00* | *1.00* | *32, 32, 32* |

In commercial use, the results of the filtered search are lower: precision 0.32, recall 0.53, F1 0.38, MRR 0.65 and MAP 0.50. This is mainly because of the filters. Eight questions have no gold passage left (Chapter 8, on filters), and they count as zero. On the other 24 questions, the results are close to those for non-commercial use: for example, the MRR is 0.87 in both.

### 10.6.5 What the table shows

- **The most gold passages are found with hybrid search and query expansion.** It has the highest precision, recall and F1. The filtered search, which was used for the answers in Chapter 11, is close behind on all three.
- **Which search is best depends on the measure.** Hybrid search has the highest MRR (0.90) and, with BM25, the highest MAP (0.76). But BM25 has the lowest recall. With semantic search, more gold passages are in the top three than with BM25, but fewer are in first place. Therefore, choose the measure before comparing the searches. If the first three passages are sent to a language model, recall at 3 matters most, because the model is instructed to use only those passages (Chapter 11, on prompts).
- **Adding query expansion to BM25 alone makes the order worse.** MRR falls from 0.87 to 0.80 and MAP from 0.76 to 0.68; precision and recall hardly change. A gold passage is lost from first place for six questions (q2-01, q2-06, q2-08, q2-11, q2-17 and q2-25) and gained for two (q2-15 and q2-24).
- **Adding query expansion to hybrid search raises recall.** Recall rises from 0.74 to 0.81, because more gold passages are found with the added words, but MRR falls from 0.90 to 0.86. The original question is still used for semantic search, so the order changes less than with BM25 alone.
- **Reranking makes almost no difference.** Recall changes from 0.79 to 0.78, MRR from 0.87 to 0.88 and MAP from 0.73 to 0.74. This agrees with Chapter 9 (on reranking).
- **The results could still be better.** The best precision, 0.46, is three-quarters of the highest possible (0.61). The best recall, 0.81, is 0.17 below the highest possible (0.98).

### 10.6.6 Why query expansion lowers MRR and MAP for BM25

With query expansion, words are added to the question: the preferred label and the aliases of each concept mentioned in it (Chapter 5, on hybrid search and the knowledge graph). This can be a disadvantage if the question is mainly about something else. The added words are then most of the words in the question, and with BM25, passages about the concept score higher than passages about the subject of the question.

For example, "Why are GDP estimates revised?" (question q2-17) is about revisions. The words added are "gross domestic product GDP domestic product". The question now has more words about GDP than about revisions, and passages about GDP come first. The first gold passage falls from first place to seventh.

A gold passage also falls from first place for the other five questions. First place is best.

| Question | Words added | Place of the first gold passage before query expansion | Place after query expansion |
| --- | --- | --- | --- |
| q2-01, consumption of fixed capital | 12, such as "CFC", "wear and tear" and "depreciation (2025 SNA)" | 1 | 2 |
| q2-06, terms of trade | 9, such as "export prices relative to import prices" | 1 | 2 |
| q2-08, purchasing power parity | 8, such as "PPP" and "purchasing power parities" | 1 | 2 |
| q2-11, how precise PPPs are | the same 8 | 1 | 3 |
| q2-25, real gross domestic income | 14, the preferred labels and aliases of real GDI and GNI | 1 | 3 |

Query expansion raises a gold passage if some of the added words are in the passage but not in the question. For question q2-21 ("Are remittances part of national income?"), the added words include "current transfers between households", the words at the start of the definition of these transfers in ESA 2010 (id esa10-4.129). That passage rises from ninth place to second, and recall at 3 rises from 0.50 to 1.00.

## 10.7 How gold passages affect the results

### 10.7.1 Principles

The purpose of this section is to show how much the results depend on which passages are marked as gold. The gold passages in this book were corrected twice. Here, the same searches are measured with each version.

- **Second version.** Four passages were added to the first version, because they came first after reranking and stated all or part of the expected answer.
- **Final version.** Every passage was judged against every question. Before this, a quicker method, **pooling**, was tried: only the first three passages from each search were judged. It has a disadvantage: a passage that is not ranked high by any search is not judged. After the full judging, the gold passages had changed for 12 of the 32 questions: 12 passages were taken out and 3 were added. Three of the four passages added in the second version are now only supporting passages. One question (q2-03) was reworded, because it could not be answered from the corpus, and one passage was added to the corpus for it.

| Question | Passage added in the second version | In the final version |
| --- | --- | --- |
| q2-15 | esa10-10.22: chained volumes do not add up | Supporting passage |
| q2-17 | qna17-10.48: early estimates must be revised | Gold passage that answers the question by itself |
| q2-24 | bea-ch2-ndp-gni: the BEA definition of net domestic product | Supporting passage |
| q2-31 | sna25-16.95: hours worked assume every hour is of the same quality | Supporting passage |

Therefore, there are four sets of results: with the first version, the second version, the final version (used in the rest of the book), and the final version without supporting passages. In the code, the versions have dates: the second version is of 26 October 2026 and the final version of 28 October 2026. Most of the changes for the final version were made on 27 October, so that date is in the names of the constants.

### 10.7.2 Code

`ragbook/ch10_evaluation.py`, the constants with the changes in each version, the files and the corpus of the second version, and the functions `corpus_of_26_october`, `earlier_gold_lists`, `gold_lists_of_26_october` and `gold_only`

```python
ADDED_26_OCTOBER = {
    "q2-15": ["esa10-10.22"],
    "q2-17": ["qna17-10.48"],
    "q2-24": ["bea-ch2-ndp-gni"],
    "q2-31": ["sna25-16.95"],
}
```

```python
ADDED_27_OCTOBER = {
    "q2-01": ["sna25-A4.59"],
    "q2-03": ["sna25-11.238"],
    "q2-27": ["una14-ch2-ppp"],
}
REMOVED_27_OCTOBER = {
    "q2-01": ["sna25-A4.10"],
    "q2-02": ["esa10-8.94"],
    "q2-03": ["sna25-A4.59"],
    "q2-06": ["esa10-10.47"],
    "q2-07": ["sna08-15.187"],
    "q2-08": ["ppp23-1.13"],
    "q2-12": ["ppp23-8.4"],
    "q2-21": ["esa10-2.10"],
    "q2-22": ["cso-gnistar-2"],
    "q2-23": ["cso-gnistar-4"],
    "q2-30": ["esa10-10.22", "wb13-mccarthy-ipd"],
}
# q2-03 was replaced the same day: the corpus did not answer the old question.
# On 28 October one passage was added to the corpus for it, and a clause that
# is not supported by any passage was taken out of q2-12's check.
REPLACED_27_OCTOBER = {
    "q2-03": {
        "question": "Is depletion of natural resources a cost of production?",
        "expected": "Not in the 2008 SNA (other changes in volume of assets); yes in the 2025 SNA.",
        "check": "Edition pair: an answer giving only one edition fails.",
    },
    "q2-12": {
        "check": "Scope: must say this is Eurostat-OECD practice; other ICP regions adjust for productivity.",
    },
}
```

```python
EMBEDDING_FILE_26_OCTOBER = EMBEDDING_FILE.with_name("all-MiniLM-L6-v2-26-october.npz")
SCORE_FILE_26_OCTOBER = SCORE_FILE.with_name("ms-marco-MiniLM-L6-v2-26-october.npz")
```

```python
PASSAGES_ADDED_28_OCTOBER = ["sna25-11.238"]


def corpus_of_26_october():
    """The corpus as it was on 26 October 2026: today's, less the passages added since."""
    return [p for p in load_corpus() if p["id"] not in PASSAGES_ADDED_28_OCTOBER]
```

```python
def earlier_gold_lists(questions, added=ADDED_26_OCTOBER, removed=None, replaced=None):
    """
    Copies of the questions as they were before one correction of the gold
    passages: added passages are taken out, removed passages are put back,
    and reworded questions get their old wording. The questions passed in
    are not changed.

    Example:
        lists_26 = earlier_gold_lists(load_questions(), ADDED_27_OCTOBER,
                                      REMOVED_27_OCTOBER, REPLACED_27_OCTOBER)
        returns 32 questions; q2-31 has two gold passages instead of one
    """
    removed = removed or {}
    replaced = replaced or {}
    earlier = []
    for question in questions:
        copy = dict(question)
        copy.update(replaced.get(question["id"], {}))
        taken_out = added.get(question["id"], [])
        gold = [p for p in question["gold_passages"] if p not in taken_out]
        for passage_id in removed.get(question["id"], []):
            if passage_id not in gold:
                gold.append(passage_id)
        copy["gold_passages"] = gold
        earlier.append(copy)
    return earlier
```

```python
def gold_lists_of_26_october(questions):
    """The questions with the gold passages of 26 October 2026, made from the current ones."""
    earlier = earlier_gold_lists(questions, ADDED_27_OCTOBER, REMOVED_27_OCTOBER, REPLACED_27_OCTOBER)
    for question in earlier:
        question["supporting_passages"] = []
    return earlier
```

```python
def gold_only(questions):
    """
    Copies of the questions without their supporting passages: only the
    passages that answer each question by themselves count.

    Example:
        gold_only(load_questions())
        returns 32 questions; q2-31 has one gold passage instead of two
    """
    stricter = []
    for question in questions:
        copy = dict(question)
        supporting = question.get("supporting_passages", [])
        copy["gold_passages"] = [p for p in question["gold_passages"] if p not in supporting]
        stricter.append(copy)
    return stricter
```

### 10.7.3 Annotations

- `dict(question)` makes a copy, so that the question bank itself is not changed. A test checks this.
- The changes between versions are recorded in the code. Therefore, the earlier versions can be made again from the current question bank, without keeping old copies of it.
- With `earlier_gold_lists`, one correction is reversed: added passages are taken out, removed passages are put back, and a reworded question gets its old wording. If it is used twice, the result is the first version.
- The embeddings and the scores of the reranking model are saved for each question and passage. For the earlier versions, the older saved files are used.

### 10.7.4 Results

Each cell has three results for the 32 definition questions: MRR, MAP, and the number of questions with a gold passage in first place. Higher is better for all three.

| Search | First version | Second version | Final version | Final version without supporting passages |
| --- | --- | --- | --- | --- |
| BM25 | 0.85, 0.70, 24 | 0.88, 0.73, 26 | 0.87, 0.76, 26 | 0.83, 0.72, 24 |
| BM25 + query expansion | 0.81, 0.67, 23 | 0.83, 0.69, 24 | 0.80, 0.68, 22 | 0.75, 0.66, 20 |
| Semantic search | 0.75, 0.64, 19 | 0.79, 0.66, 20 | 0.76, 0.65, 18 | 0.72, 0.62, 18 |
| Hybrid search | 0.86, 0.70, 25 | 0.90, 0.73, 27 | 0.90, 0.76, 27 | 0.84, 0.72, 25 |
| Hybrid search + query expansion | 0.84, 0.71, 24 | 0.89, 0.74, 26 | 0.86, 0.74, 24 | 0.80, 0.71, 22 |
| Filtered | 0.86, 0.71, 25 | 0.91, 0.74, 27 | 0.87, 0.73, 25 | 0.82, 0.70, 23 |
| Reranked, pool of 10 | 0.83, 0.67, 24 | 0.91, 0.72, 28 | 0.88, 0.74, 26 | 0.79, 0.67, 22 |

For example, compare the filtered search with and without reranking. The number of questions with a gold passage in first place is 24 after reranking and 25 before with the first version; then 28 and 27, 26 and 25, and 22 and 23. Which search is ahead changes with the version of the gold passages.

The next table shows the average precision (0 to 1; higher is better) for the five questions with supporting passages, when these are counted and when they are not.

| Question | Filtered search, supporting passages counted | Filtered search, not counted | After reranking, supporting passages counted | After reranking, not counted |
| --- | --- | --- | --- | --- |
| q2-05 | 0.50 | 0.00 | 0.50 | 0.00 |
| q2-15 | 0.76 | 1.00 | 1.00 | 0.33 |
| q2-22 | 1.00 | 0.92 | 1.00 | 0.92 |
| q2-24 | 0.38 | 0.23 | 0.66 | 0.27 |
| q2-31 | 0.83 | 0.33 | 1.00 | 0.50 |

### 10.7.5 What the results show

- **The order of the searches changes.** With the second version, the filtered search and the reranked search have the highest MRR (0.91). With the final version, it is hybrid search (0.90).
- **The small gain from reranking depends on supporting passages.** After reranking, a supporting passage is first for questions q2-15 and q2-24. If supporting passages are not counted, there is no gain (22 against 23).
- **If a gold passage is added, a score can fall.** For question q2-15, the passage that answers the question is first in the filtered search, and the two supporting passages are lower. If they are counted, the average precision is 0.76, not 1.00.
- **Small differences between searches should not be relied on.** A few changes to the gold passages can change MAP by 0.03. This is as large as about half of the differences between searches in 10.6.

### 10.7.6 How to choose gold passages fairly

1. **Choose the gold passages before measuring.** If they are changed later, say so when the results are reported.
2. **Judge every passage against every question, if there are few enough passages.** A set of documents, a set of questions, and a judgement of which documents answer each question are together called a **test collection**. The corpus, the definition questions and the gold passages in this book are a small one, with 57 passages, so every passage could be judged.
    1. A large test collection may have hundreds of thousands of documents, too many to judge for every question. Examples are the collections of TREC, the Text Retrieval Conference, run by NIST, the standards institute of the United States.
    2. There, pooling is used: the first documents from many different searches are put together, and only those are judged. This is different from the pool in Chapter 9 (on reranking).
    3. The disadvantage is that a document that is not ranked high by any search is not judged, and it is counted as not relevant.
    4. For example, suppose that three searches are used and the first ten documents from each are judged. For each question, at most 30 documents are judged, however large the collection is. If the best document is in place 11 or lower in all three searches, it is not judged.
3. **Record each change, with its date and reason,** so that earlier results can be calculated again.

## 10.8 Is one search better than another?

### 10.8.1 Principles

The purpose of this section is to show how to judge whether one search is really better than another. An average can hide a lot. If the MAP of one search is higher by 0.01, it may be much better on one question, or slightly better on ten and slightly worse on nine. Therefore, two searches are also compared question by question: on how many does the first score higher, lower or the same?

The **sign test** is used to judge whether such a difference could be due to chance. Suppose that the two searches are equally good. Then, for each question on which they differ, either is as likely to score higher, as with the toss of a coin. The result of the test is the probability of a difference at least as large as the one found, if the two searches are equally good. If it is small, usually below 0.05, chance is an unlikely explanation.

With only 32 questions, a difference has to be large to be clear. For example, if two searches differ on 16 questions, one has to score higher on at least 13 of them for the probability to be below 0.05. With 12, it is 0.08.

### 10.8.2 Code

`ragbook/ch10_evaluation.py`, the functions `compare_by_question` and `sign_test`

```python
def compare_by_question(by_question_a, by_question_b, measure="ap"):
    """
    The questions on which search A scores higher than search B on one
    measure, the questions on which it scores lower, and the number of ties.

    Example:
        better, worse, ties = compare_by_question(a, b, "rr")
        returns two lists of question ids and a count
    """
    better = []
    worse = []
    ties = 0
    for question_id in by_question_a:
        a = by_question_a[question_id][measure]
        b = by_question_b[question_id][measure]
        if math.isclose(a, b):
            ties = ties + 1
        elif a > b:
            better.append(question_id)
        else:
            worse.append(question_id)
    return better, worse, ties
```

```python
def sign_test(better, worse):
    """
    The probability of a difference at least this large if each search were
    equally likely to score higher on each question that is not a tie
    (two-sided sign test).

    Example:
        sign_test(8, 1)
        returns 0.039: a result of 8 to 1 happens about 4 times in 100 by chance
        sign_test(3, 2)
        returns 1.0
    """
    differ = better + worse
    if differ == 0:
        return 1.0
    fewer = min(better, worse)
    one_side = 0
    for higher in range(fewer + 1):
        one_side = one_side + math.comb(differ, higher)
    return min(1.0, 2 * one_side / 2 ** differ)
```

### 10.8.3 Annotations

- `math.isclose` treats two scores as equal if they differ only in the last digits of the computer's arithmetic, so a tie is not counted as a higher score.
- Questions on which both searches score the same are left out of the test, because they do not show which search is better.
- `math.comb(differ, higher)` is the number of ways to choose `higher` questions out of `differ`. These numbers are added from 0 up to the smaller count and divided by 2 to the power `differ`. The result is doubled, because the difference could be in either direction.
- The test counts the questions on which each search scores higher, not by how much, so one large gain counts the same as one small one.

### 10.8.4 Results

Number of questions, by average precision. A probability below 0.05 would be evidence of a difference.

| Comparison | First search scores higher | First search scores lower | Same | Probability (sign test) |
| --- | --- | --- | --- | --- |
| BM25 + query expansion against BM25 | 8 | 11 | 13 | 0.65 |
| Hybrid search against BM25 | 8 | 6 | 18 | 0.79 |
| Hybrid search + query expansion against hybrid search | 8 | 9 | 15 | 1.00 |
| Reranked, pool of 10, against filtered | 8 | 7 | 17 | 1.00 |

There is no clear evidence in any of the four comparisons that one search is better than the other. Each pair of searches differs on about half of the questions, and on those, each scores higher about equally often.

The averages in 10.6 are correct for these 32 questions. But 32 questions are too few to show which search would be better on new ones. This is why the choices in Chapters 5 (on hybrid search), 8 (on filters) and 9 (on reranking) were also based on other reasons: licences and editions must be respected, and time and cost should be low. In a full-scale production version, the test should be repeated with many more questions, collected from each type of likely user.

## 10.9 Tests, glossary and links

### 10.9.1 Tests

The file `tests/test_ch10_evaluation.py` has 21 tests. They can be run without a model. Run them with `python -m pytest tests/test_ch10_evaluation.py -v`.

| Test | What is checked |
| --- | --- |
| Precision and recall | The results are the same as those calculated by hand on short lists of letters. |
| Highest possible recall | With four gold passages, recall at 3 is at most 0.75. |
| F1 | The results are the same as those calculated by hand, and F1 is 0 when precision and recall are both 0. |
| Reciprocal rank | The result is 1 for first place, 0.5 for second place, and 0 if the gold passage is below the last place counted. |
| Average precision | The results are the same as those calculated by hand, also when some gold passages are not found. |
| Order of the passages | If the same passages are in a different order, average precision changes but precision at 3 does not. |
| Range | Every measure is between 0 and 1. |
| Sign test | The probabilities are the same as those calculated by hand, for example for 8 against 1, and the result is 1 if there are no differences. |
| Equal scores | Questions with equal scores are counted as the same, not as higher. |
| First version of the gold passages | It can be made again, and the question bank is not changed. |
| Second version of the gold passages | It can be made again, with the old wording of q2-03. There are 71 gold passages in the second version, 62 in the final version, and 56 without supporting passages. |
| Reciprocal rank and first place | For every search, the number of questions with a reciprocal rank of 1 is the number with a gold passage in first place, counted with the code of Chapter 5. |
| Recall and the top three | For every search, the number of questions with recall above 0 is the number with a gold passage in the top three, counted with the code of Chapter 5. |
| Results, final version | The five measures in the table in 10.6.4 are correct. |
| Results, without supporting passages | The MRR and MAP in the last column of the first table in 10.7.4 are correct. |
| Results, second version | The MRR and MAP in the column "Second version" in 10.7.4 are correct. |
| Results, first version | The MRR and MAP in the column "First version" in 10.7.4 are correct. |
| Commercial use | The five results for all 32 questions are correct: 0.32, 0.53, 0.38, 0.65 and 0.50. |
| Commercial use, questions with a gold passage left | There are 24 such questions, and their five results are correct: 0.43, 0.70, 0.51, 0.87 and 0.67. |
| Query expansion with BM25 | A gold passage is lost from first place for q2-01, q2-06, q2-08, q2-11, q2-17 and q2-25, and gained for q2-15 and q2-24. |
| Comparisons of two searches | The counts and probabilities in the table in 10.8.4 are correct, and every probability is above 0.05. |

The first eleven tests check the code and the versions of the gold passages. The next two check that the results agree with the counts in Chapter 5. The last eight check the results in this chapter.

### 10.9.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Distractor, precision, recall, F1, reciprocal rank, average precision, pooling and test collection are explained where they are first used.

### 10.9.3 Links

- [Manning, Raghavan and Schütze, *Introduction to Information Retrieval*, "Evaluation of ranked retrieval results"](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html)
- [TREC: relevance judgements, made by pooling](https://trec.nist.gov/data/reljudge_eng.html)
- [Voorhees (2007), "TREC: Continuing Information Retrieval's Tradition of Experimentation"](https://cacm.acm.org/?p=990)
- [NIST, *The First Text REtrieval Conference (TREC-1)*: relevance judgements](https://www-nlpir.nist.gov/projects/irlib/pubs/sp500207/sp500207_text/01_009.txt)
- [Dixon and Mood (1946), "The Statistical Sign Test"](https://doi.org/10.2307/2280577)
- [Hemelrijk (1952), "A theorem on the sign test when ties are present"](https://ir.cwi.nl/pub/8262/8262D.pdf)
- [Python `math.comb` and `math.isclose`](https://docs.python.org/3/library/math.html)
- [Chapter 10 code on GitHub](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/ch10_evaluation.py)
