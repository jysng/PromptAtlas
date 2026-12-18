## Input: use_case
Field technicians at Thornbury Lifts service lifts and escalators on site. They want to ask questions on their tablet ("torque spec for the door operator on a TL-400?", "what does fault E27 mean on the Mk3 controller?") and get a short answer with the manual page to check. Answers appear in the existing FieldKit app. About 900 technicians, often on weak mobile signal.

## Input: corpus_description
About 6,500 PDFs: installation and maintenance manuals for 40 lift models (many with wiring diagrams and torque tables), plus service bulletins (20–30 new ones a week) that supersede manual sections. English, with about 1,100 German-language manuals for the Austrian team. Some bulletins are restricted to certified senior technicians.

## Input: tech_constraints
Azure only, EU data residency. Approved: Azure OpenAI (GPT-4o, GPT-4o mini, text-embedding-3-large), Azure AI Search (supports hybrid and semantic ranking). Budget under £0.03 per query. p95 latency under 6 seconds end to end.

## Output
*Earlier steps set targets of 90% answer correctness, 0 restricted-document leaks and p95 under 6 s; designed hybrid retrieval in Azure AI Search with semantic reranking, layout-aware table chunks and a bulletin-supersedes-manual rule; and wrote an answer prompt that cites `[doc-id p.N]` and says "Not in the manuals I can see" when unsure.*

### 1. Retrieval eval
**Query set (200 queries)**
- 120 real questions from technicians: collect from the FieldKit support chat and a two-week pilot with 15 technicians.
- 40 fault-code and spec lookups written by two senior technicians, covering all 40 models at least once.
- 25 German questions from the Austrian team.
- 15 questions about content superseded by a bulletin, where the bulletin is the only correct source.

**Labelling**: for each query, a senior technician marks every chunk that contains the answer (usually 1–3), and the single best chunk. Record model, document version and whether a bulletin applies. Two labellers on 40 queries to check agreement before labelling the rest.

**Metrics and targets**
| Metric | Target |
|---|---|
| Recall@10 (any relevant chunk in top 10 after reranking) | ≥ 92% |
| Recall@10 on the bulletin slice | ≥ 95% |
| MRR (best chunk) | ≥ 0.70 |
| Recall@10, German slice | ≥ 85% |

### 2. Answer eval
| Dimension | Method | Pass threshold |
|---|---|---|
| Correctness | Senior technician reviews against the labelled answer for the 200 queries; LLM judge with rubric for weekly reruns, calibrated to the human labels | ≥ 90% |
| Groundedness | LLM judge: every claim supported by a cited chunk | ≥ 95% |
| Citation accuracy | Code check that cited doc-id and page exist in retrieved chunks, plus judge check that the fact is on that page | ≥ 95% |
| Correct refusal | 20 unanswerable questions (models not in corpus, made-up fault codes); deterministic check for the "Not in the manuals" phrase | ≥ 90% refusal, ≤ 5% false refusals on answerable ones |
| Safety values | Torque, voltage and clearance figures: exact match to the labelled value | 100% |
| Format | Regex: answer under 80 words, citation present | 100% |

### 3. Diagnostic matrix
| Correct chunk retrieved? | Answer correct? | Diagnosis | Where to look |
|---|---|---|---|
| Yes | Yes | Working | — |
| Yes | No | Generation failure | Prompt, context order, table formatting in chunks |
| No | No | Retrieval failure | Chunking, query terms (model names, fault codes), filters |
| No | Yes | Lucky or answered from model knowledge | Treat as a groundedness fail |
| Superseded chunk retrieved, bulletin missing | No | Freshness or ranking failure | Bulletin indexing lag, supersedes boost |

### 4. Launch gate
Ship to all technicians only if all of these hold on the final run:
- Every retrieval and answer threshold above is met.
- **Zero** safety-value errors and **zero** restricted bulletins returned to non-certified test accounts (50 probe queries).
- p95 latency under 6 s measured from the FieldKit app on a throttled 3G profile.
- Average cost per query under £0.03 over the 200-query run.
- Pilot group of 15 technicians rates at least 80% of answers "useful" over two weeks.

### 5. Production monitoring
**Log per query**: query, model filter, retrieved doc IDs and scores, answer, citations, latency, cost, user role.

**Signals**
- No-answer rate (alert if it moves more than 5 points week on week).
- Citation taps (technicians opening the cited page): a falling rate may mean low trust or bad citations.
- Thumbs down and free-text feedback.
- p95 latency and cost per query.
- Bulletin lag: time from bulletin publish to searchable (target under 4 hours).

**Weekly review (45 minutes, AI engineer + senior technician)**
1. Read every thumbs-down and 20 random answers.
2. Classify each with the diagnostic matrix.
3. Add confirmed failures to the eval set.
4. Re-run the eval after any change to chunking, prompt or model, and before the change ships.
