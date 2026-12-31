# Chapter 9 — Reranking

## 9.1 The purpose of this chapter

The purpose of this chapter is to show how the results of a search can be put in a better order, and how to test whether this is worth the extra time and cost. This is done with **reranking**. First, all the passages are ranked with a quick search, here the filtered hybrid search of Chapter 8 (on filters). Then the best few, called the **pool**, are sorted again with a slower and more careful **reranking model**. On the 32 definition questions, no clear improvement was found.

The order matters, because the first passages become the sources of the answer. This chapter also shows how to test whether a method is worth its cost.

The main sections of this chapter are:

1. **Two stages** (9.2): why a quick search and a slower reranking model are combined, and why a passage outside the pool cannot be found.
2. **The cross-encoder** (9.3): the type of reranking model used here. The question and one passage are its input, as one text, and one score is its output.
3. **Saving the scores** (9.4): every pair of definition question and passage is scored once, on the author's laptop, and the scores are saved. The rest of the chapter and the tests use the saved file.
4. **Reranking the pool** (9.5): the pool is sorted by score. Passages with equal scores stay in the order of the first search.
5. **Results** (9.6): for how many of the 32 definition questions a gold passage is in first place, in the top three and in the top ten, before and after reranking, with pools of 5, 10 and 20 passages.
6. **Time and cost** (9.7): how long reranking takes for each question, on the author's laptop, and how it is paid for in a full-scale production version (see also Chapter 17).
7. **Late interaction** (9.8): ColBERT, a design between the embedding model of Chapter 4 (on semantic search) and the cross-encoder. It is described but not built.

**Code file:** `ragbook/ch09_reranking.py`

**Uses:** sentence-transformers 6.1.0 (Chapter 4) and its `CrossEncoder` class; Python's `sys` and `time` modules. From earlier chapters: `load_corpus` (Chapter 2), `load_questions` (Chapter 3), `load_embeddings` (Chapter 4), `hits_at` and `saved_question_embedder` (Chapter 5), `FilteredSearch` (Chapter 8).

## 9.2 Two stages: a quick search, then reranking

### 9.2.1 Principles

With the embedding model of Chapter 4 (on semantic search), the question and each passage are turned into embeddings **separately**. The embeddings of the passages are made once and saved, so for each search one new embedding is compared with 57 saved ones. This is quick. But the question and the passage are not in the same input. Therefore, a passage with the same words as the question, but with a different meaning, can have as high a score as a passage that answers it.

An embedding is a summary: 384 numbers for the whole passage, calculated before the question is known (Chapter 4). A detail that is important for one question may be lost in it. With a **cross-encoder**, the question and one passage are one input, so each word of the question can be compared with each word of the passage, in its context. The output is one number: an estimate of how relevant the passage is to that question.

For example, for "Is net domestic product a better measure than GDP?" (question q2-24; ids are explained in Chapter 2), two passages have almost the same similarity to the question when embeddings are compared (0.61): the BEA definition of net domestic product, and an ESA 2010 passage on the terms of trade, in which net domestic product is not mentioned. With the cross-encoder, their scores are far apart: 7.16 and −1.37.

The disadvantage is time. No score can be calculated before the question is asked. If every passage were scored, the time would grow with the number of passages: with a million passages, the reranking model would have to score a million pairs for each question.

The two are combined:

1. **First stage:** all the passages that are kept by the filters are ranked with the hybrid search of Chapter 8, and the best few are the **pool**.
2. **Second stage:** each passage in the pool is scored with the cross-encoder, and the pool is sorted by that score.

Reranking changes only the order of the pool. If a gold passage is not in the pool, it cannot be found. Therefore, the number of questions with a gold passage in the pool is the highest result that is possible after reranking (the **ceiling**). With a larger pool, the ceiling may be higher, but more time is taken (9.7). A passage that is withheld by the filters is not in the pool, so it cannot be returned.

## 9.3 The cross-encoder

### 9.3.1 Principles

The reranking model is `cross-encoder/ms-marco-MiniLM-L6-v2`:

