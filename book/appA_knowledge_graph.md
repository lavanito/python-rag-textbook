# Appendix A — From controlled vocabulary to knowledge graph including vector database retrieval

## A.1 What this appendix builds

In Chapter 5, the passages were searched with a knowledge graph of 66 entities and 130 triples. This appendix shows the same graph built in the six stages of Talisman's ontology pipeline (Talisman, 2026), then stores the passages in a second vector database, Weaviate.

The first four stages make up the CBox, the ontology is the TBox, and the facts are the ABox. Each stage uses the one before, and each is a file in `data/knowledge_graph/` with a test.

1. **Controlled vocabulary** (A.2): 63 terms in five concept schemes (measures 13, economies 7, input flags 7, concepts 33, vague comparison choices 3), each with one preferred label, a definition and the definition's source.
2. **Metadata application profile** (A.3): 18 rules, one per column of the controlled vocabulary, written as a file and as SHACL shapes, with a test that every term meets them.
3. **Taxonomy** (A.4): one top concept, national accounts aggregate, with five narrower concepts (GDP, GNI, GNP (BEA), NDP and NNI); the measures are described by four facets, not placed in the tree.
4. **Thesaurus** (A.5): alternative labels, hidden labels and 11 related links, each with its evidence. These labels are added to the keyword search in Chapter 5's query expansion.
5. **Ontology** (A.6): five kinds of entity and thirteen relations, written in RDFS with SHACL shapes; the four competency questions, written as SPARQL queries.
6. **Knowledge graph** (A.7): 66 entities and 119 facts, from which the 130 triples of Chapter 5 are generated, and 70 more facts generated from the passage file and the formulas file. Relations outside the competency questions are shown with their own queries.
7. **Passage retrieval** (A.8): the 57 passages with Chapter 4's saved embeddings and their metadata, and the 63 concepts linked to their passages.

Questions about relations, such as which passages define GNI, are answered from the knowledge graph with SPARQL. In Weaviate, the vector database used for passage retrieval, passages are searched by meaning and filtered by source, edition, scope and licence, as in Chapter 8.

In Chapter 7, the same passages were stored in Chroma, a vector database that runs inside Python. Weaviate, also a vector database, runs as a separate server, as it would in a production version; in A.8, Weaviate's ranking for the 32 definition questions is tested against Chroma's, and the test is skipped on a computer without a Weaviate server.

**Code files:** `ragbook/appA_competency_questions.py` (A.6 and A.7) and `ragbook/appA_weaviate.py` (A.8). The RDF files are written by `tools/build_boxes_rdf.py`, and `entities.csv` and `triples.csv` by `tools/build_graph_files.py`.

**Uses:** rdflib 7.6.0, a Python library for RDF files in Turtle and for SPARQL queries (BSD 3-Clause); pySHACL 0.40.1, a Python library for checking RDF against SHACL shapes (Apache 2.0); Python's `csv` module. In A.8: the Weaviate Python client and a Weaviate server in Docker. From earlier chapters: Chapter 4's saved embeddings (`load_embeddings`), Chapter 5's knowledge graph and `expand_question`, and Chapter 8's filters.

## A.2 Controlled vocabulary

### A.2.1 Principles

A **controlled vocabulary** gives each concept one approved name, its **preferred label**, with a definition and a stable identifier. The other names people use are recorded as **alternative labels** of the same concept.

Every name used in search, routing and the answer checks comes from one file, `data/knowledge_graph/controlled_vocabulary.csv`. A name changed there is changed everywhere, so two copies of a name cannot disagree.

The 63 terms are in five **concept schemes**, each a list with its own rules.

| Concept scheme | Terms | Example | Also recorded for each term |
| --- | --- | --- | --- |
| measures | 13 | GNI per head at purchasing power parities | the World Bank series code, NY.GNP.PCAP.PP.CD |
| economies | 7 | euro area | the code used in the data, EA21 |
| input flags | 7 | nowcast | the flag word written by the NNI model |
| concepts | 33 | gross national income | the manual paragraph that defines it: ESA 2010, para. 8.94 |

No name is used twice, in any of the five concept schemes. A name shared by two concepts would make a search for that name find both.

A concept, the series that measures it and a figure are kept apart. Series codes are in the `series` column, never in a label, and no figure is stored in the vocabulary.

The CSV file is converted to **SKOS**, the W3C standard for controlled vocabularies, by `tools/build_boxes_rdf.py`. The result is `data/knowledge_graph/rdf/cbox.ttl`, written in **Turtle**.

### A.2.2 Code

`tests/test_vocabulary.py`, the function `labels` and the tests `test_no_label_is_used_twice` and `test_concept_series_and_figure_are_kept_apart`

```python
def labels(term):
    alternatives = [a.strip() for a in term["altLabel"].split("|") if a.strip()]
    hidden = [a.strip() for a in term["hiddenLabel"].split("|") if a.strip()]
    return [term["prefLabel"]] + alternatives + hidden


def test_no_label_is_used_twice():
    # SKOS: one term never repeats a label; across terms a shared label is a homonym.
    seen = {}
    for t in TERMS:
        names = [n.lower() for n in labels(t)]
        assert len(names) == len(set(names)), t["id"]
        for n in names:
            assert n not in seen, f"'{n}' names both {seen[n]} and {t['id']}"
            seen[n] = t["id"]


def test_concept_series_and_figure_are_kept_apart():
    assert not {"value", "year", "figure"} & set(HEADER)       # figures live in the data, not here
    known_series = {row[1] for row in raw_rows()}
    for t in TERMS:
        for name in labels(t):
            assert not SERIES_CODE.match(name), (t["id"], name)
        codes = [c.strip() for c in t["series"].split("|") if c.strip()]
        assert bool(codes) == (t["scheme"] == "measure"), t["id"]
        for code in codes:
            assert SERIES_CODE.match(code) and code in known_series, (t["id"], code)
```

`data/knowledge_graph/rdf/cbox.ttl`, the concept gross national income (generated by `tools/build_boxes_rdf.py`)

```turtle
cb:gni a skos:Concept ;
    dcterms:contributor <https://id.lavanito.com/governed-rag/role/horizontal-domain-expert> ;
    dcterms:created "2026-11-29"^^xsd:date ;
    dcterms:creator <https://id.lavanito.com/governed-rag/role/vertical-domain-expert> ;
    dcterms:modified "2026-11-29"^^xsd:date ;
    dcterms:source "ESA 2010, para. 8.94 (passage esa10-8.94); glossary row 'GNI'" ;
    skos:altLabel "GNI"@en,
        "national income"@en ;
    skos:broader cb:national_accounts_aggregate ;
    skos:definition "GDP plus the income residents earn from abroad, less the income paid to people and firms abroad."@en ;
    skos:inScheme <https://id.lavanito.com/governed-rag/cbox/scheme/concept> ;
    skos:prefLabel "gross national income"@en ;
    skos:related cb:gnp,
        cb:modified_gni ;
    adms:status <http://purl.org/adms/status/Completed> .
```

### A.2.3 Annotations

