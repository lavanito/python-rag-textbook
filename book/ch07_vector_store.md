# Chapter 7 — Vector databases

## 7.1 The purpose of this chapter

The purpose of this chapter is to show how a vector database works, and when one is needed. In Chapter 4 (on semantic search), each question was compared with every passage. This is **exact nearest-neighbour search**: the closest passages are always found, but ten times as many passages take about ten times as long. In a **vector database**, each embedding is stored with its text and metadata (facts such as its source and edition), and close embeddings can be found without comparing every one.

In a vector database, the source and edition are stored with each passage, so they are not lost when it is found. This matters most in a full-scale production version, with many more passages.

The main sections of this chapter are:

1. **Exact nearest-neighbour search and the time it takes** (7.2): the time per search is measured with 1,000 to 100,000 embeddings.
2. **Two vector indexes** (7.3): a **vector index** is the structure used to find the closest embeddings. A graph is one type of vector index; it is not the same as a knowledge graph. Each point is an embedding, and a **link** from one embedding to another means only that a search can go from the first to the second. Two graphs are compared:
    - **Nearest neighbours only:** each embedding has links to the 16 closest to it. A search cannot leave the group of similar embeddings in which it starts, so about 1% of the closest embeddings are found.
    - **Built as points arrive:** embeddings are added one at a time, each with links to the 16 closest already added. A search can move between groups, so about 99% of the closest embeddings are found, with about 6% of the comparisons made in exact nearest-neighbour search.
3. **Hierarchical navigable small world (HNSW)** (7.4): a method used in many vector databases. It builds on the second graph in the previous section but adds layers. Its settings are explained.
4. **Storing the corpus in Chroma** (7.5): Chroma is a free, open-source vector database. It runs on the reader's own computer as part of the Python program, with no server. The 57 passages are stored in it with their embeddings, source, edition, scope and licence.
5. **Checking the results** (7.6): each of the 32 definition questions is searched twice, once in Chroma and once with the exact nearest-neighbour search of Chapter 4. The top three passages are the same, in the same order, for every question.
6. **Searching a whole document** (7.7): the 57 passages were cut by hand. Here, the text is cut with code. The document is the one used in Chapter 6 (on chunking) to compare five ways of cutting a text into chunks: Paul McCarthy's "Extrapolating PPPs and Comparing ICP Benchmark Results", Chapter 18 of the World Bank book *Measuring the Real Size of the World Economy* (2013). It explains why a country's growth in its own national accounts differs from the change implied by two sets of purchasing power parities (PPPs). The 278 chunks made with the last of the five ways, recursive chunking (6.7), are stored in Chroma and searched with three questions, so the reader can compare each question with the chunks found.

With the 57 passages in this demonstration version, exact nearest-neighbour search is fast enough (7.2). A full-scale production version would most likely need a vector database (Chapter 17, on the full-scale production version). In Chapter 16 (on the ontology pipeline), the passages are stored in a second one, together with the agreed terms. A vector database also has two other advantages, whatever the size. The text, embeddings and metadata of each passage are saved together in one place. More importantly, passages can be filtered by their metadata before the search (Chapter 8, on filters), so a passage that should not be used, because of its licence or because it is from an old edition, does not reach the language model.

**Code file:** `ragbook/ch07_vector_store.py`

**Uses:** chromadb 1.5.9, an open-source vector database (Apache 2.0) that runs inside Python, with no server (added to `requirements.txt`); numpy; Python's `time` module. From earlier chapters: `load_corpus` (Chapter 2), `load_questions` (Chapter 3), `cosine_similarities`, `SemanticIndex` and `load_embeddings` (Chapter 4), `saved_question_embedder` (Chapter 5); in 7.7, `load_model`, `embed_texts` and the chunking functions of Chapter 6.

## 7.2 Exact nearest-neighbour search and the time it takes

### 7.2.1 Principles

In exact nearest-neighbour search, the question is compared with every stored embedding. With 384 numbers per embedding, each comparison is 384 multiplications and additions, so ten times as many embeddings take about ten times as long.

Two results are measured in this chapter: the time each search takes (7.2) and, for the vector indexes, how many of the closest embeddings are found (7.3). Both need thousands of embeddings, but the corpus has only 57 passages. Therefore, test embeddings are made from random numbers. For a fair test, they should be like real embeddings, which are not spread evenly: embeddings of texts on one subject point in similar directions. Each test embedding is one of 50 **group centres** plus some noise, scaled to length 1. The test questions are made in the same way, from the same groups, because real questions are on the same subjects as the corpus.