| Property | Value |
| --- | --- |
| Size | About 23 million parameters (all-MiniLM-L6-v2 in Chapter 4 has about the same) |
| Input limit | 512 word pieces for the question and passage together. The longest passage in the corpus has 180 words, which is 228 word pieces, so no passage is cut off. |
| Output | One number per pair; larger means more relevant |
| Trained on | MS MARCO, a Microsoft collection of questions typed into a web search, each with web passages that a person judged relevant |
| Licence | Apache 2.0 (the reranking model) |

There are two points to note about the training data.

- **Subject.** The questions in MS MARCO are web searches, not questions on national accounts, and the reranking model was not trained on manuals such as the SNA. Therefore, it has to be tested on this corpus (9.6).
- **Terms.** The licence of the reranking model is Apache 2.0, which allows commercial use. But according to Microsoft, the MS MARCO data is only for non-commercial research. Anyone who plans to use the reranking model commercially should check whether the terms of the training data affect them. This is not legal advice.

The output of the reranking model can be any number, positive or negative. With sentence-transformers it can be turned into a number between 0 and 1. This does not change the order of the passages, so it is not done here.

### 9.3.2 Code

`ragbook/ch09_reranking.py`, the functions `load_reranker` and `model_scorer`

```python
RERANKER_NAME = "cross-encoder/ms-marco-MiniLM-L6-v2"
SCORE_FILE = Path(__file__).parent.parent / "data" / "reranker" / "ms-marco-MiniLM-L6-v2.npz"
```

```python
def load_reranker(model_name=RERANKER_NAME):
    """
    Load the cross-encoder on the computer's main processor (CPU).

    The first call downloads the reranking model from Hugging Face and keeps
    a copy; later calls use the copy and can be made without an internet
    connection.

    Example:
        reranker = load_reranker()
    """
    from sentence_transformers import CrossEncoder

    return CrossEncoder(model_name, device="cpu")
```

```python
def model_scorer(reranker):
    """
    A function that scores a list of passages against one question with the
    reranking model.

    Each score is the reranking model's raw output for the pair: any number,
    positive or negative; the larger, the more relevant the passage is,
    according to the reranking model. Only the order of the scores matters.

    Example:
        score_passages = model_scorer(load_reranker())
        score_passages("What is GDP?", passages[:2])
        returns two numbers, one per passage
    """
    import torch

    def score_passages(question, passages):
        pairs = []
        for passage in passages:
            pairs.append((question, passage["text"]))
        scores = reranker.predict(pairs, activation_fn=torch.nn.Identity(),
                                  show_progress_bar=False)
        return [float(score) for score in scores]

    return score_passages
```

### 9.3.3 Annotations

- `CrossEncoder` is imported inside `load_reranker`, so that the rest of the file can be run without sentence-transformers or the reranking model, as in Chapter 4.
- The result of `model_scorer` is a function. It is called in the same way as the function that reads the saved scores (9.4), so the search code is the same in both cases. The same is done for embeddings with `saved_question_embedder` in Chapter 5 (on hybrid search and the knowledge graph).
- With `activation_fn=torch.nn.Identity()`, the output of the reranking model is not changed.
- The whole list of pairs is scored with one call to `predict`, which is quicker than one call for each pair.

## 9.4 Saving the scores

### 9.4.1 Principles

Each score depends on both the question and the passage. Therefore, every pair of the 32 definition questions and the 57 passages is scored: 1,824 pairs. The scores are saved in one numpy file, with the ids of the questions and passages, the name of the reranking model and the time taken. This was done once, on the author's laptop. The rest of the chapter and the tests use the saved file, so they can be run without the reranking model or the internet.

Because every pair is saved, and not only the pairs in one pool, the size of the pool can be changed without scoring again.

### 9.4.2 Code

`ragbook/ch09_reranking.py`, the functions `score_everything`, `save_scores`, `load_scores`, `scoring_time` and `saved_scorer`

```python
def score_everything(score_passages, questions, passages):
    """
    Score every pair of question and passage, and time the work.

    Returns a table of scores (one row per question, one column per passage)
    and the seconds taken.

    Example:
        scores, seconds = score_everything(score_passages, questions, passages)
        scores.shape
        returns (32, 57)
    """
    rows = []
    start = time.perf_counter()
    for question in questions:
        rows.append(score_passages(question["question"], passages))
    seconds = time.perf_counter() - start
    return np.array(rows, dtype=np.float32), seconds
```

