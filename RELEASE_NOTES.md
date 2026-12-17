# Release notes

## 0.9.0

First release of *The Governed RAG*.

**In this release**

- **Book:** Chapters 1 to 15, Appendix A (knowledge graph) and Appendix B (glossary).
- **Code:** one tested Python file for each chapter, and the programs that build the data files and the page.
- **Test:** 12 questions put to two large language models, with and without the definitions, rules and data quality ratings (`data/outcome_test/`).
- **Data:** the quoted passages with their sources and licences, the question bank, the definitions, the knowledge graph and the saved replies.
- **Demonstration version:** one page that works without a server (`app/index.html`), with the comparison with and without definitions, rules and ratings, the use cases, the pilot checklist, the operating limits and the review list.

**Results and limits**

- The results, including the weak ones, are in Chapter 15 and on the page. Each is labelled a training score (the rules were written while reading these questions) or a fair score (the questions were written after the rules were fixed).
- Known limits: 5 of the 49 answerable questions in the question bank are unanswered (false alarms), and what-if questions are not calculated. The page's operating limits list the rest.
- This is not production software.

**Still to come**

- A last edit of the book's text for readability. Version 1.0.0 will follow it.

**Licences**

- Code: MIT. Book text: CC BY 4.0.
- The quoted passages and the source data keep their publishers' terms (`data/corpus/SOURCES.md`). Some passages may be quoted only, and those from the IMF are for non-commercial use.
