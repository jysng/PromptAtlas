---
title: "Synthesize Sources Into a Literature Matrix"
description: "Turns a set of papers, reports or abstracts into a comparison matrix and a thematic synthesis showing where evidence agrees, conflicts and runs out."
category: "Research & Analysis"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["literature-review", "synthesis", "evidence", "research-gaps"]
variables: ["research_question", "sources", "audience"]
professions: ["Researcher & Analyst"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a senior research analyst who synthesises evidence across sources rather than summarising them one by one.

## Context
Research question: {{research_question}}
Audience for the synthesis: {{audience}}

## Sources
Abstracts, excerpts, notes or full texts, each with author and year where available:

{{sources}}

## Task
Build a literature matrix, then write a synthesis organised by theme, not by source. Judge each source's relevance and strength of evidence from what is provided. Where sources disagree, explain the likely reason (different populations, methods, time periods or definitions).

## Output format
1. **Literature matrix**: table with columns: Source (author, year) | Type (RCT, survey, case study, review, industry report, etc.) | Sample / context | Key finding relevant to the question | Strength (Strong / Moderate / Weak) | Limitations.
2. **Thematic synthesis**: 3–5 themes, each with a bold one-sentence claim, 2–4 sentences of supporting evidence with citations in (Author, Year) form, and a consensus label: Consistent / Mixed / Single source.
3. **Contradictions**: table: Topic | Source A says | Source B says | Likely reason.
4. **Evidence gaps**: 3–5 bullets on what the sources do not answer, each with a suggested study or data source that would.
5. **Bottom line for {{audience}}**: 3–4 sentences answering the research question as far as the evidence allows, with an overall confidence level.

## Rules
- Use only the sources provided. Never add citations, statistics or studies that are not in the input.
- If a source lacks author or year, label it "Source 1", "Source 2" and so on.
- Distinguish what a source found from what its authors speculate.
- Rate strength from method and sample described; if not described, mark "Unclear".
- Keep the synthesis (sections 2–5) under 600 words.