```python
def save_scores(file_path, question_ids, passage_ids, scores, seconds, model_name=RERANKER_NAME):
    """
    Save the table of scores, the ids of its rows and columns, the name of the
    reranking model and the seconds the scoring took, in one numpy file.

    Example:
        save_scores(SCORE_FILE, ["q2-01"], ["sna08-2.144"], [[3.2]], 0.05)
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    np.savez(file_path, question_ids=np.array(question_ids), passage_ids=np.array(passage_ids),
             scores=np.asarray(scores, dtype=np.float32), seconds=np.array(seconds),
             model_name=np.array(model_name))
```

```python
def load_scores(file_path=SCORE_FILE):
    """
    Read saved scores back as a dictionary: question id -> passage id -> score.

    Example:
        load_scores()["q2-01"]["sna08-2.144"]
        returns one number
    """
    saved = np.load(file_path)
    scores = {}
    for question_id, row in zip(saved["question_ids"], saved["scores"]):
        scores[str(question_id)] = {}
        for passage_id, score in zip(saved["passage_ids"], row):
            scores[str(question_id)][str(passage_id)] = float(score)
    return scores
```

```python
def scoring_time(file_path=SCORE_FILE):
    """
    The seconds the saved scoring took, and the number of pairs scored.

    Example:
        seconds, pairs = scoring_time(SCORE_FILE)
    """
    saved = np.load(file_path)
    return float(saved["seconds"]), int(saved["scores"].size)
```

```python
def saved_scorer(questions, scores):
    """
    A function that returns the saved scores of a question in the question bank, so the chapter
    runs without the reranking model. A question outside the bank gives an error message.

    Example:
        score_passages = saved_scorer(load_questions(), load_scores())
        score_passages("What is consumption of fixed capital?", passages[:2])
        returns the two saved scores
    """
    ids_by_text = {}
    for question in questions:
        ids_by_text[question["question"]] = question["id"]

    def score_passages(question, passages):
        if question not in ids_by_text:
            raise KeyError(f"No saved scores for: {question} (load the reranking model as in 9.3)")
        row = scores[ids_by_text[question]]
        found = []
        for passage in passages:
            found.append(row[passage["id"]])
        return found

    return score_passages
```

### 9.4.3 Annotations

- `score_everything` times the whole run with `time.perf_counter`, Python's clock for measuring short intervals. The time is saved with the scores and used in 9.7.
- The saved table has one row per question and one column per passage. `load_scores` turns it into a dictionary of dictionaries, so a score is found by two ids: `scores["q2-01"]["sna08-2.144"]`.
- If a question is not in the question bank, there are no saved scores for it, and `saved_scorer` stops with an error message. To score a new question, load the reranking model as in 9.3.

## 9.5 Reranking the pool

### 9.5.1 Principles

The pool is sorted by score, highest first. If two passages have the same score, they stay in the order of the first stage. Therefore, the same scores always give the same order.

### 9.5.2 Code

`ragbook/ch09_reranking.py`, the function `rerank` and the class `RerankedSearch`

```python
def rerank(question, pool, score_passages, how_many=3):
    """
    Sort a pool of passages by the reranking model's score, highest first, and
    keep the first `how_many`.

    Passages with equal scores keep their order in the pool.

    Example:
        scores = {"a": 0.1, "b": 2.0, "c": 0.5}
        rerank("q", [{"id": "a"}, {"id": "b"}, {"id": "c"}],
               lambda q, ps: [scores[p["id"]] for p in ps])
        returns the passages in the order b, c, a
    """
    scores = score_passages(question, pool)
    pairs = []
    for place, (passage, score) in enumerate(zip(pool, scores)):
        pairs.append((-score, place, passage))
    pairs.sort(key=lambda pair: (pair[0], pair[1]))
    reranked = []
    for negative_score, place, passage in pairs[:how_many]:
        reranked.append(passage)
    return reranked
```

```python
class RerankedSearch:
    """
    Chapter 8's filtered hybrid search, then the reranking model on its pool.

    pool_size is the number of passages in the pool. Reranking changes only
    the order of the pool: a gold passage outside it cannot be found.

    Example:
        search = RerankedSearch(load_corpus(), load_embeddings(), embed_question, score_passages)
        results, withheld = search.rank("What is consumption of fixed capital?", "non-commercial")
    """

    def __init__(self, passages, saved, embed_question, score_passages):
        self.first_stage = FilteredSearch(passages, saved, embed_question)
        self.score_passages = score_passages

    def rank(self, question, use_mode, pool_size=10, how_many=3):
        pool, withheld = self.first_stage.rank(question, use_mode, how_many=pool_size)
        return rerank(question, pool, self.score_passages, how_many=how_many), withheld
```

