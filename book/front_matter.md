# The Governed RAG

*Retrieval-augmented generation in which every figure is shown with its source, edition and data quality rating*

## About this book

The purpose of this book is to demonstrate how I implemented retrieval-augmented generation (RAG) in Python in one small system, step by step. In RAG, a search first finds passages that match the question. They are sent to a language model with the question. The language model's output is used for the answer, which is based on those passages.

**Reader.** Someone who knows the subject matter and reads code but is not a software developer. The code is written to be easy to follow, even if it makes the code slower.

**Running example.** Every chapter uses the same material:

- a corpus of 57 short passages on GDP statistics, quoted from published manuals and statistical offices, each with its paragraph reference;
- a controlled vocabulary of 65 terms and a knowledge graph, built with an ontology pipeline (Chapter 16);
- a bank of test questions, each with the passages that should answer it;
- a Python model that splits growth in real net national income per head into five parts (the NNI decomposition), used from Chapter 13. It is documented in [the part on the data product](data_product.md).

The same corpus, questions and NNI model are used in the demonstration version, a page that opens in a browser (`app/index.html` in the repository).

**What this book is not.** The code is not production software. It runs on an ordinary laptop with free, open-source tools: Python, Ollama with the Qwen3 model, sentence-transformers, bm25s, Chroma and pytest. No paid service is needed to run the book's code or the demonstration version.

**The data.** The tests use data frozen as of 8 October 2026, from published editions of the World Bank WDI and the Penn World Table. They test the methods, so they are not run again when the data is revised.

**Who wrote it.** An AI coding assistant wrote the code with the author's guidance. It wrote the first draft of this book and continually checked for consistency and obvious errors. The author wrote the final version, made the decisions and checked the results.

The book began from the author's notes on DeepLearning.AI's course [Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation), taught by Zain Hasan. The code in the book was written separately.

## Governed RAG

**In plain RAG**, the answer is the language model's output, numbers included, and is not checked against the data.

This book describes **Governed RAG**. In this version of RAG, the passages are chosen and every figure is supplied, with its data quality rating, by fixed rules before the language model is called. The language model's output is used only for an explanation, which is checked. The reply starts with a template part: fixed templates filled with those figures and passages. If the explanation fails the checks twice, the reply is sent without it.

The language model is called between two sets of Python steps:

| Before the language model (code) | The language model | After the language model (code) |
| --- | --- | --- |
| The question is routed (Chapter 12); passages are filtered and found (3 to 10); figures are supplied from the NNI model, and the template part is filled (13, 14) | Its output: a short explanation of the template part, each sentence citing a passage (11, 14) | Each sentence is checked; an explanation that fails is tried once more, then dropped (14); tokens are counted, and every failed check is listed for review (15) |

### Four ways to answer a question

![Language model alone: the whole reply is language model output, with no passages supplied](images/61ef2876-6f78.png)

With a language model alone, any source the reply names is unchecked, so nothing in it can be relied on without checking.

![Plain RAG: passages found by search; all reply text from the language model](images/b4d91ed8-b58b.png)

Plain RAG adds a search, so the reply can cite passages. Every figure in it is still text from the language model.

![Agentic RAG: language model output sets each search and tool call, in a loop](images/73dfe515-4cad.png)

In agentic RAG, the language model's output sets which search or tool to call next, and when to stop. A tool can return a correct figure, but the reply that quotes it is still unchecked text from the language model.

![Governed RAG: no figure in the reply comes from the language model](images/4bab6faa-cf1c.png)

In Governed RAG, figures are supplied, with their data quality ratings, by fixed rules before the language model is called. Its output is used only for an explanation. That is then checked. If vectors are used, it is in one step only, the semantic search.

