# Knowledge graph (ontology and triplets)

A small, hand-built knowledge graph of the ideas in the corpus and how they
relate. Chapter 5 uses it to widen searches (a query for "volume measure" also
finds "constant prices" and "chain-linked") and to move between manuals (from
a BEA passage to the equivalent SNA or ESA paragraph). Chapter 12 uses the
question types and indicators to split a vague question.

## Terms

- **Ontology:** the rules. It lists which kinds of thing exist and which
  relations may link them. Here: `schema.json`.
- **Knowledge graph:** an ontology together with the facts that follow its
  rules: the things, and the triplets that link them. Here: all three files.
- **Concept map:** a diagram of concepts joined by labelled arrows, with no
  fixed rules on kinds or relations. This folder is not one: every fact must
  pass the ontology's rules, and a test checks that it does.

| File | What it holds |
| --- | --- |
| `schema.json` | The ontology: five kinds of thing and thirteen relations, each with the kind of its subject and object |
| `entities.csv` | Every thing in the graph: id, kind, label, and other names (aliases) separated by semicolons |
| `triples.csv` | Triplets as subject, relation, object, with the evidence for each: a passage id, or `author` for the author's own framing |

Each line of `triples.csv` is one triplet, for example
`terms_of_trade, defined_in, sna08-15.187`.

Which manual each passage comes from is not repeated here: it is the
`source_code` field of each passage in `data/corpus/passages.jsonl`, and the
code reads it from there.

`tests/test_knowledge_graph.py` checks that every triplet uses a declared
relation, that subject and object have the kinds the relation requires, that
every passage id exists, and that every triplet has evidence.

## Known gaps

- Only the economies whose manual is certain are linked to one (United States:
  BEA; euro area: ESA 2010).

## Extracted triplets (Chapter 13)

Chapter 13 has the local model read each passage and propose triplets in the
same three-part form. The code compares them with this hand-built graph and
reports how many are right, wrong or missing; doubtful ones go to the author
to check. The hand-built graph is the answer key.

## Where a larger system would differ

This graph has 68 things and 136 triplets, typed in by hand and read by plain
Python. A commercial system with millions of series would store the same kind
of facts in a graph database such as Neo4j, or as RDF with an OWL ontology,
extract many of them from documents with a language model and have people
check the doubtful ones, and search them with a search engine such as
Elasticsearch or OpenSearch. The ideas are the same: kinds of thing, typed
relations, evidence for each fact.

## Measures (indicators), added 16 November 2026

The horizontal domain expert decided on 16 November 2026 that the graph holds the
catalogue of measures, so a question can be read against things and triplets
rather than matched to a whole banked question.

- Every measure of the NNI model (`ragbook/ch13_model_tool.py`, `MEASURES`)
  is an `Indicator`, with other names a reader might type. Two ids differ from
  the measure's name because a concept already uses that id:
  `population_total` (measure `population`) and `gni_total` (measure `gni`).
- `gni_per_hour_ppp` is a measure the NNI model does not have; the nearest is
  `real_nni_per_hour`.
- `real_gdp` was renamed `real_gdp_growth`, and `real_gdp_per_hour_ppp` was
  renamed `gdp_per_hour`, to match the NNI model.
- `defined_in` and `discussed_in` now allow an `Indicator` as subject. A
  measure is `defined_in` a passage only when the passage defines the whole
  measure: GNI total, population and average hours. The other measures are
  built from parts, so every passage in their definition line
  (`data/definitions.csv`) is `discussed_in`: their definition line is
  assembled from passages (the horizontal domain expert, 16 November 2026).
- `measured_by` links each vague comparison choice to the measures by which it is measured (read the other way: `measure_of`);
- `built_from` links a measure to the measures it is calculated from, with the formula (`measure_formulas.csv`, checked in `tests/test_measure_formulas.py`);
  `affected_by` links measures to known measurement problems.

## Controlled vocabulary, first set (added 21 November 2026)

`controlled_vocabulary.csv` is the governed list of terms: the first layer of
Governed RAG's knowledge graph, kept apart from the book glossary. The first
set is the 13 NNI model measures, the six economies and Ireland, and the
seven input flags (27 terms).

- One row per term. Columns follow the import format of Talisman's SKOS
  editor (`id`, `prefLabel`, `altLabel`, `hiddenLabel`, `definition`,
  `scopeNote`, `notation`, `broader`, `related`, `exactMatch`; several values
  separated by " | "), then ours: `scheme`, `series`, `definitionSource`,
  `writtenBy`, `checkedBy`, `status`, `created`, `modified`.
- Roles (21 November 2026): the vertical domain expert writes each
  definition; the horizontal domain expert checks it against the vocabulary
  rules and maintains it. Status is `approved` or `draft`. The 13 measure
  definitions are the lines approved on 13 November (`data/definitions.csv`);
  the economy definitions were approved on 22 November; the flag definitions are drafts. On 22 November "nowcast" replaced the flags "estimated" and "backfilled", which stay as its alternative labels because runs saved before 22 November use them. The NNI model writes "nowcast" since 22 November (A5).
- Concept, series and figure are kept apart: a measure is a concept; the
  series codes it is calculated from are in `series`; figures stay in the data.
- Aliases are written only here. `tools/sync_vocabulary_aliases.py` copies
  the alternative labels into the aliases of `entities.csv`;
  `tests/test_vocabulary.py` fails if the two differ.