### 9.5.3 Annotations

- In `rerank`, a list is made with three items for each passage: the score with its sign reversed, the place in the pool, and the passage. When the list is sorted, the highest score comes first. If two scores are equal, the passage with the earlier place comes first.
- The first stage of `RerankedSearch` is the `FilteredSearch` of Chapter 8, so the licence and edition filters are applied before any passage is reranked.
- `pool_size` is the number of passages in the pool; `how_many` is the number returned after reranking.

### 9.5.4 An example

Question q2-01, "What is consumption of fixed capital?", has two gold passages: paragraph 3.139 of ESA 2010 (id esa10-3.139) and paragraph A4.59 of the 2025 SNA (id sna25-A4.59). The first stage's pool of 10, with the scores of the reranking model:

| Passage | Place before reranking | Score | Place after reranking | Gold passage |
| --- | --- | --- | --- | --- |
| esa10-3.139 | 1 | 10.03 | 1 | Yes |
| sna25-A4.10 | 2 | 2.88 | 3 |  |
| sna25-A4.59 | 3 | 4.36 | 2 | Yes |
| esa10-10.47 | 4 | −5.60 | 6 |  |
| esa10-10.33 | 5 | 0.27 | 4 |  |
| bea-ch2-ndp-gni | 6 | −7.59 | 8 |  |
| esa10-8.94 | 7 | −1.77 | 5 |  |
| cso-gnistar-3 | 8 | −11.18 | 10 |  |
| esa10-8.89 | 9 | −6.93 | 7 |  |
| bea-ch4-chained | 10 | −10.29 | 9 |  |

After reranking, the same passage is first, and its score is far above the others. The second gold passage, from the 2025 SNA, moves from third place to second. In it, consumption of fixed capital is mentioned both by its new name, depreciation, and by its name in the 2008 SNA. The scores are between 10.03 and −11.18, but only their order is used.

## 9.6 Results

### 9.6.1 Before and after reranking

If reranking works well, a gold passage is in first place, or in the top three, for more questions than before. Here there is almost no change: with a pool of 10, a gold passage is in first place for 26 of the 32 definition questions (25 before), and in the top three for 30 (31 before). A difference of one question is too small to say that the search is better or worse. The result is for this small corpus and this reranking model; it could be different at full scale or in another domain.

Number of questions with a gold passage in each place, non-commercial use. Higher is better.

| Search | Gold passage in first place | Gold passage in the top three | Gold passage in the top ten | Ceiling (gold passage in the pool) |
| --- | --- | --- | --- | --- |
| Before reranking (Chapter 8) | 25 (78%) | 31 (97%) | 32 (100%) |  |
| After reranking, pool of 5 | 26 (81%) | 31 (97%) | 32 (100%) | 32 (100%) |
| After reranking, pool of 10 | 26 (81%) | 30 (94%) | 32 (100%) | 32 (100%) |
| After reranking, pool of 20 | 26 (81%) | 30 (94%) | 32 (100%) | 32 (100%) |

Even with a pool of 5, there is a gold passage in the pool for every question. Therefore, the results are not limited by the size of the pool. They depend on the scores.

### 9.6.2 What changed

With a pool of 10, the first passage is different after reranking for nine questions. For four of them the count does not change. For the other five, a gold passage is gained or lost in first place:

- **Gained, question q2-06** ("What are the terms of trade?"): the definition in the 2008 SNA (id sna08-15.187) moves from second to first, above the ESA passage on real income.
- **Gained, question q2-24** ("Is net domestic product a better measure than GDP?"): the BEA definition of NDP (id bea-ch2-ndp-gni) moves from third place to first. It is a supporting passage, which states only part of the expected answer (Chapter 10, on measuring how good a search is).
- **Gained, question q2-30** ("Why can real GDP growth and comparisons at PPP tell different stories about two economies?"): a passage from Paul McCarthy's chapter on extrapolating PPPs (World Bank, 2013; id wb13-mccarthy-space-time) moves from fourth place to first. It explains why comparisons across countries and across time cannot both be kept consistent.
- **Lost, question q2-25** ("What is real gross domestic income, and how does it lead to real national income?"): the definition of national income in ESA 2010 (id esa10-8.94) moves above the gold passage (id esa10-10.47), which explains how the terms of trade affect real income.
- **Lost, question q2-03** ("What does the depletion of natural resources in the national accounts include?"): the paragraph on how depletion is recorded in the 2025 SNA, as a cost of production (id sna25-A4.59), moves above the gold passage, which explains which resources are subject to depletion (id sna25-11.238).