### 7.2.2 Code

`ragbook/ch07_vector_store.py`, the functions `random_embeddings`, `exact_search` and `time_exact_search`

```python
def random_embeddings(how_many, dimensions=384, groups=50, spread=0.6, seed=42):
    """
    Make embeddings for testing: rows of numbers of length 1, in groups.

    Real embeddings are not scattered evenly: texts on one subject point in
    similar directions. So each row here is one of `groups` group centres
    plus some noise (`spread`), then scaled to length 1. The same `seed`
    always gives the same rows.

    Example:
        random_embeddings(1000).shape
        returns (1000, 384)
    """
    generator = np.random.default_rng(seed)
    centres = generator.normal(size=(groups, dimensions))
    centres = centres / np.linalg.norm(centres, axis=1, keepdims=True)
    group_of_row = generator.integers(0, groups, size=how_many)
    noise = generator.normal(scale=spread / np.sqrt(dimensions), size=(how_many, dimensions))
    rows = centres[group_of_row] + noise
    return (rows / np.linalg.norm(rows, axis=1, keepdims=True)).astype(np.float32)
```

```python
def exact_search(vectors, query, how_many=10):
    """
    Return the rows of `vectors` most similar to `query`, most similar first.

    Every row is compared with the query (Chapter 4's cosine_similarities),
    so the closest rows are always found, and the work grows with the
    number of rows.

    Example:
        exact_search(np.array([[1, 0], [0, 1], [0.8, 0.6]]), np.array([1, 0]), 2)
        returns [0, 2]
    """
    similarities = cosine_similarities(vectors, query)
    order = np.argsort(-similarities, kind="stable")
    return [int(row) for row in order[:how_many]]
```

```python
def time_exact_search(sizes, dimensions=384, queries=20):
    """
    Measure the average time of one exact search, in milliseconds, for each
    number of embeddings in `sizes`.

    Returns a list of (number of embeddings, milliseconds per search).
    Times depend on the computer; what matters is how they grow.

    Example:
        time_exact_search([1000, 10000])
        returns two pairs, the second about ten times slower
    """
    results = []
    for size in sizes:
        vectors = random_embeddings(size, dimensions)
        questions = random_embeddings(size + queries, dimensions)[size:]
        start = time.perf_counter()
        for query in questions:
            exact_search(vectors, query)
        seconds = time.perf_counter() - start
        results.append((size, 1000 * seconds / queries))
    return results
```

### 7.2.3 Annotations

- `np.random.default_rng(seed)` makes a random number generator that gives the same numbers every time for the same seed, so every run and test uses the same embeddings.
- `generator.normal(size=(groups, dimensions))` draws a table of random numbers; dividing each row by its length (`np.linalg.norm`) makes it length 1. `centres[group_of_row]` picks each row's centre.
- `spread / np.sqrt(dimensions)` sets the noise so that its total size is about `spread` whatever the number of dimensions.
- `random_embeddings(size + queries)[size:]` makes the questions as extra rows of the same table: same groups, not seen in the stored rows.
- `np.argsort(-similarities, kind="stable")` lists the rows from most to least similar; `kind="stable"` keeps equal scores in row order, as in Chapter 4.
- `time.perf_counter()` reads a clock to fractions of a microsecond; the difference between two readings is the time taken.

On the author's laptop (`python -m ragbook.ch07_vector_store`), 20 searches at each size:

| Embeddings | Milliseconds per search |
| --- | --- |
| 1,000 | 2.8 |
| 10,000 | 31.2 |
| 100,000 | 316.7 |

Ten times as many embeddings take about ten times as long. The seven manuals of Chapter 6 (on chunking) give about 36,000 recursive chunks, so an exact nearest-neighbour search of all of them takes about a tenth of a second on this laptop. That is fast enough for one person asking questions. With a million embeddings, one search would take about three seconds on this laptop, and in a full-scale production version many people search at once. At that size, a faster method is needed.

## 7.3 Vector indexes: two graphs compared

### 7.3.1 Principles

Several terms in this section have similar names. They are all in the glossary (vector index and graph are under "Vector database"):

