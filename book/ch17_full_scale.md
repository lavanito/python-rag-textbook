# Chapter 17 — From the demonstration version to a full-scale production version

## 17.1 The purpose of this chapter

The purpose of this chapter is to show how the principles of the Governed RAG extend from the demonstration version to a full-scale production version.

The book began with a question that clients often ask about data products: "Where does this data come from?" In the Governed RAG, the user can see the answer: each figure has its source, its edition and a data quality rating. Four principles make this possible:

1. **The figures are calculated.** They come from a calculation model, and the language model is used only to explain them (Chapter 13).
2. **Errors can be managed.** The user sees how a question was read, each explanation is checked, and failures are recorded (Chapters 12, 14 and 15).
3. **The quality of the data is explained.** Each rating has a dimension and a reason (Chapter 13).
4. **The expert's knowledge is written down.** The agreed terms, the ontology and the facts are in files that people can read, and each step is tested (Chapter 16).

These principles do not depend on the size of the business or on the subject. What changes at full scale is the amount of data, the technology and the number of people. The tables below compare the two versions, one subject at a time. The last section (17.8) shows an order in which to move from one to the other.

## 17.2 The figures

The figures come from a calculation model in both versions. At full scale there are many more series, more methods and every past edition.

| In the demonstration version | In a full-scale production version |
| --- | --- |
| Six economies and 18 measures. | A catalogue of thousands of series, each with its definition, source and owner. |
| Two editions of the data, stored in files. | A data warehouse with bitemporal tables: each value stored with the year it describes and the edition it came from. |
| Two editions, each stored in full. | Every edition kept, storing only the values that changed, as in ALFRED and the UK Real-Time Data archive. |
| One method for calculating the figures (the NNI model). | A library of approved calculation methods, and a semantic layer: one shared set of definitions used by every query. |
| Each figure is calculated in one way, with the definition and formula stated. | A rule can require an alternative of a stated type, such as a different deflator, to be shown beside the figure. |
| One figure for each measure, economy, year and edition; a series with a duplicate row is blocked by a test. | The grain of each table stated, and tested on every load; a change of grain recorded as a new version. |
| Productivity measured per hour worked and per head of population. | Productivity also measured per person in work, with employment from a labour force survey, so the three measures of productivity can be compared. |
| 13 data contracts, one for each data series: the source, the units, the economies and years required, and the range of values allowed. | A data contract agreed between each data producer and its users, which can also include the price, the level of service, support and the people responsible. |

## 17.3 The quality of the data

A rating is shown with each figure in both versions. At full scale there is more detail, so that users can judge for themselves.

| In the demonstration version | In a full-scale production version |
| --- | --- |
| One data quality rating for each figure: the lowest that applies, with the dimension and the reason behind it; three flags. | A rating for each data quality dimension, so that users can make their own trade-offs between them; more flags, such as for a provisional or an unusual value. |
| Known measurement problems of each measure recorded in the knowledge graph, each with the passage that states it, but not shown with the answer. | Its data quality metadata is shown with each answer: the data quality rating of each figure, the known measurement problems of each measure, and how closely each measure captures the concept asked about, also written in W3C's Data Quality Vocabulary (DQV). |
| The source, edition and rating are shown with each figure, but are not copied with it. | When a figure is copied or downloaded, its source, edition and rating go with it, so that it can still be checked in a report or a spreadsheet. |

## 17.4 The ontology pipeline

The terms and their relations are written down and tested in both versions. At full scale they are also mapped to published vocabularies, so that they can be used with other systems.

| In the demonstration version | In a full-scale production version |
| --- | --- |
| A knowledge graph of 68 entities and 136 triples. | A graph database management system, such as Neo4j, or an RDF triple store queried with SPARQL, in which each new triple is checked against rules on entry. |
| Concepts defined from the manuals' own paragraphs; no mapping to outside vocabularies. | Each concept mapped to the matching concept in published vocabularies, such as the SDMX code lists and the UN's glossary of the System of National Accounts, with SKOS mapping relations (exact, close, broad or related match). |
| Six terms have hidden labels, written by hand. | Hidden labels are collected from the questions of real users: misspellings, old names and words with more than one meaning. Each is approved before it is used. |
| All names are in English. | Names in the other languages that users write in, such as Chinese, entered once as aliases. |

## 17.5 Passages and search

The passages are chosen and filtered by rules in both versions. At full scale the access rules follow each customer's contract.

| In the demonstration version | In a full-scale production version |
| --- | --- |
| 57 passages from 10 sources. | Every document in scope, with a named role that may add or remove documents. |
| Seven searches built and compared, from keyword search to hybrid search with reranking. The page uses keyword search, with other names added from the knowledge graph. | Hybrid search over a vector index, with reranking within a set time limit. |
| Two use modes, non-commercial and commercial, chosen by the user. | Entitlements: access rights set by each customer's contract, checked at retrieval. |

## 17.6 Questions

Each question is given a type and a route in both versions. At full scale the questions come from real users.

| In the demonstration version | In a full-scale production version |
| --- | --- |
| A question bank of 56 questions. | A governed bank of hundreds of test questions, run again after every change to the data, the rules, the code or the language model. |
| 56 questions in the question bank, written by the horizontal domain expert from the questions users are expected to ask; four competency questions, written from what must be found in the knowledge graph to answer them. | Business questions collected from users, through interviews and questions logged in the product; each competency question linked to the business questions it is needed for; the question bank reviewed as users' questions change. |
| Questions sorted into question types by keyword rules; a typed question read in parts, with each part open to correction by the user. | Questions sorted into question types by a small language model, with routing accuracy measured all the time; the catalogue of measures kept by the vertical domain expert for each subject. |
| Each question answered on its own, with no memory of earlier questions. | Earlier questions in the conversation used in routing and in finding passages. |
| The nearest measure to the one asked for, chosen in advance. | The nearest measure found by meaning, with how near it is stated in the reply. |

## 17.7 Checks and cost

Each explanation is checked and each step is recorded in both versions. At full scale the errors of the checks are measured too.

| In the demonstration version | In a full-scale production version |
| --- | --- |
| Explanations checked by word overlap; an explanation that fails the checks is dropped. | The false-alarm rate and the miss rate of each check measured; dropped explanations read by the vertical domain expert, by rule or by sample, who corrects each one read or records the fault. |
| Tokens and seconds for each route, from saved runs. | A trace of every question, and a limit on tokens and time for each route. |

## 17.8 How to move to full scale

The tables show what is different at full scale. This table shows an order in which to do it, and the finding behind each step.

| Step | What was found here | What to do | Ready for the next step when |
| --- | --- | --- | --- |
| 1. Start with one subject and real questions | Only 32 of 78 new questions were read fully correctly (15.6.2) | Collect users' questions, and agree with users what is good enough | The questions cover what users ask most |
| 2. Write the terms down | The measure was the part most often read wrongly: it was correct for 39 of the 78 questions | Add the users' words to the controlled vocabulary (Chapter 16) | A fair score meets the agreed level |
| 3. Connect the calculation model | Figures from code can be tested and traced (Chapter 13) | Agree data contracts and ratings with the data producers | Each figure has a source, an edition and a rating |
| 4. Improve the explanations | Only 2 of 21 explanations gave reasons and were shown (14.8.3) | Try a larger language model, add a check that the explanation answers the question, and have an expert read a sample | The share of wrong explanations is below the agreed limit |
| 5. Monitor, then add the next subject | The cost of each route is known (15.2.4) | Set limits on tokens and time, and monitor data quality first (15.5.4) | The results are stable |

Each step is useful by itself. A business can stop after step 3 and already have figures that a client can trace.
