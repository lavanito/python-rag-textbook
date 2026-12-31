# Knowledge graph and controlled vocabulary

The files behind the ontology pipeline explained in Chapter 16
(`book/ch16_knowledge_graph.md`), which follows Talisman, *Ontology Pipeline*
(2026). They are used in Chapter 5 (search), Chapter 12 (the names of the
economies) and Chapter 14 (the passages that define a concept).

## Source files, edited by hand

| Part | File | What is in it |
| --- | --- | --- |
| Agreed terms (CBox) | `controlled_vocabulary.csv` | 65 terms in five concept schemes: each with its preferred, alternative and hidden labels, definition, source, roles, status and dates |
| Agreed terms (CBox) | `metadata_profile.csv` | 18 rules, one for each column of the vocabulary |
| Agreed terms (CBox) | `measure_facets.csv` | The four facets of ten measures |
| Agreed terms (CBox) | `thesaurus.csv` | 11 pairs of related concepts, each with its evidence |
| Rules (TBox) | `schema.json` | Five kinds of entity and thirteen relations, each with the kinds of subject and object allowed |
| Facts (ABox) | `abox_entities.csv` | 68 entities, each with its kind |
| Facts (ABox) | `abox_facts.csv` | 125 facts, each with its evidence: a passage id, or `author` for the author's own framing |
| Facts (ABox) | `measure_formulas.csv` | 13 formulas by which one measure is calculated from others |

Names are written only in `controlled_vocabulary.csv`. Which manual a passage
comes from is in `data/corpus/passages.jsonl`.

## Generated files, not edited by hand

| File | Made by | What is in it |
| --- | --- | --- |
| `entities.csv`, `triples.csv` | `tools/build_graph_files.py` | The 68 entities and 136 triples read in Chapters 5, 12 and 14 |
| `rdf/cbox.ttl` | `tools/build_boxes_rdf.py` | The 65 terms as SKOS concepts, with one record for each of the three parts (title, version, licence, date) |
| `rdf/profile.ttl` | the same | The rules of `metadata_profile.csv` as SHACL shapes |
| `rdf/tbox.ttl` | the same | The kinds of entity and the relations in RDFS |
| `rdf/shapes.ttl` | the same | The rules for the facts as SHACL shapes |
| `rdf/abox.ttl` | the same | The entities, the passages, the 125 facts, and 72 facts generated from the passage file and the formulas file |

The addresses start with `https://id.lavanito.com/governed-rag/`. The RDF files
are under CC BY 4.0, as the book text.

## After a change

1. `python tools/build_graph_files.py`
2. `python tools/build_boxes_rdf.py`
3. Run the tests listed in section 16.9.1 of the book.

## Known gaps

- The national accounts manual that an economy follows is recorded only where
  it is certain (United States: BEA; euro area: ESA 2010).
- The terms are not mapped to published vocabularies (`exactMatch` is empty).