| Term | What it is |
| --- | --- |
| Embedding | A fixed-length list of numbers that stands for a text (Chapter 4). Such a list is also called a vector, which is why the next two terms start with "vector". |
| Vector database | A database management system built for embeddings. Each embedding is stored with its text and metadata. |
| **Vector index** | The part of a vector database used to find the closest embeddings without comparing every one. There are several types. |
| **Graph** | One type of vector index, and the only type used in this chapter. Each embedding is a point. A **link** from one point to another means only that a search can go from the first to the second. |
| Knowledge graph | Not a vector index, although the name is similar. It contains facts about entities, stored as triples (Chapter 5, on hybrid search and the knowledge graph). It is not used in this chapter. |

The advantage of a graph is that not every embedding has to be compared with the question. A search starts at one embedding and follows links towards the question, so the question is compared only with the embeddings on the way.

As the search continues, a list of the closest embeddings found so far is updated. Closeness is measured by cosine similarity, as in Chapter 4: the higher the similarity to the question, the closer the embedding. The list has a fixed length; in HNSW (7.4), this length is called **ef**. The steps are:

1. Take the closest embedding on the list whose links have not been followed yet.
2. Compare the question with the embeddings it has links to.
3. Add each of these embeddings to the list if the list is not full, or if it is closer than the least close embedding on the list, which it then replaces.
4. Repeat. Stop when the links of every embedding on the list have been followed.

With a longer list, more of the closest embeddings are found, but more comparisons are made.

The result is an **approximate** answer: some of the closest embeddings may be missed. The answer is evaluated by its **recall**: of the ten embeddings that are truly the closest (found by exact nearest-neighbour search), the share that is also found by following links. The best result is 1. In Chapter 10 (on measuring how good a search is), recall means something else: the share of the gold passages that are found.

How many of the closest embeddings are found depends on which links are stored. To show this, two graphs are compared. In both, 16 links are made for each point.

- **Nearest neighbours only.** Each point has links to its 16 closest points. When points form groups, every link stays inside its group: the graph is in separate parts, and a search that starts in one part cannot reach another.
- **Built as points arrive.** Each new point has links to the 16 closest points among those already added, and they have links back to it, so a point has 32 links on average. The first points arrive when there are few others, so their closest points are often in other groups: their links cross between groups. Later points add links inside groups. This is a **navigable small world (NSW)**: a search can cross the collection in a few steps and end among close points.

### 7.3.2 Code

`ragbook/ch07_vector_store.py`, the functions `nearest_neighbour_graph`, `navigable_graph`, `graph_search`, `recall` and `measure_graph_search`

```python
def nearest_neighbour_graph(vectors, neighbours=16):
    """
    Link each row to the `neighbours` other rows most similar to it.

    This looks like a suitable graph, but when the rows form groups, every
    link stays inside its group: the graph is in separate parts, and a
    search that starts in one part cannot reach another (7.3).

    Example:
        nearest_neighbour_graph(vectors)[0]
        returns the 16 rows closest to row 0
    """
    graph = []
    for row in range(len(vectors)):
        similarities = vectors @ vectors[row]
        similarities[row] = -np.inf          # a row is not its own neighbour
        order = np.argsort(-similarities, kind="stable")
        graph.append([int(other) for other in order[:neighbours]])
    return graph
```

```python
def navigable_graph(vectors, neighbours=16):
    """
    Build the graph as rows arrive: each new row links to the `neighbours`
    most similar rows already in the graph, and they link back.

    The first rows arrive when the graph is small, so their nearest rows
    are often in other groups: their links cross between groups. Later
    rows add short links inside groups. A search can then cross the
    collection in a few steps and finish among close neighbours. This is
    a navigable small world (NSW), the graph inside HNSW (7.4).

    Example:
        navigable_graph(vectors)[0]
        returns the rows linked to row 0, the first row added
    """
    graph = [[] for _ in range(len(vectors))]
    for row in range(1, len(vectors)):
        similarities = vectors[:row] @ vectors[row]
        for other in np.argsort(-similarities, kind="stable")[:neighbours]:
            graph[row].append(int(other))
            graph[int(other)].append(row)
    return graph
```