- `labels` is the list of the preferred label, the alternative labels and the hidden labels of one term. In the CSV file, alternative and hidden labels are written in one cell, separated by `|`.
- `test_no_label_is_used_twice` compares names in lower case, so "GNI" and "gni" count as one name. On a shared name, the test fails and reports the ids of both terms.
- `known_series` is the set of series codes in the NNI model's raw data (`raw_rows` in `nni_model.contracts`). Each measure has at least one code from that set, and no term in the other three concept schemes has one.
- `SERIES_CODE` matches codes such as `NY.GNP.PCAP.PP.CD`; a label of that form fails the test.
- In the Turtle, `skos:prefLabel`, `skos:altLabel` and `skos:definition` come from the CSV columns of the same names. `cb:gni` is the identifier, short for `https://id.lavanito.com/governed-rag/cbox/gni`.
- The lines starting `dcterms:` and `adms:status` are the metadata of A.3; `skos:broader` belongs to the taxonomy (A.4) and `skos:related` to the thesaurus (A.5).
- In two more tests in the same file, the vocabulary is compared with the code: the measures' notations equal the measure names in Chapter 13, and the economies' notations equal the data codes in Chapter 12.

## A.3 Metadata application profile

### A.3.1 Principles

A **metadata application profile** is a written list of the facts each concept must have and may have, how many of each, and which values are allowed. Its purpose is a rule that a program can check, so that a term with no definition, or with a status nobody approved, is found before it is used.

Our profile, `data/knowledge_graph/metadata_profile.csv`, has 18 rules, one for each column of the controlled vocabulary. Each rule names a published standard term: SKOS for labels and definitions, **Dublin Core** terms for the source, the roles and the dates, and the W3C ADMS status vocabulary for the status.

| Element | Standard term | Required | Allowed values |
| --- | --- | --- | --- |
| Preferred label | skos:prefLabel | yes, once | English text, never used as any other label |
| Definition | skos:definition | yes, once | at least one full sentence |
| Code used in the data | skos:notation | yes, once, for measures, economies and input flags | the code in the data files |
| Broader term | skos:broader | no; at most one | another term's identifier, with no loops |
| Source of the definition | dcterms:source | yes, once | a citation or a public page |
| Written by | dcterms:creator | yes, once | vertical domain expert |
| Checked by | dcterms:contributor | yes, once | horizontal domain expert |
| Status | adms:status | yes, once | approved (ADMS Completed) or draft (ADMS UnderDevelopment) |

The rules are checked twice: on the CSV file by a test, and on `cbox.ttl` by **SHACL** shapes written from the profile into `data/knowledge_graph/rdf/profile.ttl`. Series codes are checked in the CSV file only, because a series belongs to the data, not to the concept.

### A.3.2 Code

`data/knowledge_graph/rdf/profile.ttl`, the shapes for the definition and the status (generated by `tools/build_boxes_rdf.py`)

```turtle
prf:Concept-definition sh:datatype rdf:langString ;
    sh:maxCount 1 ;
    sh:minCount 1 ;
    sh:name "Definition"@en ;
    sh:path skos:definition ;
    sh:pattern "\\.$" .

prf:Concept-status sh:in prf:statuses ;
    sh:maxCount 1 ;
    sh:minCount 1 ;
    sh:name "Status"@en ;
    sh:path adms:status .

prf:statuses rdf:first <http://purl.org/adms/status/Completed> ;
    rdf:rest ( <http://purl.org/adms/status/UnderDevelopment> ) .
```

`tests/test_metadata_profile.py`, the function `conforms` and the tests `test_cbox_conforms_to_the_profile` and `test_the_shapes_catch_each_kind_of_break`

```python
def conforms(data):
    ok, _, report = validate(data, shacl_graph=SHAPES, inference="none")
    return ok, report


def test_cbox_conforms_to_the_profile():
    ok, report = conforms(CBOX)
    assert ok, report
```

```python
def broken_copy(change):
    graph = Graph()
    for triple in CBOX:
        graph.add(triple)
    change(graph)
    return graph


GDP, CHINA = tool.CB["gdp"], tool.CB["china"]
BREAKS = {
    "no definition": lambda g: g.remove((GDP, SKOS.definition, None)),
    "two parents": lambda g: g.add((GDP, SKOS.broader, tool.CB["gni"])),
    "status nobody approved": lambda g: g.set((GDP, tool.ADMS.status, URIRef("http://purl.org/adms/status/Withdrawn"))),
    "an economy without its code": lambda g: g.remove((CHINA, SKOS.notation, None)),
    "changed before it was created": lambda g: g.set((GDP, DCTERMS.modified, Literal("2026-01-01", datatype=tool.XSD.date))),
    "hidden label without a scope note": lambda g: g.add((CHINA, SKOS.hiddenLabel, Literal("PRC", lang="en"))),
    "identifier with capitals": lambda g: [g.add((tool.CB["Bad_Id"], p, o)) for p, o in g.predicate_objects(CHINA)],
    "definition that is not a sentence": lambda g: g.set((GDP, SKOS.definition, Literal("gross domestic product", lang="en"))),
}


@pytest.mark.parametrize("name", BREAKS)
def test_the_shapes_catch_each_kind_of_break(name):
    ok, _ = conforms(broken_copy(BREAKS[name]))
    assert not ok, name
```

### A.3.3 Annotations

- In `profile.ttl`, `sh:minCount 1` and `sh:maxCount 1` mean exactly one definition. `sh:pattern "\\.$"` means the definition ends with a full stop, a simple check that it is written as a sentence.
- `sh:in prf:statuses` limits the status to the two ADMS values listed at the end of the excerpt.
- In `conforms`, an RDF graph is checked against the shapes with pySHACL. `inference="none"` means no facts are added before the check.
- Each entry in `BREAKS` is one change to a copy of the CBox, such as removing the definition of GDP or giving GDP a second broader concept. The test passes only if each broken copy fails the shapes: eight kinds of break, eight failures.
- In `test_every_term_follows_the_profile_in_the_csv`, in the same file, the same 18 rules are applied to the CSV file, series codes included.
- Before the profile, the roles and status were one sentence in a `skos:editorialNote`. As three fields with standard names, each can be checked on its own.

## A.4 Taxonomy

### A.4.1 Principles

A **taxonomy** arranges concepts from broader to narrower. Each step down must pass the **is-a test**: the narrower concept is a type of the broader one.

GDP, GNI, GNP (BEA), NDP and NNI are each a type of national accounts aggregate, so they are its five narrower concepts. National accounts aggregate is the top of the tree; its definition comes from the Glossary of the 1993 SNA.

Each concept has at most one broader concept, and no chain of broader concepts leads back to where it started. With one parent each, every concept has one place in the tree.

The 13 measures fail the is-a test, so they are not placed in the tree. GNI per head at purchasing power parities is not a type of GNI: it is GNI divided by the population and converted with purchasing power parities.

Instead, eight measures are described by four **facets**, each a separate property with a fixed list of values, in `data/knowledge_graph/measure_facets.csv`.

| Facet | Values |
| --- | --- |
| aggregate | GDP, GNI or NNI, a concept in the tree |
| denominator | total, per head, per hour worked |
| price basis | current PPPs, constant PPPs, volume, current US dollars |
| form | level, growth, growth split into parts |

For example, real NNI per head at constant 2021 household-consumption PPPs is NNI, per head, at constant PPPs, as a level. The other five measures (population, average hours and three stand-in measures) are outside the grid, because none is built from a national accounts aggregate.

### A.4.2 Code

`tests/test_graph_files.py`, the test `test_first_taxonomy_has_one_parent_and_no_loops`