In the top three, one question is gained and two are lost. Question q2-30 is gained, because of the move above. For question q2-04 ("What is the difference between GDP and GNI?"), the BEA passage on gross national product (id bea-ch2-gnp), a gold passage, falls from third place to seventh. For question q2-29 ("What does nominal GNI divided by the consumer price index measure, and can it compare countries?"), the gold passage on real expenditures in the PPP manual (id ppp23-ov.12) falls from second place to fourth, because the BEA definition of NDP and the passage on price level indices in the PPP manual (id ppp23-ov.13) move above it.

### 9.6.3 Why

- **For most questions, a gold passage is already in first place before reranking:** for 25 of 32 questions, and in the top three for 31. Therefore, there is little to gain.
- **The reranking model was trained on web searches,** and this may be why some scores are wrong for this corpus. For example, the definition of national income in ESA 2010 (id esa10-8.94) answers the question on GDP and GNI (question q2-04), but has the lowest score in the pool. It does not answer the question on real gross domestic income (question q2-25), but has the highest.
- **The result depends on which passages are marked as gold.** If a passage answers a question but was not marked as gold, it counts as wrong. The difference between the two searches in first place is one question, and which one is ahead changes with the version of the gold passages used. If supporting passages are not counted, the result is 22 after reranking against 23 before. The versions are compared in Chapter 10 (10.7).

### 9.6.4 When reranking is useful

Reranking is most useful in two conditions: the gold passage is often in the pool but low in the order, and the reranking model was trained on similar questions and texts. Neither is true in the demonstration version, but both can apply in other applications. The table lists the reasons why reranking may not improve a search, and whether each applies in the demonstration version.

| Reason | Why the results may not improve | Does it apply in the demonstration version? |
| --- | --- | --- |
| For most questions, a gold passage is already in first place | If the gold passage is already first, its place can only get worse | Yes: a gold passage is in first place for 25 of 32 questions, and in the top three for 31 |
| There is no gold passage in the pool | A passage outside the pool cannot be found | No: there is one for all 32 questions, even with a pool of 5 |
| The reranking model was trained on other texts | Its scores are based on web searches, not statistical manuals | Yes (9.6.3) |
| Several passages are on the same topic | Their scores can be very close | Yes: for q2-25, the four highest scores are between 3.49 and 2.22 |
| A gold passage was overlooked | A passage that answers the question but was not marked as gold counts as wrong | It did at first; the gold passages were then corrected (10.7) |
| The answer is spread over several passages | Each passage is scored alone, so two passages that answer the question only together may both have low scores | Not tested |
| Passages are too long | Text over the input limit is cut off before scoring | No (9.3.1) |
| The question is very short, or can be read in more than one way | There are few words to compare | Not tested |
| The collection is small | Slower and more careful methods can be used in the first stage | Yes: 57 passages, with hybrid search and query expansion |

In a full-scale production version, reranking should be tested again. The collection is much larger, so the first stage may have to be simpler, and a reranking model trained on similar texts may be available.

For these reasons, reranking is not used in the demonstration version: the passages are shown in the order of the first stage.

## 9.7 Time and cost

On the author's laptop (Intel Core i7-6820HQ; the graphics processor was not used), 1,824 pairs were scored in 65.3 seconds, or 36 milliseconds a pair. This does not include the time to load the reranking model or to download it once (about 90 MB). The times in the table are estimates: 36 milliseconds multiplied by the number of pairs.

| Passages in the pool | Estimated time for each question (seconds) |
| --- | --- |
| 5 | 0.18 |
| 10 | 0.36 |
| 20 | 0.72 |