```python
def graph_search(graph, vectors, query, how_many=10, candidates=50, start=0):
    """
    Find rows close to `query` by walking the graph from row `start`.

    The search keeps a list of the best rows found so far, at most
    `candidates` long. Each step takes the closest row not yet explored
    and compares the query with that row's neighbours; a neighbour closer
    than the worst on the list joins it. The search stops when no
    unexplored row on the list could improve it.

    A longer list (`candidates`) finds more of the true nearest rows and
    makes more comparisons. HNSW calls this length ef.

    Returns the `how_many` best rows found, closest first, and the number
    of comparisons made.

    Example:
        rows, comparisons = graph_search(graph, vectors, query)
        rows has 10 entries; comparisons is far fewer than len(vectors)
    """
    def similarity(row):
        return float(vectors[row] @ query)

    visited = {start}
    comparisons = 1
    best = [(similarity(start), start)]      # (similarity, row), at most `candidates` long
    to_explore = list(best)
    while to_explore:
        closest = max(to_explore)
        to_explore.remove(closest)
        if len(best) == candidates and closest[0] < min(best)[0]:
            break                            # nothing left on the list can help
        for neighbour in graph[closest[1]]:
            if neighbour in visited:
                continue
            visited.add(neighbour)
            comparisons += 1
            found = (similarity(neighbour), neighbour)
            if len(best) < candidates or found > min(best):
                best.append(found)
                to_explore.append(found)
                if len(best) > candidates:
                    best.remove(min(best))
    best.sort(reverse=True)
    return [row for _, row in best[:how_many]], comparisons
```

```python
def recall(found, true):
    """
    The share of the true nearest rows that a search found, from 0 to 1.

    Example:
        recall([1, 2, 9], [1, 2, 3])
        returns 0.667 (two of three)
    """
    return len(set(found) & set(true)) / len(true)
```

```python
def measure_graph_search(graph, vectors, queries, candidate_lengths=(10, 20, 50, 100), how_many=10):
    """
    For each list length, search the graph with every query and compare
    the result with exact search.

    Returns one row per length: (length, average recall, average
    comparisons).

    Example:
        measure_graph_search(graph, vectors, queries)[0]
        returns (10, recall at list length 10, comparisons at that length)
    """
    true_answers = [exact_search(vectors, query, how_many) for query in queries]
    results = []
    for length in candidate_lengths:
        recalls = []
        comparisons = []
        for query, true in zip(queries, true_answers):
            found, made = graph_search(graph, vectors, query, how_many, length)
            recalls.append(recall(found, true))
            comparisons.append(made)
        results.append((length, float(np.mean(recalls)), float(np.mean(comparisons))))
    return results
```

### 7.3.3 Annotations

- The test embeddings have length 1, so `vectors @ vectors[row]` gives every row's cosine similarity with one row in a single step.
- `similarities[row] = -np.inf` sets a row's similarity with itself to minus infinity, so that a row is not counted as its own neighbour.
- In `navigable_graph`, `vectors[:row]` contains only the rows added before this one. This is why the early links often join different groups.
- `graph_search` keeps pairs (similarity, row). `max` and `min` compare pairs by their first number, so `max(to_explore)` is the closest unexplored row and `min(best)` the worst row on the list.
- `visited` is a **set**: Python can check at once whether a row is in it. It is used so that no row is compared twice.
- `set(found) & set(true)` keeps the rows in both sets.

On 5,000 test embeddings, with 100 test questions and the ten true nearest rows as the target:

| Graph | List length, ef (number of embeddings) | Recall (share from 0 to 1; 1 is best) | Comparisons per search (average number; fewer is better; 5,000 in exact nearest-neighbour search) |
| --- | --- | --- | --- |
| Nearest neighbours only | 10 | 0.009 | 69 |
| Nearest neighbours only | 100 | 0.010 | 100 |
| Built as points arrive | 10 | 0.988 | 278 |
| Built as points arrive | 20 | 0.990 | 287 |
| Built as points arrive | 50 | 1.000 | 308 |
| Built as points arrive | 100 | 1.000 | 392 |

With the graph of nearest neighbours only, recall is about 1%. The graph is in 50 separate parts, as many as there are groups, and a search cannot leave the part in which it starts. Adding more links does not solve this: with 32 links for each point, recall is still 1%. With the graph built as points arrive, recall is 99% with 278 comparisons, about 6% of the 5,000 made in exact nearest-neighbour search. The figures are the same on the author's laptop, because the seed fixes the test embeddings.

Note that the choice of questions matters. These test questions are on the same subjects as the stored embeddings, which makes the test easy. When the test was repeated with questions from other groups, recall with a list length of 10 fell from 0.99 to 0.52. With a list length of 100 it was 0.87, but with 659 comparisons per search instead of 278.

There is a balance to find. If a test has only questions close to the stored embeddings, the search looks better than it may be in use; if it has only unrelated questions, the search looks worse. A full-scale production version should be tested with questions like those of its likely users, and the list length should be chosen from the result.