- `broader` and `related` (taxonomy and thesaurus) were added at gate A4c
  (below); `exactMatch` (authority links) is not yet used.

## Three boxes: CBox, TBox and ABox (gate A4c, added 29 November 2026)

The graph's sources follow Talisman's three boxes, in their strict order: the
CBox first, then the TBox, then the ABox (Lavan, 29 November 2026, option b2).
`entities.csv` and `triples.csv` are no longer edited: they are generated
from the sources, and a test checks that they are unchanged byte for byte.

| Box | Source file | What it holds |
| --- | --- | --- |
| CBox | `controlled_vocabulary.csv` | Every concept, with its preferred, alternative and hidden labels, definition, `broader` (taxonomy) and `related` (thesaurus) |
| CBox | `thesaurus.csv` | Each related link between two concepts, with its evidence and note |
| TBox | `schema.json` | The kinds of entity and the relations allowed between them |
| ABox | `abox_entities.csv` | Every entity of the graph, in order, with its kind; a label only for entities the vocabulary does not hold (manuals, question types, one indicator) |
| ABox | `abox_facts.csv` | Every fact that is not a thesaurus link (125 of the 136 triples) |

`python tools/build_graph_files.py` writes `entities.csv` and `triples.csv`;
`tests/test_graph_files.py` checks the rebuild, the thesaurus links against
the `related` column, and the taxonomy.

- There are now 65 terms in the vocabulary: the first set of 27; the 33 concepts that
  were only in `entities.csv`, less depreciation (2025 SNA), merged into
  consumption of fixed capital as an alternative label; and the taxonomy's top
  concept, national accounts aggregate; and, since A6, the three vague
  comparison choices (living standards, growth, productivity); and two measures added on
  17 December 2026 (NNI as a share of GDP; growth in GDP at current prices, split into
  prices and volumes). Definitions are those approved in the review Sheet, tab "CBox
  concepts", on 29 November 2026, and for the two measures in `data/definitions.csv`.
- First taxonomy: gross domestic product, gross national income, gross
  national product (BEA), net domestic product and net national income are
  each narrower than national accounts aggregate. The measures are
  described by four facets in `measure_facets.csv` (aggregate, denominator,
  price basis, form; approved 29 November 2026), not placed in the tree. Ten
  measures are in the grid; the population, labour and stand-in measures are
  outside it.
- Thesaurus: the ten `related_to` triples, and chained dollars, now related
  to chain-linked volume measures rather than the same concept.
- Corrected labels and links waited for the A6 rerun where they would change
  Chapter 5's measured results: names removed from a concept's alternative
  labels are kept as hidden labels (searched, never shown). The values kept in
  the generated files (the price level index's qualifier "(PPP)", "GNI*",
  "public services", the merged depreciation row and its two triples, and the
  chained dollars link) were applied at the A6 rerun on 9 December 2026, and
  `book_compatibility.csv` was removed.

### The boxes as RDF (`rdf/`)

`python tools/build_boxes_rdf.py` writes five Turtle files from the sources,
under the base address `https://id.lavanito.com/governed-rag/`, one path per
box (`cbox/`, `tbox/`, `abox/`). Licence: CC BY 4.0, as the book text.

| File | What it holds |
| --- | --- |
| `rdf/cbox.ttl` | One governance record per box (title, version, licence, maker Lavan Mahadeva Limited, date, the box it builds on), the namespaces, and the 60 terms as SKOS concepts in four concept schemes, each with a title |
| `rdf/profile.ttl` | The metadata application profile as SHACL shapes, built from `metadata_profile.csv`: the facts every concept must carry, how many, and which values are allowed |
| `rdf/tbox.ttl` | The schema as RDFS: five classes and thirteen relations |
| `rdf/shapes.ttl` | SHACL shapes: evidence on every fact; the kinds of subject and object each relation allows |
| `rdf/abox.ttl` | The entities with their kinds, the passages, the 125 facts, and 72 facts generated from the passage file (from_manual) and `measure_formulas.csv` (built_from, each with its formula), each also as a statement with its evidence and note |

The RDF follows the sources, not the values kept for the book: there,
depreciation (2025 SNA) is only an alternative label, and chained dollars is
related to chain-linked volume measures. `tests/test_boxes_rdf.py` checks the
rebuild, the shapes (and that they catch a broken fact), and the order of the
boxes.

### Metadata application profile (`metadata_profile.csv`)

Stage 2 of Talisman's sequence: one rule for each column of
`controlled_vocabulary.csv` (element, RDF property, standard, which concept
schemes it applies to, required or not, how many values, allowed values).
Approved by Lavan on 30 November 2026 (review Sheet, tab "Profile (B.3)").
Every element is a published standard term: SKOS, DCMI Terms, and the W3C
ADMS vocabulary for status. Who wrote and who checked a term are
`dcterms:creator` and `dcterms:contributor`, and its status is `adms:status`
(approved is ADMS Completed; draft is UnderDevelopment), not a sentence
(decision P1). Series codes are checked in the CSV only and are not in the RDF
(decision P2). `tests/test_metadata_profile.py` checks the vocabulary against
the profile in the CSV and, through `rdf/profile.ttl`, in `cbox.ttl`, and that
the shapes catch eight kinds of broken term.