**Governed RAG and GraphRAG.** GraphRAG is RAG in which the facts for an answer are found by following relations in a knowledge graph (Peng et al., 2024, https://arxiv.org/abs/2408.08921). The demonstration version has two elements of GraphRAG:

- the other names added to a question come from the knowledge graph;
- the passage that defines each concept is found through its defined_in relation.

How each measure is built from others is also recorded, but is not yet used in an answer.

A full-scale production version can extend this to a full GraphRAG without a new design, for three reasons: the relations are already defined in the ontology, each formula is already recorded as a fact, and queries that follow these relations are already tested (Chapter 16). What would be added is more facts, a graph database, and a step in which the queries are used in an answer. For example, every published figure affected by a revision to India's GNI could then be found.

### Every figure has its lineage

Data lineage is the recorded history of a figure: where it came from, every change made to it, and what used it ([DAMA UK](https://www.linkedin.com/pulse/data-lineage-tracing-path-trusted-dama-uk-ltd-krxwe/)). In Governed RAG, every figure in the template part of the reply comes with its lineage: series code, source, edition and data quality rating.

The book records two kinds. Technical lineage is the trace: one line for each step of each question, with its output, seconds and tokens (Chapter 15). Business lineage links the figure to what it means: the definition line, its passages and the glossary.

Good lineage is often the job of a data steward, the person accountable for a definition. Here, that is the vertical domain expert. The horizontal domain expert monitors the Governed RAG: the checks, the review list, routing accuracy and token cost. That leaves the vertical domain expert free to focus on their subject.

Lineage will matter more as AI is used more, and it is already crucial in some industries.

## Steps and the means used

Each step is listed here with the means used for it, not by job title. A job is made up of many steps. Each step below is done by code, by the language model or by a person in a named role.

Apart from the user and escalations, all other tasks involve a high degree of automation. Humans build, maintain and monitor the automation, as well as being the user and the escalated vertical domain expert.

### Answering one question

| Step | Means |
| --- | --- |
| Ask the question | User |
| Choose the use mode and the reply length | User |
| Read the economies, years and measures in the question | Code |
| Confirm or correct that reading | User |
| Route the question | Code |
| Ask the user to clarify a question that can be read in more than one way | Code |
| Escalate a question beyond the data | Code |
| Keep only the passages the use mode allows | Code |
| Find the passages that match the question | Code |
| Calculate the figures | Code |
| Fill the template part | Code |
| Quote the passages that answer a definition question | Code |
| Explain the figures | Language model |
| Check each sentence of the explanation | Code |
| Retry once, or drop the explanation | Code |
| Record each step in the trace | Code |
| Answer an escalated question | Vertical domain expert |

### Building, maintaining and monitoring the Governed RAG

This is who does what in a full-scale production version.

| Step | Means |
| --- | --- |
| Produce and publish the data | Vertical domain expert |
| Write each definition: measures, economies, input flags | Vertical domain expert |
| Write each data quality rating and its reason | Vertical domain expert |
| Check each definition and reason against the controlled vocabulary rules | Horizontal domain expert |
| Maintain the controlled vocabulary | Horizontal domain expert |
| Find candidate passages in published manuals | AI coding assistant (and the software team) |
| Choose the passages for the corpus | Vertical domain expert |
| Check each passage's licence and format | Horizontal domain expert |
| Write the formulas | Horizontal domain expert |
| Agree the formulas | Vertical domain expert |
| Write the quality rules, checks and size bands | Horizontal domain expert |
| Agree the quality rules and size bands | Vertical domain expert |
| Write the routing rules, prompts and templates | Horizontal domain expert |
| Agree the wording of the templates | Vertical domain expert |
| Write and test the code | AI coding assistant (and the software team) |
| Direct and review the code | Horizontal domain expert |
| Collect questions from users for the question bank | Horizontal domain expert |
| Say what the figures are used for, and what is good enough | Users and the product team |
| Write the fair-test questions | Vertical domain expert |
| Judge whether a cited sentence is supported | Vertical domain expert |
| Score routing, retrieval and checks | Horizontal domain expert |
| Label each score training or fair | Horizontal domain expert |
| Read the review list | Horizontal domain expert |
| Read dropped explanations, by rule or by sample | Vertical domain expert |
| Change the rules after a review | Horizontal domain expert |
| Monitor routing accuracy, token cost and the time people spend | Horizontal domain expert |

In the demonstration version, the author did the work of both domain experts, and no software developer reviewed the code.

Chapter 15 counts the language model's cost in tokens and seconds. The time people spend on these tasks was not measured here. In a full-scale production version it should be, because it may cost more than the tokens.

### Who writes the definitions

The controlled vocabulary is the one list of approved names and definitions. Each idea has one preferred name, and its other names are recorded with it.

The vertical domain expert writes each definition and each rating reason. The horizontal domain expert checks each one against the vocabulary rules and maintains it. The person nearest the process that produces the data knows how far its figures may be over- or under-stated. Rules work only when the teams that produce the data write and practise them (Myers, *Data Quality Techniques*, 2026).

Some will see this choice as controversial. It is likely to fundamentally change who does what and is not guaranteed to succeed. It works only if the people who produce the data accept that the definitions are theirs, and accept the horizontal domain expert's checks. This is where culture always matters, however many rules you write.

## Lessons for a production version

What the demonstration version was useful for is at the end of Chapter 14 (14.8.4). How to move to a full-scale production version, step by step, is at the end of Chapter 17 (17.8).

Fine-tuning is not used in this book, the demonstration version or the full-scale production version. My view is that it could suit a narrow task, such as the router of Chapter 12. It would not suit the answer step, because what a language model was trained on cannot be cited or checked against the licence filter.

## Chapter template

Every chapter has the same sections.

1. **N.1 The purpose of this chapter** — one paragraph: what the reader will have at the end, the code file it produces, and the earlier chapters it uses.
2. **N.2, N.3 … one section per idea**, each in three parts:
    1. **Principles** — the idea in plain words, with any formula, before any code.
    2. **Code** — the file name and function name above a code block copied from the tested file.
    3. **Annotations** — what each step does and why; every new term explained.
3. **Tests for this chapter** — the checks that run on every change, and what is being checked.
4. **Glossary** and **Links**.

**Numbering.** Sections are numbered chapter.section.part, for example 3.2.1. Cross-references use those numbers: "see 4.3.2".

**Code files.** One file per chapter, named by chapter: `ch03_keyword_search.py`. Chapter 16 has two, because one of them can be used only with a separate database server. Chapter 17 has none.

**Code reuse runs forward only.** A chapter's file may import functions from earlier chapters, never from later ones. Chapter 5 may use Chapter 3's `bm25_rank`; Chapter 3 never uses anything from Chapter 5. A test in the repository checks every import and fails if the rule is broken. For this reason, it is easiest to read them in order.

**Code style.** Plain loops rather than compressed one-line expressions; full variable names; one step per line; Python's standard library first; intermediate results printed so the reader can see each step.

## How to use this book

The chapters are in the order in which the Governed RAG is built. You do not have to read all of them.

| If you want to know | Read |
| --- | --- |
| Why this matters for a data business | Introduction, then Chapter 17 |
| What the data product is, and how its figures are calculated | [The data product](data_product.md) |
| How a figure can be trusted | Chapters 13 and 14 |
| How the meaning of data is agreed and recorded | Chapter 16, then 5.3 |
| How questions are read, and what can go wrong | Chapter 12, then the [failure log](https://github.com/lavanito/python-rag-textbook/blob/main/FAILURES.md) |
| How to build it, step by step | Chapters 1 to 16, in order |

The first section of each chapter gives its purpose and main sections. It can be read without the code.

## Contents

An [introduction](introduction.md), [the data product used in the demonstration](data_product.md), seventeen chapters in six parts, then the glossary.

| Ch. | Title | Part | Code file |
| --- | --- | --- | --- |
| 1 | [The Python you need](ch01_python_basics.md) | Foundations | `ch01_python_basics.py` |
| 2 | [A minimal RAG pipeline](ch02_minimal_pipeline.md) | Foundations | `ch02_minimal_pipeline.py` |
| 3 | [Keyword search: word counts, TF-IDF and BM25](ch03_keyword_search.md) | Finding passages | `ch03_keyword_search.py` |
| 4 | [Embeddings and semantic search](ch04_semantic_search.md) | Finding passages | `ch04_semantic_search.py` |
| 5 | [Hybrid search and the knowledge graph](ch05_hybrid_search.md) | Finding passages | `ch05_hybrid_search.py` |
| 6 | [Chunking](ch06_chunking.md) | Finding passages | `ch06_chunking.py` |
| 7 | [Vector databases](ch07_vector_store.md) | Finding passages | `ch07_vector_store.py` |
| 8 | [Filters: which passages may be used](ch08_filters.md) | Finding passages | `ch08_filters.py` |
| 9 | [Reranking](ch09_reranking.md) | Finding passages | `ch09_reranking.py` |
| 10 | [Measuring how good a search is](ch10_evaluation.md) | Measuring retrieval | `ch10_evaluation.py` |
| 11 | [Prompts, context and language model settings](ch11_prompts.md) | Generating answers | `ch11_prompts.py` |
| 12 | [Routing questions](ch12_routing.md) | Generating answers | `ch12_routing.py` |
| 13 | [Calling figures from a calculation model instead of having the language model write them](ch13_model_tool.md) | Generating answers | `ch13_model_tool.py` |
| 14 | [Checking answers](ch14_answer_checks.md) | Generating answers | `ch14_answer_checks.py` |
| 15 | [Monitoring token cost](ch15_token_cost.md) | Generating answers | `ch15_token_cost.py` |
| 16 | [The ontology pipeline: from agreed terms to a knowledge graph](ch16_knowledge_graph.md) | The ontology pipeline | `ch16_competency_questions.py`, `ch16_weaviate.py` |
| 17 | [From the demonstration version to a full-scale production version](ch17_full_scale.md) | Full scale | — |
| Glossary | [Glossary](appB_glossary.md) | Glossary | — |