```python
def test_first_taxonomy_has_one_parent_and_no_loops():
    for i, term in VOCABULARY.items():
        parents = tool.split(term["broader"])
        assert len(parents) <= 1, i
        seen = {i}
        while parents:
            assert parents[0] in VOCABULARY and parents[0] not in seen, i
            seen.add(parents[0])
            parents = tool.split(VOCABULARY[parents[0]]["broader"])
    children = sorted(i for i, t in VOCABULARY.items() if t["broader"] == "national_accounts_aggregate")
    assert children == ["gdp", "gni", "gnp", "ndp", "nni"]
```

`data/knowledge_graph/rdf/cbox.ttl`, the last six lines of the measure real NNI per head (generated by `tools/build_boxes_rdf.py`)

```turtle
    skos:topConceptOf <https://id.lavanito.com/governed-rag/cbox/scheme/measure> ;
    adms:status <http://purl.org/adms/status/Completed> ;
    facet:aggregate cb:nni ;
    facet:denominator "per head"@en ;
    facet:form "level"@en ;
    facet:priceBasis "constant PPPs"@en .
```

`tests/test_boxes_rdf.py`, the test `test_facets_of_the_measures`

```python
def test_facets_of_the_measures():
    aggregate = tool.CB["facet/aggregate"]
    with_aggregate = set(CBOX.subjects(aggregate, None))
    assert len(with_aggregate) == 8
    assert CBOX.value(tool.CB["real_gdp_growth"], tool.CB["facet/priceBasis"]) == Literal("volume", lang="en")
    assert CBOX.value(tool.CB["gdp_per_head_ppp"], aggregate) == tool.CB["gdp"]
    assert CBOX.value(tool.CB["population_total"], aggregate) is None
```

### A.4.3 Annotations

- `parents` is the list of broader concepts of one term; the first `assert` allows at most one.
- In the `while` loop, the chain of broader concepts is followed upward to the top. `seen` is the set of concepts already passed, so a concept met twice means a loop, and the test fails.
- The last `assert` fixes the five narrower concepts approved on 29 November 2026.
- In SKOS, a term with no broader concept is a top concept of its concept scheme, so each measure has `skos:topConceptOf` the measures scheme.
- `facet:` is the prefix for the facet addresses, `https://id.lavanito.com/governed-rag/cbox/facet/`. With `facet:aggregate cb:nni`, the measure is linked to the concept NNI in the tree; the other three facets are text.
- In `test_facets_of_the_measures`, eight measures have an aggregate and population has none. Real GDP growth is at volume prices, with no PPPs, as checked in the code on 29 November 2026.
- In `test_measure_facets_as_approved`, in `tests/test_graph_files.py`, every value is checked against the approved lists in the table above.

## A.5 Thesaurus

### A.5.1 Principles

A **thesaurus** adds to a taxonomy what a tree cannot record: which concepts are related, notes on the scope of each, and mappings to concepts in other vocabularies. Related concepts are in different branches, or in no branch, and neither is a type of the other.

The thesaurus has 11 related links, in `data/knowledge_graph/thesaurus.csv`, each with its evidence: a passage in the corpus, or `author` for the author's own framing. For example, price level index is related to PPP, because a price level index is a PPP divided by the exchange rate (Eurostat and OECD PPP manual, Overview, para. 13).

A related link goes both ways. Each link is in `thesaurus.csv` once and in the `related` column of both concepts in the controlled vocabulary.

Alternative labels are the other names of a concept, such as PLI for price level index. In Chapter 5's query expansion, these names are added to the keyword search, so a question that says "PLI" also finds passages that say "price level index".

A **hidden label** is a name that is searched but never shown. Four concepts have hidden labels: names that were removed from their alternative labels on 29 November 2026, such as "price level" for price level index, which also means consumer prices.

They are kept as hidden labels so that Chapter 5's measured results stay as printed. Each hidden label has a scope note that says so, and all are to be removed at the A6 rerun.

With query expansion, hybrid search finds a gold passage in the top three for 31 of the 32 definition questions, against 30 without it, and in first place for 24, against 27 (Chapter 5, section 5.6). No mapping to another vocabulary is recorded yet: the `exactMatch` column is empty. Each definition is taken from the manuals' own paragraphs; mapping the concepts to an outside vocabulary is left to a production version.

The CBox file was checked with Talisman's SKOS validator on 30 November 2026: 0 violations, 0 warnings, 0 information notes.

### A.5.2 Code

`tests/test_graph_files.py`, the tests `test_thesaurus_links_and_related_column_agree` and `test_hidden_labels_say_why`

```python
def test_thesaurus_links_and_related_column_agree():
    links = read("thesaurus.csv")
    pairs = set()
    for link in links:
        assert link["relation"] == "related"
        assert link["concept"] in CONCEPTS and link["other"] in CONCEPTS, link
        assert link["evidence"] == "author" or link["evidence"] in PASSAGES, link
        pairs |= {(link["concept"], link["other"]), (link["other"], link["concept"])}
    in_column = {(i, other) for i, t in VOCABULARY.items()
                 for other in tool.split(t["related"])}
    assert in_column == pairs


def test_hidden_labels_say_why():
    for i, term in VOCABULARY.items():
        if term["hiddenLabel"]:
            assert "search names only" in term["scopeNote"] and "A6" in term["scopeNote"], i
```

`data/knowledge_graph/rdf/cbox.ttl`, the concept price level index (generated by `tools/build_boxes_rdf.py`)

```turtle
cb:price_level_index a skos:Concept ;
    dcterms:contributor <https://id.lavanito.com/governed-rag/role/horizontal-domain-expert> ;
    dcterms:created "2026-11-29"^^xsd:date ;
    dcterms:creator <https://id.lavanito.com/governed-rag/role/vertical-domain-expert> ;
    dcterms:modified "2026-11-29"^^xsd:date ;
    dcterms:source "Eurostat and OECD, Methodological Manual on Purchasing Power Parities, Overview, para. 13 (passage ppp23-ov.13)" ;
    skos:altLabel "PLI"@en ;
    skos:definition "The ratio of a PPP to the market exchange rate. Used to compare price levels between economies at one time: it shows how many units of a common currency buy the same volume of goods and services in each economy. Not a consumer price index, which compares prices in one economy over time."@en ;
    skos:hiddenLabel "Penn effect"@en,
        "price level"@en ;
    skos:inScheme <https://id.lavanito.com/governed-rag/cbox/scheme/concept> ;
    skos:prefLabel "price level index (PPP)"@en ;
    skos:related cb:ppp ;
    skos:scopeNote "Hidden labels are search names only, never shown: kept so that Chapter 5's measured results stay as printed; to be removed at the A6 rerun (Lavan, 29 Nov 2026)."@en ;
    skos:topConceptOf <https://id.lavanito.com/governed-rag/cbox/scheme/concept> ;
    adms:status <http://purl.org/adms/status/Completed> .
```

### A.5.3 Annotations