## 7.4 HNSW: layers and settings

**HNSW** (hierarchical navigable small world) is used in many vector databases, including Chroma. "Small world" means that any point can be reached from any other in a few steps, "navigable" that a search can find such a path by following links, and "hierarchical" that the graph has layers. It was published by Malkov and Yashunin in 2016 (7.8.3). The graph is built as points arrive, as in 7.3, and **layers** are added:

- Every point is in the bottom layer, layer 0. Each new point is also given a random top layer: with 16 links per point, about one point in 16 reaches layer 1, one in 256 layer 2, and so on.
- An upper layer has few points, so its links join points that are further apart. A search starts at a fixed entry point in the top layer and moves towards the question there, then drops to the same point one layer down and moves again. In layer 0, the search is the one described in 7.3, with a list of length ef.

![HNSW search · three layers, one path](images/41391190-198c.png)

The upper layers bring the search close to the answer in a few long steps, so the search in layer 0 starts near it. The paper reports that the number of steps then grows slowly, with the logarithm of the number of points: each time there are ten times as many points, about the same number of steps is added. In exact nearest-neighbour search, ten times as many points need ten times as many comparisons. This difference matters with millions of points; the 5,000 points of 7.3 need no layers.

These choices are settings in Chroma:

| Setting | Chroma's name | Default | Effect of a larger value |
| --- | --- | --- | --- |
| Links per point | `max_neighbors` | 16 | Higher recall; more memory; slower to add points |
| List length when adding a point | `ef_construction` | 100 | Better links; slower to add points |
| List length when searching | `ef_search` | 100 | Higher recall; more comparisons per search (7.3) |
| Similarity | `space` | squared distance (`l2`) | Not a number. Set to cosine in 7.5, as in Chapter 4 |

These are Chroma's default values, read from a new collection. The first three are used in this book; Similarity is changed to cosine.

## 7.5 Storing the corpus in Chroma

### 7.5.1 Principles

**Chroma** is an open-source vector database (Apache 2.0). It runs inside the Python program, keeps its data in a folder, and works without a server or the internet. The passages are stored in a **collection**: a named set of items with the same fields. Each item has four parts:

| Part | Chroma's name | In this chapter |
| --- | --- | --- |
| A unique name | id | The passage id, such as "sna08-2.144" |
| The embedding | embedding | The 384 numbers saved in Chapter 4 |
| The text | document | The quoted passage |
| Facts about it | **metadata** | Source, reference, edition, scope and licence |

Chroma is used only in this chapter and in Chapter 8, to show how a vector database works. In the later chapters, passages are found with exact nearest-neighbour search, which is fast enough for 57 passages.

The embeddings were made in Chapter 4 and saved, so they do not have to be made again; the embedding model is described in 4.4. Chroma can also make embeddings with a model of its own. This is turned off, so that the embeddings are the same as in Chapter 4 and the results can be compared (7.6). For the same reason, cosine similarity is used in place of Chroma's default (7.4).

With metadata, passages can be filtered before they are searched. In Chapter 8, only the passages with the edition or the licence class that is needed are searched (the licence class is added to the metadata in 8.6).

The database is kept in the folder `chroma_db/`, which is not committed: the code rebuilds it from the corpus and the saved embeddings.

### 7.5.2 Code

`ragbook/ch07_vector_store.py`, the name `CHROMA_FOLDER`, the function `open_store`, the name `METADATA_FIELDS` and the functions `store_passages` and `search_store`

```python
CHROMA_FOLDER = Path(__file__).parent.parent / "chroma_db"
```

```python
def open_store(folder=CHROMA_FOLDER):
    """
    Open (or create) a Chroma database kept in a folder on this computer.

    Chroma runs inside this Python program: no server, no internet. The
    setting anonymized_telemetry=False stops it sending usage reports.

    Example:
        client = open_store()
    """
    import chromadb
    from chromadb.config import Settings

    return chromadb.PersistentClient(path=str(folder), settings=Settings(anonymized_telemetry=False))
```

```python
# The metadata stored with each passage. The fields that the filters use
# are added in Chapter 8 (8.6).
METADATA_FIELDS = ["source", "source_code", "reference", "edition", "scope", "licence"]
```

