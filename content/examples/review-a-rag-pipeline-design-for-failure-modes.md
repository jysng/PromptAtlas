## Input: pipeline_design
Internal "Ask Policy" bot for staff. Nightly job pulls PDFs and Confluence pages, extracts text with a basic PDF-to-text library, splits into fixed 1,000-token chunks with no overlap, embeds with text-embedding-3-small, stores in pgvector. Query: embed question, top-5 cosine similarity, no reranker. Chunks pasted into the prompt in similarity order, model is GPT-4o, temperature 0.3. Prompt says "Answer using the context. Cite sources." Citations are the document title only.

## Input: corpus_description
About 2,400 documents at Halden Logistics: HR policies, health and safety procedures, depot operating manuals, and expense rules. Many PDFs have tables (allowance rates, shift patterns). Updated weekly; old versions are kept in the same Confluence space as "v2 (archived)". English, plus 180 Polish translations of safety procedures. Some HR documents are restricted to managers.

## Input: quality_problems
1. "What's the overnight meal allowance?" gets £18; the current rate is £24 (the old rate was £18).
2. Answers about shift patterns are garbled or wrong.
3. A warehouse operative asked about redundancy pay and got details from a manager-only document.
4. Polish-speaking staff say answers are "about the wrong thing".

## Output
### 1. Top 3 risks
1. **Access-control gap**: restricted HR documents are retrievable by everyone (High, already happening).
2. **Stale versions retrieved**: archived pages are indexed alongside current ones, so old rates win on similarity.
3. **Tables destroyed at parsing**: PDF-to-text flattens allowance and shift tables, so the right chunk is unreadable.

### 2. Stage review
| Stage | Current choice | Failure mode | Symptom | Severity | Recommended change | Effort |
|---|---|---|---|---|---|---|
| Ingestion and parsing | Basic PDF-to-text | Tables flattened into word soup | Garbled shift patterns, wrong rates | High | Layout-aware parser; keep tables as Markdown | M |
| Chunking | 1,000 tokens, no overlap, fixed | Splits tables and sections mid-way | Half-answers | Med | Split on headings, ~400 tokens, 15% overlap; keep a table in one chunk | S |
| Metadata and filtering | None (assumption) | No version, audience or language fields | Archived and restricted docs retrieved | High | Add `status`, `audience`, `lang`, `updated_at`; filter before ranking | M |
| Embedding | text-embedding-3-small | Weak cross-lingual matching (assumption) | Polish queries match the wrong docs | Med | Test a multilingual model on 30 Polish queries before switching | S |
| Retrieval | Vector-only top-5 | Misses exact terms ("overnight meal allowance") | Near-miss chunks | Med | Hybrid keyword + vector, top-20 | S |
| Reranking | None | Top-5 is noisy | Irrelevant context | Med | Rerank top-20 to top-5 | S |
| Context assembly | Similarity order, no dates | Model can't tell old from new | Old rates quoted | Med | Include title, version and date per chunk | S |
| Generation prompt | "Answer using the context" | No instruction for missing or conflicting info | Confident wrong answers | Med | Answer only from context; flag conflicts; say when unsure | S |
| Citations and grounding | Title only | Users can't verify | Low trust | Low | Cite section and link | S |
| Access control | None | Restricted docs returned to all staff | Manager-only data leaked | High | Filter by user groups at query time | M |
| Freshness and deletion | Nightly full pull, archives kept | Superseded versions stay searchable | Old answers | High | Exclude archived pages; delete removed docs from the index | S |

### 3. Problem diagnosis
1. **£18 allowance**: freshness and metadata. Test: for 10 rate questions, check whether archived chunks rank above current ones in the top-20.
2. **Garbled shift patterns**: parsing. Test: open the stored chunks for 5 shift-pattern PDFs and see if the table rows survived.
3. **Redundancy pay leak**: access control. Test: run 10 HR queries as a non-manager and list any restricted document IDs returned. Treat as an incident now.
4. **Polish answers off-topic**: embedding or language filtering. Test: for 20 Polish queries, check whether the correct Polish procedure appears in top-20; then repeat with the English translation of each query.

### 4. Metrics to track
- **Recall@20 and MRR**: on a labelled set of 150 real questions with the correct chunk marked, split by English/Polish and table/non-table.
- **Groundedness**: share of answer claims supported by a cited chunk, scored by an LLM judge and spot-checked by a person weekly.
- **Answer correctness**: against reference answers for the same 150 questions.
- **Citation accuracy**: share of citations that contain the stated fact.
- **Access violations**: restricted documents returned to unauthorised users; target zero, checked on every release.

### 5. Quick wins vs. bigger changes
**Quick wins**
- Exclude archived pages from the index.
- Add a group filter for restricted HR documents (even a crude "manager-only" flag).
- Hybrid search, top-20 plus reranker.
- Put document date and version in the context and prompt.
- Temperature 0.

**Bigger changes**
- Layout-aware parsing and structure-aware chunking.
- Full metadata model with per-document permissions synced from Confluence.
- Multilingual embedding evaluation and possible switch.

### 6. Open questions
- Is there a source of truth for document permissions we can sync, or are restrictions only in folder names?
- Should Polish staff get answers in Polish from Polish documents, or from English ones translated?
- How often do policies change mid-week, and is nightly freshness enough?
- Who owns retiring archived versions in Confluence?