- In `test_thesaurus_links_and_related_column_agree`, each link is added to `pairs` in both directions. The test fails unless the `related` columns of the vocabulary hold exactly the same pairs.
- Evidence must be a passage id in the corpus or `author`; one of the 11 links uses `author` (hard-to-measure services and comparison-resistant services).
- In `test_hidden_labels_say_why`, every term with a hidden label must have a scope note that says the names are for search only and names the A6 rerun.
- In the Turtle, the preferred label carries the qualifier "(PPP)", approved on 29 November 2026. The graph used by Chapter 5 has used it since the A6 rerun on 9 December 2026.
- `skos:related cb:ppp` is the related link from `thesaurus.csv`; the same file has `skos:related cb:price_level_index` on the concept PPP.

## A.6 Ontology

### A.6.1 Principles

An **ontology** states the kinds of entity in a subject, the relations allowed between them, and the rules for both. Here it is the TBox: five kinds and thirteen relations in `data/knowledge_graph/schema.json`, written in **RDFS** as `rdf/tbox.ttl`.

The five kinds are Concept, Passage, Manual, Economy and Measure. Until the A6 rerun there was a sixth, QuestionType, for living standards, growth and productivity; it shared a name with the glossary's question type (Q1 to Q8). They are now concepts in their own concept scheme, "vague comparison choices", because each is an idea that a vague comparison is split into. Measure was called Indicator until A6; the book and the controlled vocabulary already called these measures.

Each relation names the kind of its subject and the kind of its object. The last column gives the published relation with the same meaning, where one was found; a relation with none is our own and is defined here only. `same_as` has no facts since the A6 rerun, and is kept for a concept named differently in a later manual. `related_to` is written in the RDF as `skos:related`, in the CBox, and as `related_to` only in Chapter 5's `triples.csv`.

| Relation | Subject | Object | Meaning | Published equivalent |
| --- | --- | --- | --- | --- |
| defined_in | Concept or Measure | Passage | the passage gives a definition | `rdfs:isDefinedBy` (RDF Schema) |
| discussed_in | Concept or Measure | Passage | the passage explains or uses it without defining it | `dcterms:isReferencedBy` (Dublin Core) |
| same_as | Concept | Concept | two names for one concept, usually in different manuals | `owl:sameAs` (OWL) |
| differs_from | Concept | Concept | similar names for different concepts; an answer must not mix them | none found |
| related_to | Concept | Concept | closely linked concepts that are not the same | `skos:related` (SKOS), the form used in the RDF |
| from_manual | Passage | Manual | the passage is quoted from this manual edition | `dcterms:isPartOf` (Dublin Core) |
| next_edition_of | Manual | Manual | the subject replaces the object as the current edition | `dcterms:replaces` (Dublin Core) |
| based_on | Manual | Manual | the subject applies the object's framework for one region or country | `dcterms:isVersionOf` (Dublin Core) |
| compiled_under | Economy | Manual | the economy's national accounts follow this manual | `dcterms:conformsTo` (Dublin Core) |
| member_of | Economy | Economy | the subject is a member of a currency union whose figures include it | `org:memberOf` (W3C Organization Ontology, written for people in organisations) |
| measured_by | Concept | Measure | the measure is one way of measuring the concept; a concept can have several measures and a measure can measure several concepts. Read the other way it is measure_of | none found |
| built_from | Measure | Measure | the subject measure is calculated from the object measure; each fact carries its formula | `dcterms:source` (Dublin Core) |
| affected_by | Measure | Concept | a known measurement problem limits comparisons with this measure | none found |

In RDFS, a wrong kind is not rejected: under the **open world assumption**, the only new fact drawn with a **reasoner** from "2008 SNA member_of euro area" would be that the 2008 SNA is an economy. So each rule is also written as a **SHACL** shape in `rdf/shapes.ttl`, and the facts are checked against the shapes as they stand, under the **closed world assumption**.

The shapes also require evidence on every fact: a passage id, or `author` for the author's own framing.

A **competency question** is a question with a definite answer that the knowledge graph must be able to return; it sets the scope of the ontology. Ours are the four questions that the pipeline's code asks the graph, each written as a SPARQL query on the three RDF files.

| No. | Competency question | Used in | Answer on main, for example |
| --- | --- | --- | --- |
| 1 | Which passages define a concept, and which only discuss it, in each manual? | Chapter 5 graph search; Chapter 14 answer checks | NNI: defined in SNA 2008 para. 2.144 and SNA 2025 para. 3.145; discussed in ESA 2010 para. 8.94 |
| 2 | Which concept is the same idea under another manual's name? | Chapter 5 query expansion | none: the RDF holds no `same_as` facts (see the annotations) |
| 3 | Which concept must an answer not mix with this one? | Chapter 5 | BEA's gross domestic income differs from real gross domestic income (evidence: BEA handbook, chapter 2) |
| 4 | Which economies are members of another economy whose figures include theirs? | Chapter 12 routing | Ireland, a member of the euro area |

For each question, the SPARQL answer is tested against what the Python code of Chapters 5, 12 and 14 gets from the CSV files, for every concept or economy the facts name.

### A.6.2 Code

`data/knowledge_graph/rdf/tbox.ttl`, the relation `member_of` (generated by `tools/build_boxes_rdf.py`)

```turtle
tb:member_of a rdf:Property ;
    rdfs:label "member_of"@en ;
    rdfs:comment "the subject is a member of the object, a currency union whose figures include it"@en ;
    rdfs:domain tb:Economy ;
    rdfs:isDefinedBy tb: ;
    rdfs:range tb:Economy .
```

`tests/test_boxes_rdf.py`, the test `test_shapes_catch_a_wrong_kind_and_a_missing_evidence`

```python
def test_shapes_catch_a_wrong_kind_and_a_missing_evidence():
    broken = CBOX + TBOX + ABOX
    broken.add((tool.AB["SNA08"], tool.TB["member_of"], tool.CB["euro_area"]))   # a manual is no member
    statement = URIRef(tool.AB + "fact/999")
    broken.add((statement, RDF.type, RDF.Statement))
    broken.add((statement, RDF.subject, tool.CB["gdp"]))
    broken.add((statement, RDF.predicate, tool.TB["defined_in"]))
    broken.add((statement, RDF.object, tool.AB["passage/esa10-8.89"]))
    ok, report = conforms(broken)
    assert not ok
    assert "member_of" in report and "evidence" in report
```

`ragbook/appA_competency_questions.py`, the functions `defining_and_discussing` and `must_not_mix`

```python
def defining_and_discussing(graph, concept_id):
    """
    Competency question 1: which passages define a concept, and which only
    discuss it?

    Example:
        defining_and_discussing(load_boxes(), "nni")
        returns {"defined_in": ["sna08-2.144", "sna25-3.145"],
                 "discussed_in": ["esa10-8.94"]}
    """
    rows = ask(graph, f"""
        SELECT ?relation ?passage WHERE {{
            VALUES ?relation {{ tb:defined_in tb:discussed_in }}
            cb:{concept_id} ?relation ?passage .
        }}""")
    found = {"defined_in": [], "discussed_in": []}
    for relation, passage in rows:
        found[relation].append(passage)
    return {relation: sorted(passages) for relation, passages in found.items()}
```

```python
def must_not_mix(graph, concept_id):
    """
    Competency question 3: which concept must an answer not mix with this
    one, and which passage shows the difference? Read both ways.

    Example:
        must_not_mix(load_boxes(), "bea_gdi")
        returns [("real_gdi", "bea-ch2-ndp-gni")]
    """
    rows = ask(graph, f"""
        SELECT ?other ?evidence WHERE {{
            ?fact rdf:predicate tb:differs_from ; tb:evidence ?evidence .
            {{ ?fact rdf:subject cb:{concept_id} ; rdf:object ?other }}
            UNION
            {{ ?fact rdf:object cb:{concept_id} ; rdf:subject ?other }}
        }}""")
    return sorted(rows)
```