```python
def store_passages(client, passages, embeddings, name="corpus"):
    """
    Put passages and their embeddings into a new Chroma collection.

    A collection is Chroma's name for one searchable set of embeddings.
    Any collection with the same name is deleted first, so the database
    always matches the corpus. The embeddings are given, so Chroma needs
    no model of its own ("embedding_function=None"). Similarity is cosine,
    as in Chapter 4.

    Example:
        collection = store_passages(client, passages, embeddings)
        collection.count()
        returns 57
    """
    if name in [collection.name for collection in client.list_collections()]:
        client.delete_collection(name)
    collection = client.create_collection(
        name,
        configuration={"hnsw": {"space": "cosine"}},
        embedding_function=None,
    )
    metadatas = []
    for passage in passages:
        metadatas.append({field: passage[field] for field in METADATA_FIELDS})
    collection.add(
        ids=[passage["id"] for passage in passages],
        embeddings=[embeddings[passage["id"]].tolist() for passage in passages],
        documents=[passage["text"] for passage in passages],
        metadatas=metadatas,
    )
    return collection
```

```python
def search_store(collection, question_vector, how_many=3):
    """
    Return the stored passages closest to a question's embedding, closest
    first, each as a dictionary with its id, text, metadata and similarity.

    Chroma reports a distance: 1 minus the cosine similarity. It is turned
    back into a similarity so it can be compared with Chapter 4.

    Example:
        search_store(collection, question_vector)[0]["similarity"]
        returns about 0.7 for a close passage
    """
    answer = collection.query(query_embeddings=[np.asarray(question_vector).tolist()], n_results=how_many)
    results = []
    for passage_id, text, metadata, distance in zip(
        answer["ids"][0], answer["documents"][0], answer["metadatas"][0], answer["distances"][0]
    ):
        result = {"id": passage_id, "text": text, "similarity": 1 - distance}
        result.update(metadata)
        results.append(result)
    return results
```

### 7.5.3 Annotations

- `import chromadb` is inside `open_store`, so the rest of the file runs on a computer without Chroma; it is used only for storing.
- `PersistentClient` keeps the database in a folder, so it is still there when the program next runs. Chroma also has `EphemeralClient`, which keeps everything in memory and loses it at the end.
- `configuration={"hnsw": {"space": "cosine"}}` chooses cosine similarity; the other HNSW settings keep their defaults (7.4).
- `{field: passage[field] for field in METADATA_FIELDS}` builds a dictionary of the chosen fields in one line. Each is a single piece of text; fields that are lists, such as the passage's components, are left out.
- `.tolist()` turns a numpy row into an ordinary Python list, which Chroma accepts.
- `collection.query` can take several questions at once, so every part of its answer is a list with one entry per question; `[0]` takes the entry for the one question asked.
- `result.update(metadata)` adds the metadata's fields to the result's dictionary.

On the corpus, the collection contains 57 passages. For "What is consumption of fixed capital?":

| Similarity | Passage |
| --- | --- |
| 0.816 | esa10-3.139: ESA 2010, para. 3.139 (first part) |
| 0.584 | sna08-2.144: 2008 SNA, para. 2.144 |
| 0.530 | sna25-A4.59: 2025 SNA, Annex 4, para. A4.59 |

## 7.6 Checking Chroma against exact nearest-neighbour search

### 7.6.1 Principles

HNSW gives approximate answers (7.3), so the ranking of the passages in Chroma could differ from the ranking in exact nearest-neighbour search. With 57 passages and a list length of 100 when searching (7.4), every passage can be reached, so the two rankings should be the same. Each definition question is searched in both ways, and the top three passages are compared, in order. This test checks that the passages are stored correctly. The test does not report how many of the closest passages would be found in a large collection, because here every passage can be reached.

### 7.6.2 Code

`ragbook/ch07_vector_store.py`, the functions `compare_with_exact` and `build_corpus_store`

```python
def compare_with_exact(collection, semantic_index, questions, how_many=3):
    """
    For each question, compare Chroma's top passages with Chapter 4's exact
    ranking.

    Returns the number of questions with the same passages in the same
    order, and the ids of any that differ.

    Example:
        compare_with_exact(collection, semantic_index, questions)
        returns (32, []) when the two always agree
    """
    same = 0
    different = []
    for question in questions:
        exact_ids = [passage["id"] for passage in semantic_index.rank(question["question"], how_many)]
        vector = semantic_index.embed_question(question["question"])
        chroma_ids = [result["id"] for result in search_store(collection, vector, how_many)]
        if chroma_ids == exact_ids:
            same += 1
        else:
            different.append(question["id"])
    return same, different
```