With 57 passages, the first stage takes a few milliseconds, if the question's embedding is already saved. Therefore, most of the time is taken by reranking. This time depends on the size of the pool, not on the size of the collection.

If every passage were scored instead, the time would grow with the collection. At 36 milliseconds a pair, a million passages would take about 10 hours for one question. This is why only the pool is scored.

In this chapter, the reranking model is run on a laptop, so the only cost is time. In a full-scale production version, a reranking model that runs on the provider's computers may be used. This is often paid for by the token, and the cost also grows with the size of the pool. Token cost is covered in Chapter 15.

## 9.8 Late interaction: ColBERT

### 9.8.1 Principles

ColBERT is a design between the embedding model and the cross-encoder, in both speed and detail.

| Design | What is calculated before the search | What a search does | Speed and quality |
| --- | --- | --- | --- |
| Embedding model (Chapter 4) | One embedding per passage | Compares one question embedding with each saved one | Fastest; the question and the passage are compared only as two embeddings |
| ColBERT | One embedding per word piece of each passage | Compares each word piece of the question with each word piece of the passage | Between the two |
| Cross-encoder (this chapter) | Nothing | Runs the reranking model on each pair | Slowest; the question and the passage are one input |

In **ColBERT**, an embedding is saved for every word piece of every passage. For each word piece of the question, the closest word piece in the passage is found, and these best matches are added up to give the score of the passage. The word pieces are compared only at the end, after the embeddings have been made; this is why the method is called **late interaction**. Because the embeddings of the passages are made before the search, ColBERT can be used to search a large collection. It also uses matches between single words, which can be lost when a whole passage has only one embedding.

The disadvantage is storage: a passage of 100 word pieces has 100 embeddings instead of one. ColBERT is not built in this book, because with 57 passages a cross-encoder is quick enough.

## 9.9 Tests, glossary and links

### 9.9.1 Tests

The file `tests/test_ch09_reranking.py` has 15 tests. They can be run without the reranking model. Run them with `python -m pytest tests/test_ch09_reranking.py -v`.

| Test | What is checked |
| --- | --- |
| Sorting | The pool is sorted by score, highest first. |
| Equal scores | Passages with equal scores stay in the order of the pool. |
| Negative scores | Negative scores are sorted correctly, and only the number of passages asked for is returned. |
| Scoring every pair | The table of scores has one row for each question and one column for each passage. |
| Saved scores | The scores and the time are the same after they are saved and read back. |
| Question outside the question bank | If there are no saved scores for a question, the result is an error message. |
| Pool and filters | In both use modes, the reranked passages are the same passages as in the pool, and the same passages are withheld. |
| Ceiling | The number of questions with a gold passage in the pool is the same before and after reranking. |
| Changes in first place | The questions gained and lost in first place are listed correctly, in a small made-up example. |
| Saved file | There is a score for every pair of definition question and passage. |
| Results | The counts in the table in 9.6.1 are correct, before reranking and with pools of 5, 10 and 20. |
| Gained and lost in first place | With a pool of 10, q2-06, q2-24 and q2-30 are gained, and q2-03 and q2-25 are lost (9.6.2). |
| Pool of 10 | There is a gold passage in the pool for all 32 questions. |
| Time | The saved time is for 1,824 pairs. |
| Gained and lost in the top three | With a pool of 10, q2-30 is gained, and q2-04 and q2-29 are lost (9.6.2). |

For the tests on the pool and the ceiling, the scores are made from the saved embeddings, so these tests check the code, not the reranking model. The last five check the results in 9.6 and 9.7.

### 9.9.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Cross-encoder, ceiling, MS MARCO, ColBERT and late interaction are explained where they are first used.

### 9.9.3 Links

- [MS MARCO: terms of use](https://microsoft.github.io/msmarco/Notice)
- [sentence-transformers: CrossEncoder](https://sbert.net/docs/package_reference/cross_encoder/model.html)
- [Model card: cross-encoder/ms-marco-MiniLM-L6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2)
- [Khattab and Zaharia (2020), "ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT"](https://arxiv.org/abs/2004.12832)
- [Nogueira and Cho (2019), "Passage Re-ranking with BERT"](https://arxiv.org/abs/1901.04085)
- [Python `time` module](https://docs.python.org/3/library/time.html)
- [Chapter 9 code on GitHub](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/ch09_reranking.py)