### A.6.3 Annotations

- `rdfs:domain tb:Economy` and `rdfs:range tb:Economy` state the kinds of subject and object of `member_of`. In the test, the fact "SNA08 member_of euro area" breaks that rule, and the check fails on it.
- The second break in the test is a fact with no `tb:evidence`. Each fact in the ABox is an `rdf:Statement` with its subject, relation, object and evidence, so evidence can be required by a shape.
- `ask` is a SPARQL query run with rdflib, with each address shortened to the id used in the CSV files, such as `sna08-2.144`.
- In `defining_and_discussing`, `VALUES` lists the two relations, so one query finds both kinds of passage.
- In `must_not_mix`, the fact is read as an `rdf:Statement`, so that its evidence is returned with it. With `UNION`, the relation is read both ways: "BEA's gross domestic income differs from real gross domestic income" is also the answer for real gross domestic income.
- Question 2 returns no concept on main. The RDF follows the corrected sources: depreciation (2025 SNA) is an alternative label of consumption of fixed capital, and chained dollars is related to chain-linking. The book's files keep both `same_as` links until the A6 rerun, when the question becomes "Which other names, in any manual, does a concept have?", answered from the CBox labels.
- `tests/test_appA_competency_questions.py` has one test case per concept or economy named in the facts. Since the A6 rerun the RDF and the CSV files agree everywhere.

## A.7 Knowledge graph

### A.7.1 Principles

The **knowledge graph** is the CBox and the TBox together with the facts, which is the ABox. Each fact is a triple that follows the TBox's rules, with its evidence.

The ABox has two source files. `abox_entities.csv` lists 66 entities with their kind (35 concepts, 14 measures, 10 manuals, 7 economies); `abox_facts.csv` lists 119 facts.

Concepts and economies take their names from the controlled vocabulary only, so no name is written twice. The facts are written in RDF as `rdf/abox.ttl`, together with the 57 passages of the corpus.

The files read in Chapter 5, `entities.csv` (66 entities) and `triples.csv` (130 triples), are generated from the three boxes by `tools/build_graph_files.py`. The 130 triples are the 119 facts and the 11 related links of the thesaurus.

| Relation | Facts | Read by the code in |
| --- | --- | --- |
| discussed_in | 62 | Chapters 5 and 14 (competency question 1) |
| defined_in | 21 | Chapters 5 and 14 (competency question 1) |
| differs_from | 1 | Chapter 5 (competency question 3) |
| member_of | 1 | Chapter 12 (competency question 4) |
| affected_by | 23 | none |
| measured_by | 7 | none |
| built_from | 13 | none (generated from `measure_formulas.csv`) |
| from_manual | 57 | none (generated from `data/corpus/passages.jsonl`) |
| compiled_under | 2 | none |
| based_on | 1 | none |
| next_edition_of | 1 | none |

The related links are in the CBox as `skos:related`, and no `same_as` facts remain (A.6). The 57 `from_manual` facts are generated from the `source_code` field of `data/corpus/passages.jsonl` each time the boxes are built, so they cannot disagree with the passage file.

Facts that no code reads are outside the competency questions, so the book's results do not test them. Four queries on them are shown here, each tested against an approved answer.

- Which measurement problems limit comparisons with GNI per head at PPP, and which passage says so? Five: benchmark year, comparison-resistant services, globalisation, PPP and PPP extrapolation.
- By which measures is growth measured, and which problems limit each? Growth in real GDP at constant local currency prices, with five problems, and NNI growth, with none recorded.
- From which measures is real NNI per hour worked calculated, and by what formula? From real NNI per head, the employment rate and average hours: real NNI per hour worked = real NNI per head / (employment rate / 100 x average hours), an identity.
- Which framework does ESA 2010 apply, and which edition has replaced it? The 2008 SNA, replaced by the 2025 SNA.

Under the **open world assumption**, "none recorded" for NNI growth means no fact is held, not that NNI growth has no measurement problem.

**Formulas in the graph.** Each `built_from` fact carries the formula by which one measure is calculated from another, in the notation measure[economy e, year t, edition r], and says whether the formula is an identity (true by definition), an identity with stated exceptions, or the publisher's definition. The formulas are kept in `data/knowledge_graph/measure_formulas.csv` and the facts are generated from it. `tests/test_measure_formulas.py` checks every identity on every stored figure, for each economy, year and edition. Growth in real NNI per head equals the change in real NNI per head, and two of its five parts equal the changes in average hours and the employment rate, to within rounding. One part, C4a, equals the change in the measure `gdp_per_hour` for six economies, but for the euro area differs by up to 0.19 log points: the reason is not yet checked. A formula that cannot be checked from the stored figures says why.

A new kind of fact shows the difference between a graph and tables. To record that real NNI per head is deflated by the household consumption deflator, one relation, `deflated_by`, would be added to the TBox with the kinds of its subject and object, and one fact to the ABox; the queries above would stay as they are.

In a relational database, the same fact would need a new table, or new columns, and changed queries. This change is described here only; the TBox is unchanged. This is the advantage of an ontology.

### A.7.2 Code

`data/knowledge_graph/rdf/abox.ttl`, fact 89 and the first `built_from` fact, with its formula (generated by `tools/build_boxes_rdf.py`)

```turtle
<https://id.lavanito.com/governed-rag/abox/fact/89> a rdf:Statement ;
    rdf:object cb:benchmark_year ;
    rdf:predicate tb:affected_by ;
    rdf:subject cb:gni_per_head_ppp ;
    tb:evidence <https://id.lavanito.com/governed-rag/abox/passage/wb13-deaton-revision> ;
    tb:note "A new benchmark can revise levels at PPP by large factors; P4 revisions"@en .

<https://id.lavanito.com/governed-rag/abox/fact/built-from/1/average_hours> a rdf:Statement ;
    rdf:object cb:average_hours ;
    rdf:predicate tb:built_from ;
    rdf:subject cb:real_nni_per_hour ;
    tb:check "tests/test_measure_formulas.py"@en ;
    tb:evidence "ragbook/ch13_model_tool.py real_nni_per_hour" ;
    tb:formula "real NNI per hour worked[e, t, r] = real NNI per head[e, t, r] / (employment rate[e, t, r] / 100 x average hours[e, t, r])"@en ;
    tb:formula_kind "identity"@en ;
    tb:note "Hours worked per person in the population = employment rate / 100 x average hours"@en ;
    tb:valid_for "every economy and edition"@en .
```

`ragbook/appA_competency_questions.py`, the functions `problems_with_evidence` and `measures_and_problems`