```python
def build_corpus_store(client):
    """
    Store the corpus with its saved embeddings, and build Chapter 4's exact
    index from the same embeddings for comparison.

    Returns the collection, the semantic index and the questions.
    """
    passages = load_corpus()
    questions = load_questions()
    saved = load_embeddings()
    collection = store_passages(client, passages, saved)
    vectors = [saved[passage["id"]] for passage in passages]
    semantic_index = SemanticIndex(passages, vectors, saved_question_embedder(questions, saved))
    return collection, semantic_index, questions
```

### 7.6.3 Annotations

- `semantic_index.embed_question` is the function of Chapter 5 called `saved_question_embedder`: it returns the saved embedding of a question in the question bank, so both searches get exactly the same numbers.
- `chroma_ids == exact_ids` compares two lists: equal only if they contain the same ids in the same order.
- In `build_corpus_store`, both are built from one copy of the saved embeddings, so any difference comes from the search, not the data.

On the 32 definition questions, the top three passages in Chroma are the same as in Chapter 4 (on semantic search), in the same order. Therefore, the result of Chapter 4 holds here too: all 32 questions have a gold passage in the top three. A test repeats this check.

## 7.7 Searching a whole document in Chroma

### 7.7.1 Principles

Until now, every passage searched in this book was cut by hand. Here, a whole document is searched after it was cut with code. The document is Paul McCarthy, "Extrapolating PPPs and Comparing ICP Benchmark Results", Chapter 18 of World Bank (2013), *Measuring the Real Size of the World Economy*. It is the example text of Chapter 6 (on chunking), where it is introduced (6.1.1) and cut in five ways. It is about why purchasing power parities (PPPs) carried forward from one year of price surveys differ from the PPPs found in the next surveys.

The chunks used here are the 278 made with recursive chunking (6.7). Each has at most 90 words and starts with the heading of its section. They are embedded with the embedding model of Chapter 4 (on semantic search), stored in their own collection, and searched with three questions that McCarthy's chapter answers.

Each chunk's id is its position ("chunk-0001"). Its section heading is stored as metadata, so a result shows where in McCarthy's chapter it comes from.

The code of this section can be run only on a computer where the embedding model is installed: `python -m ragbook.ch07_vector_store --chunks`.

### 7.7.2 Code

`ragbook/ch07_vector_store.py`, the function `store_chunks` and the name `CHUNK_QUESTIONS`

```python
def store_chunks(client, chunks, model, name="mccarthy_ch18"):
    """
    Embed chunks with the model and store them in their own collection.

    Each chunk gets an id from its position ("chunk-0001"), and its section
    heading, the text before its first empty line (6.7), as metadata.

    Example:
        collection = store_chunks(client, chunks, load_model())
    """
    from ragbook.ch04_semantic_search import embed_texts

    if name in [collection.name for collection in client.list_collections()]:
        client.delete_collection(name)
    collection = client.create_collection(
        name,
        configuration={"hnsw": {"space": "cosine"}},
        embedding_function=None,
    )
    vectors = embed_texts(model, chunks)
    collection.add(
        ids=[f"chunk-{position:04d}" for position in range(1, len(chunks) + 1)],
        embeddings=vectors.tolist(),
        documents=chunks,
        metadatas=[{"heading": chunk.split("\n\n", 1)[0]} for chunk in chunks],
    )
    return collection
```

```python
CHUNK_QUESTIONS = [
    "Why do PPPs extrapolated from one benchmark differ from the next benchmark?",
    "What is Eurostat's rolling benchmark approach?",
    "How does the Penn World Table produce PPPs for every year?",
]
```

### 7.7.3 Annotations

- `f"chunk-{position:04d}"` writes the position with four digits, padded with zeros ("chunk-0007"), so ids sort in chapter order.
- `chunk.split("\n\n", 1)[0]` cuts the chunk at its first empty line and keeps the part before it: the heading, which recursive chunking puts first (6.7).
- The chunks are in their own collection, so the corpus used in the other chapters does not change. The licence filter of Chapter 8 uses each passage's metadata, whichever collection it is in.

On the author's laptop, the collection contains 278 chunks. The three closest chunks for each question, with the section each comes from:

