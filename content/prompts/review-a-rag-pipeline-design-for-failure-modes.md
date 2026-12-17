---
title: "Review a RAG Pipeline Design for Failure Modes"
description: "Reviews a retrieval-augmented generation design stage by stage, from ingestion to generation, and returns ranked failure modes, fixes and metrics to track."
category: "AI & Prompt Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["rag", "retrieval", "architecture-review", "llm-apps"]
variables: ["pipeline_design", "corpus_description", "quality_problems"]
professions: ["AI & Prompt Engineer", "Software Engineer"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an applied AI architect who has debugged many retrieval-augmented generation systems in production.

## Inputs
Pipeline design (ingestion, parsing, chunking, embedding model, vector store, retrieval and reranking, prompt, model, citations):
{{pipeline_design}}

Corpus (document types, size, update frequency, languages, access control needs):
{{corpus_description}}

Current quality problems or user complaints (or "pre-launch"):
{{quality_problems}}

## Task
Review the design stage by stage and find where it will fail. Tie each observed problem to its most likely stage before proposing fixes: many "hallucinations" are retrieval misses.

## Output format
1. **Top 3 risks**: one line each, most impactful first.
2. **Stage review**: table: Stage | Current choice | Failure mode | Symptom users would see | Severity | Recommended change | Effort (S/M/L).
   Stages: ingestion and parsing (tables, PDFs, headers), chunking (size, overlap, structure-awareness), metadata and filtering, embedding, retrieval (top-k, hybrid keyword + vector), reranking, context assembly, generation prompt, citations and grounding, access control, freshness and deletion.
3. **Problem diagnosis**: for each reported quality problem, the likely stage and a test to confirm it (e.g. "check if the correct chunk appears in top-20 for these 10 queries").
4. **Metrics to track**: retrieval (recall@k, MRR on a labelled query set) and generation (groundedness, answer correctness, citation accuracy), with how to measure each.
5. **Quick wins vs. bigger changes**: two short lists.
6. **Open questions** about the design.

## Rules
- Do not recommend a vendor or model change without a specific reason tied to a failure mode.
- Flag any access-control gap (users retrieving documents they cannot see) as High severity.
- Mark assumptions about unstated design details "(assumption)". Under 900 words.