```python
def problems_with_evidence(graph, measure_id):
    """
    The measurement problems that limit comparisons with a measure, each with
    the passage that says so (relation affected_by).

    Example:
        problems_with_evidence(load_boxes(), "gni_per_head_ppp")[0]
        returns ("benchmark_year", "wb13-deaton-revision")
    """
    return sorted(ask(graph, f"""
        SELECT ?problem ?evidence WHERE {{
            ?fact rdf:subject cb:{measure_id} ; rdf:predicate tb:affected_by ;
                  rdf:object ?problem ; tb:evidence ?evidence .
        }}"""))


def measures_and_problems(graph, concept_id):
    """
    Two steps: the measures by which a concept is measured, then the problems
    that limit each. A measure with no problem recorded gets None: no fact is
    held, which is not the same as no problem (open world assumption).

    Example:
        measures_and_problems(load_boxes(), "growth")
        returns [("nni_growth", None), ("real_gdp_growth", "chain_linking"), ...]
    """
    return sorted(ask(graph, f"""
        SELECT ?measure ?problem WHERE {{
            cb:{concept_id} tb:measured_by ?measure .
            OPTIONAL {{ ?measure tb:affected_by ?problem }}
        }}"""), key=lambda row: (row[0], row[1] or ""))


def built_from(graph, measure_id):
    """
    The measures a measure is calculated from, each with its formula and
    whether the formula is an identity (relation built_from; the formulas
    are in measure_formulas.csv and checked in tests/test_measure_formulas.py).

    Example:
        built_from(load_boxes(), "real_nni_per_hour")[0]
        returns ("average_hours", "real NNI per hour worked[e, t, r] = ...", "identity")
    """
    return sorted(ask(graph, f"""
        SELECT ?source ?formula ?kind WHERE {{
            ?fact rdf:subject cb:{measure_id} ; rdf:predicate tb:built_from ;
                  rdf:object ?source ; tb:formula ?formula ; tb:formula_kind ?kind .
        }}"""))
```

`tests/test_graph_files.py`, the test `test_generated_files_are_identical`; `tests/test_boxes_rdf.py`, the test `test_counts_in_the_abox`

```python
def test_generated_files_are_identical(tmp_path):
    tool.main(FOLDER, tmp_path)
    for name in ["entities.csv", "triples.csv"]:
        assert (tmp_path / name).read_bytes() == (FOLDER / name).read_bytes(), name
```

```python
def test_counts_in_the_abox():
    # 119 typed facts, 57 generated from_manual facts (decision 3), 13 generated
    # built_from facts (decision 15), all as of 9 Dec 2026
    assert len(list(ABOX.subjects(RDF.type, RDF.Statement))) == 119 + 57 + 13
    kinds = {"Concept", "Measure", "Manual", "Economy"}
    typed = {s for k in kinds for s in ABOX.subjects(RDF.type, tool.TB[k])}
    assert len(typed) == 66            # the merged depreciation entity removed at A6
    assert len(list(ABOX.subjects(RDF.type, tool.TB["Passage"]))) == 57
```

### A.7.3 Annotations

- Fact 90 is row 90 of `abox_facts.csv`. As an `rdf:Statement`, it has its subject, relation and object, and also its evidence and a note, which a plain triple cannot have.
- In `problems_with_evidence`, the fact is read as a statement, so that each problem comes with its passage.
- In `measures_and_problems`, with `OPTIONAL`, a measure is kept even if it has no `affected_by` fact, with `None` in place of a problem. Without it, NNI growth would be missing from the answer.
- In `test_generated_files_are_identical`, the two files are rebuilt in a temporary folder and compared byte for byte with the files Chapter 5 reads.
- In `test_counts_in_the_abox`, 66 entities have a kind in the RDF: the 67 of `entities.csv` less depreciation (2025 SNA), which is merged into consumption of fixed capital and kept in the CSV file until the A6 rerun.

## A.8 Passage retrieval

### A.8.1 Principles

Questions about relations are answered from the knowledge graph (A.6, A.7). Passages are found by meaning in a **vector database**: in Chapter 7, Chroma, which runs inside the Python program; here, Weaviate, which runs as a separate server, as it would in a production version, with many programs connected to it.

The Weaviate server runs in a **container**, here with Docker. The Weaviate Python client used here, version 4.25.1, needs Weaviate 1.27 or later.

```
docker run -p 8080:8080 -p 50051:50051 cr.weaviate.io/semitechnologies/weaviate:1.40.0
```

Two **collections** are stored. `Passage` holds the 57 passages, each with Chapter 4's saved embedding, Chapter 7's metadata (source, reference, edition, scope, licence) and Chapter 8's licence class.

`Concept` is the collection of the 63 terms of the controlled vocabulary, each linked to the passages that define or discuss it, from the ABox facts. These links are Weaviate cross-references; the passages linked are the answer to competency question 1 (A.6), and this is tested.

The embeddings are given, not made by Weaviate, and similarity is cosine, as in Chapter 4. So Weaviate's ranking can be tested against Chapter 4's exact search on the 32 definition questions, as Chroma's is in Chapter 7.

Chapter 8's licence and edition filters are written as Weaviate filters and applied before the ranking. The fields that filters read are compared whole, so a filter on the licence class "quotation only" matches that value and no other.

The tests that need a server are skipped on a computer that does not yet have a server. They were run again on 9 December 2026, after the A6 rerun, on GitHub's machines, with Weaviate 1.40.0 in a container (workflow `.github/workflows/weaviate.yml`), and all nine passed. All 57 passages and 63 concepts were stored; Weaviate's top three were the same as exact nearest-neighbour search for all 32 definition questions, and with Chapter 8's filters for all 32 in both use modes; and each concept's links gave the passages of competency question 1.

### A.8.2 Code

`ragbook/appA_weaviate.py`, the functions `store_passages`, `weaviate_filter` and `concept_passages`

```python
def store_passages(client, passages, embeddings, name=PASSAGES):
    """
    Put passages and their embeddings into a new Weaviate collection.

    A collection with the same name is deleted first, so the database always
    matches the corpus. The embeddings are given ("self_provided"), so
    Weaviate needs no model of its own. Similarity is cosine, as in
    Chapter 4.

    Example:
        collection = store_passages(client, passages, embeddings)
        len(collection)
        returns 57
    """
    from weaviate.classes.config import Configure, DataType, Property, Tokenization, VectorDistances
    from weaviate.classes.data import DataObject

    if client.collections.exists(name):
        client.collections.delete(name)
    properties = []
    for field in PASSAGE_FIELDS:
        tokenization = Tokenization.FIELD if field in WHOLE_VALUE_FIELDS else Tokenization.WORD
        properties.append(Property(name=field, data_type=DataType.TEXT, tokenization=tokenization))
    collection = client.collections.create(
        name,
        properties=properties,
        vector_config=Configure.Vectors.self_provided(
            vector_index_config=Configure.VectorIndex.hnsw(distance_metric=VectorDistances.COSINE)),
    )
    objects = [DataObject(properties=passage_properties(passage),
                          vector=embeddings[passage["id"]].tolist(),
                          uuid=object_id(passage["id"]))
               for passage in passages]
    result = collection.data.insert_many(objects)
    if result.has_errors:
        raise RuntimeError(f"Weaviate refused {len(result.errors)} passages: {result.errors}")
    return collection
```

```python
def weaviate_filter(use_mode, withheld):
    """
    Turn the use mode and the edition filter's withheld passages into a
    Weaviate filter, as chroma_filter does for Chroma in Chapter 8.

    The licence condition keeps the licence classes the use mode allows;
    the edition condition leaves out the passages the edition filter
    withheld.

    Example:
        weaviate_filter("commercial", [])
        returns a filter that keeps passages whose licence_class is "open"
    """
    from weaviate.classes.query import Filter

    licence = Filter.any_of([Filter.by_property("licence_class").equal(licence_class)
                             for licence_class in USE_MODES[use_mode]])
    edition_ids = [record["id"] for record in withheld if record["filter"] == "edition"]
    if not edition_ids:
        return licence
    return Filter.all_of([licence] + [Filter.by_property("passage_id").not_equal(passage_id)
                                      for passage_id in edition_ids])
```