| Question | Similarity | Chunk | Section |
| --- | --- | --- | --- |
| Why do PPPs extrapolated from one benchmark differ from the next benchmark? | 0.864 | chunk-0106 | Why Extrapolations Differ from a Subsequent Benchmark in Practice |
|  | 0.837 | chunk-0105 | Why Extrapolations Differ from a Subsequent Benchmark in Practice |
|  | 0.836 | chunk-0103 | Why Extrapolations Differ from a Subsequent Benchmark in Practice |
| What is Eurostat's rolling benchmark approach? | 0.902 | chunk-0072 | Eurostat Rolling Benchmark Approach |
|  | 0.802 | chunk-0073 | Eurostat Rolling Benchmark Approach |
|  | 0.764 | chunk-0079 | Eurostat Rolling Benchmark Approach |
| How does the Penn World Table produce PPPs for every year? | 0.757 | chunk-0082 | Penn World Table |
|  | 0.737 | chunk-0080 | Penn World Table |
|  | 0.652 | chunk-0010 | Extrapolating PPPs and Comparing ICP Benchmark Results |

Eight of the nine chunks, including the closest for each question, come from the section on the subject of the question. The ninth is from the opening of McCarthy's chapter, where the Penn World Table is introduced.

This was an easy test. The three questions use almost the same words as the section headings, and each chunk starts with its heading (6.7). For example, the question "What is Eurostat's rolling benchmark approach?" has the words of the heading "Eurostat Rolling Benchmark Approach". In reality, a user who does not know the term "rolling benchmark" might ask "How does Eurostat keep its PPPs up to date?". With questions like this, from users who do not know the terms in the document, the correct chunks might be found less often. A full-scale production version should be tested with questions from each type of likely user, including any who are not experts.

## 7.8 Tests, glossary and links

### 7.8.1 Tests

The file `tests/test_ch07_vector_store.py` has 13 tests. The Chroma tests build their database in a temporary folder, so they do not change `chroma_db/`. The embedding model is not needed. Run them with `python -m pytest tests/test_ch07_vector_store.py -v`.

| Test | What is checked |
| --- | --- |
| Test embeddings | Each test embedding has length 1. The same seed gives the same embeddings, and another seed gives different ones. |
| Exact nearest-neighbour search, example | In an example with three embeddings, the two closest to the question are returned, the closest first. |
| Timing | One time is reported for each number of embeddings, and each time is above zero. The times themselves are not checked, because they depend on the computer. |
| Graph of nearest neighbours only | In a small example with 5 links per embedding, each embedding has links to its 5 closest others, not to itself. |
| Graph built as points arrive | Every link runs both ways: if one point has a link to another, the other has a link back to it. |
| Search on a simple graph | Eight points are placed in a row, each with links to the points next to it. A search that starts at one end reaches the other end, and each point is compared with the question once. |
| Recall | If two of the three closest embeddings are found, recall is 2/3. |
| The two graphs compared | The test uses 5,000 test embeddings (7.3.3). With a list length of 10, recall is under 0.02 for the graph of nearest neighbours only. For the graph built as points arrive, it is over 0.98, with fewer than 300 comparisons per search. With a list length of 50, it is 1. |
| Questions from other groups | With questions far from the stored embeddings, recall for the graph built as points arrive is 0.52 with a list length of 10, and 0.87 with a list length of 100 (7.3.3). |
| Corpus in Chroma | All 57 passages are stored. The metadata of one passage is checked: every field is there. |
| Search example | For the question "What is consumption of fixed capital?", the three passages shown in 7.5.3 are found, in that order. The similarity of the first is 0.816. |
| Chroma against exact nearest-neighbour search | For all 32 definition questions, the top three passages are the same, in the same order (7.6). |
| Saved in a folder | When the database is opened again from its folder, it still has 57 passages. |

### 7.8.2 Glossary

Terms are defined in the [glossary](appB_glossary.md). Recall, HNSW and the other terms about graphs are explained where they are first used.

### 7.8.3 Links

- [Malkov, Y. A. and Yashunin, D. A. (2016, revised 2018), "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs", arXiv:1603.09320](https://arxiv.org/abs/1603.09320)
- [Chroma documentation](https://docs.trychroma.com/)
- [numpy random number generators](https://numpy.org/doc/stable/reference/random/generator.html)
- [Chapter 7 code on GitHub](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/ch07_vector_store.py)
- [McCarthy, P. (2013), "Extrapolating PPPs and Comparing ICP Benchmark Results", Chapter 18 of World Bank, *Measuring the Real Size of the World Economy* (DOI 10.1596/978-0-8213-9728-2)](https://doi.org/10.1596/978-0-8213-9728-2)