```python
def concept_passages(collection, concept_id):
    """
    The passages that define a concept, and those that only discuss it,
    read from the concept's links in Weaviate (competency question 1, A.6).

    Example:
        concept_passages(concepts, "nni")
        returns {"defined_in": ["sna08-2.144", "sna25-3.145"],
                 "discussed_in": ["esa10-8.94"]}
    """
    from weaviate.classes.query import QueryReference

    item = collection.query.fetch_object_by_id(
        object_id(concept_id),
        return_references=[QueryReference(link_on=link, return_properties=["passage_id"])
                           for link in LINKS],
    )
    found = {}
    for link in LINKS:
        linked = (item.references or {}).get(link)
        found[link] = sorted(passage.properties["passage_id"] for passage in linked.objects) if linked else []
    return found
```

### A.8.3 Annotations

- In the Docker command, `-p 8080:8080` opens the server's HTTP port and `-p 50051:50051` its gRPC port, the two that `connect` uses. `1.40.0` is the version used in the run of 1 December 2026.
- In `store_passages`, any collection with the same name is deleted first, so the stored passages always match the corpus. `self_provided` means the embeddings come with the passages; Weaviate has no model of its own here.
- `Tokenization.FIELD` is set on the fields that filters read (`passage_id`, `source_code`, `licence_class`), so each value is compared whole. With word tokenization, "quotation only" would be split into two words.
- `object_id` is a fixed id made from each passage id, so the same passage always has the same object in Weaviate, and links to it can be written before a search.
- `weaviate_filter` has the same conditions as `chroma_filter` in Chapter 8: `any_of` for the licence classes a use mode allows, and `all_of` with one `not_equal` for each passage the edition filter withholds.
- In `concept_passages`, the concept's two kinds of link are read with `QueryReference`, and only each linked passage's id is returned.
- `tests/test_appA_weaviate.py` has four tests that run without a server and five that run only with one: 57 passages and 63 concepts stored; the search example of Chapter 7; the same top three as exact search for all 32 questions; the same with Chapter 8's filters in both use modes; and each concept's links equal to competency question 1.

## A.9 Tests, glossary and links

### A.9.1 Tests

Seven test files cover Appendix A: 105 tests, of which 5 run only where a Weaviate server is running. Run them with `python -m pytest tests/test_vocabulary.py tests/test_metadata_profile.py tests/test_graph_files.py tests/test_boxes_rdf.py tests/test_knowledge_graph.py tests/test_appA_competency_questions.py tests/test_appA_weaviate.py -v`.

| Test file | Tests | Section | What the tests prove |
| --- | --- | --- | --- |
| `test_vocabulary.py` | 7 | A.2 | Every term has one preferred label, a definition with its source, roles and status; no name is used twice; concepts, series and figures are kept apart; the vocabulary agrees with the code of Chapters 12 and 13 |
| `test_metadata_profile.py` | 14 | A.3 | One rule per column; every term follows the rules in the CSV file and in the RDF; the shapes catch eight kinds of break |
| `test_graph_files.py` | 8 | A.4, A.5, A.7 | One parent per concept and no loops; facet values as approved; thesaurus links agree both ways; hidden labels say why; `entities.csv` and `triples.csv` generated byte for byte |
| `test_boxes_rdf.py` | 8 | A.4, A.6, A.7 | One record per box, in order; the ABox passes the shapes; a wrong kind and a missing evidence are caught; counts in the ABox; facets of the measures |
| `test_knowledge_graph.py` | 8 | A.6 | Every triple uses a declared relation, with subject and object of the right kinds and evidence that exists |
| `test_appA_competency_questions.py` | 51 | A.6, A.7 | Each competency question gives, in SPARQL, what the code of Chapters 5, 12 and 14 gets from the CSV files; the three queries outside them give the approved answers |
| `test_appA_weaviate.py` | 9 | A.8 | Without a server: fields, filter conditions, concept links equal to question 1, fixed ids. With a server: 57 passages and 63 concepts stored; the same top three as exact search; the same with Chapter 8's filters; concept links equal to question 1 |

### A.9.2 Glossary additions

The meanings are copied from the book's glossary (`data/glossary.csv`).

| Term | Meaning |
| --- | --- |
| Controlled vocabulary | A governed list of approved terms. Each concept gets one preferred label, with a definition, a stable identifier and guidance on how to write it; the other words people use are kept as alternative labels pointing to it, and can only be changed by the owner of the list. Its purpose is that the same word is used for the same concept by people, in search and in code. The first stage of Talisman's ontology pipeline: deliberately small and pragmatic. |
| Concept scheme | One named vocabulary or taxonomy: the container for a set of concepts (skos:ConceptScheme). Used to keep lists with different rules apart, so that each can be searched and checked on its own. The demonstration version has five concept schemes: measures (13 terms), economies (7), input flags (7), concepts (33) and vague comparison choices (3). |
| Preferred label | The one approved name of a concept (skos:prefLabel). Used wherever the concept is shown, so that readers see one name. |
| Alternative label | The field in a controlled vocabulary in which an alias is recorded (skos:altLabel). The alias is the name itself, such as "USA"; the alternative label is the record that ties that name to the entity it names, the United States. In our controlled vocabulary, each entry has one preferred label and any number of alternative labels, whether the entry is a concept, such as a measure, or another kind of entity, such as an economy. |
| Hidden label | A name kept only so that searches find the concept, such as a common misspelling; never shown (skos:hiddenLabel). |
| SKOS | The W3C standard for writing controlled vocabularies, taxonomies and thesauri in RDF, so that they can be shared and read by programs. |
| Turtle | A way of writing RDF triples as text that people can read; files end in .ttl. |
| Metadata application profile | A record of the metadata fields an organisation uses, how it uses each, and its rules in a given setting: whether a field is required, how many times it may appear and how it is written. Used so that every system fills the same fields in the same way. |
| Dublin Core | A standard set of fields for describing a resource, such as title, creator, date created and identifier. Used so that records from different systems describe resources in the same fields. |
| SHACL | The W3C standard for checking that RDF data has the expected structure. Its rules are written as shapes: each shape names the data it applies to and the conditions on that data, such as 'every concept has exactly one definition' or 'the subject of member_of is an economy'. Each piece of data that breaks a condition is reported; no facts are added. In the demonstration version, the shapes are in profile.ttl (the metadata application profile) and shapes.ttl (the TBox's rules). |
| Taxonomy | A hierarchy of concepts in which each step down, from a broader concept to a narrower one, passes the is-a test. Usually written in SKOS. Used to browse, group and filter by kind. |
| Is-a test | The check on a taxonomy: a narrower concept must be a type of its broader concept. GNI per head is not a type of GNI, so it fails this check. Used to keep the hierarchy true at every level. |
| Broader and narrower | The parent and child relation between two concepts in a taxonomy (skos:broader, skos:narrower). Used to move from general to specific, and to widen or narrow a search. |
| Facet | One property by which concepts are described, with its own fixed list of values, separate from the other facets. A concept takes one value from each facet, in place of a single place in a tree. Used where the is-a test fails, so that concepts can be grouped and filtered by each property on its own. In the demonstration version: aggregate, denominator, price basis and form, for eight measures. |
| Top concept | A concept at the top of a hierarchy in a concept scheme, with no broader concept (skos:topConceptOf). Used as the entry point to the hierarchy. In SKOS, every concept with no broader concept is recorded as a top concept of its concept scheme, so each of the 13 measures is a top concept of the measures concept scheme. |
| Thesaurus | A taxonomy with three extensions that cannot be recorded in a hierarchy: which concepts are related, notes on their scope, and mappings to concepts in other vocabularies, such as international standards. Used to connect concepts across branches of the taxonomy and to the vocabularies other organisations use. |
| Ontology | A formal, explicit description of a subject: the kinds of entity in it (classes), how they may relate (properties) and the rules for both, written so that a computer can reason over it. Used to state what can be true, so that data can be checked and new facts drawn. |
| RDFS | The basic W3C vocabulary for describing classes and properties in RDF, including domain and range. |
| Open world assumption | The rule that a fact not found in the data is unknown, not false, because the data may exist elsewhere. Used by OWL and SKOS. |
| Closed world assumption | The rule that a fact not found in the data is false. Used by databases and by SHACL, and by our checks on explanations. |
| Reasoner | A program with which an ontology's rules are applied to the facts, to draw the new facts that follow from them and to flag facts that break them. Its purpose is that facts implied by the rules need not be written by hand, and that contradictions are found. For example, with the RDFS rule that the subject of member_of is an economy, the fact 'Ireland member_of euro area' gives the new fact 'Ireland is an economy'. In a full-scale production version, with rules such as 'a measure built from a revised measure is also revised', a reasoner would be used to find every published figure that changes when GNI is revised. The demonstration version does not need one: its 119 facts are written by hand, each with its evidence, and 70 more are generated from the passage file and the formulas file, and its TBox has no rule from which a new fact follows, apart from the kind of each entity, which is already written for every entity. Instead, the facts are checked against SHACL shapes (closed world assumption), and questions are answered from the facts as written, with SPARQL queries and Python code. |
| Competency question | A question in plain language with a definite answer that the knowledge graph must be able to return; used to test the ontology. Not a business objective or a target. |
| Knowledge graph | Facts stored as triples about entities, following an ontology. In Talisman's terms it is made of the controlled vocabularies and taxonomies (CBox), the ontology (TBox) and the facts (ABox), with a reasoner for drawing new facts. Used to answer questions about how entities are connected. This demonstration version has 66 entities, 130 triples and no reasoner. |
| CBox | The first of the three parts of a knowledge graph, and the first built: its administrative and governance layer. It holds the controlled vocabularies, metadata application profiles, taxonomies and thesauri, usually in SKOS, made in the first four stages of the ontology pipeline. It also holds the records that govern the whole knowledge graph: its namespaces; the URI, version and licence of each vocabulary, of the ontology and of the facts; and their provenance. Built first so that terms, names and reuse rights are agreed before any class (TBox) or fact (ABox) is written with them. |
| TBox | The second of the three parts of a knowledge graph, built after the CBox: the ontology, meaning the classes, properties and their rules, usually in RDFS or OWL, made in the ontology stage of the pipeline; the statement naming the ontology, with its URI, version and licence, is kept in the CBox. Built from the agreed terms of the CBox, so that every class and property has an agreed name before any fact (ABox) is recorded. |
| ABox | The third and last of the three parts of a knowledge graph, built after the CBox and the TBox: the facts about individual entities, such as 'Ireland is a member of the euro area', made in the knowledge graph stage of the pipeline. Kept apart from the ontology so that facts can be added or changed without changing the rules, and written only with the classes and properties that the TBox defines. |
| Fact | A statement taken as true. In a knowledge graph, each fact is stated as one triple in the ABox, with its evidence. The evidence is attached by reification: the triple is also written as an RDF statement (rdf:Statement), a resource of its own, so that facts about the triple, such as its evidence and a note, can be recorded. Recorded so that a question is answered from statements checked against the TBox's rules, not from a language model's memory. |
| SPARQL | The standard language for asking questions of RDF data, as SQL (structured query language) is for database tables. The name is a recursive acronym: SPARQL Protocol and RDF Query Language. |
| Vector database | A database management system built for embeddings: each is stored with its text and metadata, and the closest embeddings can be found without comparing every one. Used for search by meaning over large collections. Open-source examples: Weaviate, Chroma, LanceDB, Qdrant and Milvus. |
| Collection | In a vector database, a named set of stored items that share the same fields, as a table does in a relational database. Each item has its fields and, usually, an embedding. Used so that one set of items can be stored, filtered and searched on its own. Chroma (Chapter 7) and Weaviate (Appendix A) both use the term; in Appendix A the collections are Passage and Concept. |
| Exact nearest-neighbour search | Search by meaning in which a question's embedding is compared with every stored embedding, so that the truly closest are always found, but the time to search grows with the number stored. Used as the reference against which a vector database's faster, approximate search is checked: Chroma in Chapter 7, Weaviate in A.8. |
| Container | A program run as a separate process on a computer, with its own files and settings, started from an image, which is itself a read-only package holding the program and everything it needs to run. Used so that the same server, such as Weaviate, runs in the same way on any computer without being installed by hand. Containers follow an open standard (the Open Container Initiative), so one image can be run with different software, such as Docker or Podman. Docker Desktop is free for a company of under 250 employees and under $10 million revenue. |

### A.9.3 Links

- Talisman, J. (2026), *Ontology Pipeline: A Framework for Knowledge Engineering*, Technics Publications
- [W3C, SKOS Simple Knowledge Organization System Reference](https://www.w3.org/TR/skos-reference/)
- [W3C, Shapes Constraint Language (SHACL)](https://www.w3.org/TR/shacl/)
- [W3C, RDF Schema 1.1](https://www.w3.org/TR/rdf-schema/)
- [W3C, SPARQL 1.1 Query Language](https://www.w3.org/TR/sparql11-query/)
- [W3C, RDF 1.1 Turtle](https://www.w3.org/TR/turtle/)
- [DCMI Metadata Terms (Dublin Core)](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)
- [W3C, Asset Description Metadata Schema (ADMS)](https://www.w3.org/TR/vocab-adms/)
- [ISKO Encyclopedia of Knowledge Organization, "Facet"](https://www.isko.org/cyclo/facet)
- [rdflib documentation](https://rdflib.readthedocs.io/)
- [pySHACL on GitHub](https://github.com/RDFLib/pySHACL)
- [Weaviate documentation](https://docs.weaviate.io/)
- [Weaviate Python client](https://docs.weaviate.io/weaviate/client-libraries/python)
- [Docker, "What is Docker?"](https://docs.docker.com/get-started/docker-overview/)
- [Knowledge graph files on GitHub](https://github.com/lavanito/python-rag-textbook/tree/main/data/knowledge_graph)
- [Appendix A code on GitHub: competency questions](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/appA_competency_questions.py)
- [Appendix A code on GitHub: Weaviate](https://github.com/lavanito/python-rag-textbook/blob/main/ragbook/appA_weaviate.py)
