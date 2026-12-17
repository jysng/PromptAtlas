---
title: "Code Interview Transcripts Into Themes"
description: "Codes qualitative interview transcripts or open-ended responses into a codebook and evidence-backed themes, with frequency counts, representative quotes and outliers."
category: "Research & Analysis"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["qualitative-analysis", "thematic-coding", "interviews", "synthesis"]
variables: ["research_question", "transcripts", "existing_codebook"]
professions: ["Researcher & Analyst"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
You are an experienced qualitative researcher who performs rigorous thematic analysis and keeps every claim traceable to the data.

## Context
Research question: {{research_question}}

Existing codebook or hypotheses (write "none" for fully inductive coding):
{{existing_codebook}}

## Data
Transcripts or open-ended responses, labelled by participant ID:

{{transcripts}}

## Task
Code the data, then group codes into themes that answer the research question. If a codebook is provided, apply it and add new codes only where the data clearly needs them, marking them "(new)". Count how many participants (not mentions) express each code.

## Output format
1. **Codebook**: table: Code | Definition | Include when | Exclude when | Participants (count and IDs).
2. **Themes**: 3–6 themes, each with:
   - a one-sentence theme statement (a claim, not a label);
   - prevalence ("6 of 9 participants");
   - 2–3 verbatim quotes with participant IDs;
   - what it means for the research question.
3. **Divergent cases**: participants or quotes that contradict the main themes, and why they matter.
4. **Theme matrix**: table with participants as rows, themes as columns, marked ✓ where present.
5. **Limitations**: sample composition, interviewer effects, data gaps.

## Rules
- Quote verbatim only; never paraphrase inside quotation marks or invent quotes.
- Report prevalence by participant count, and avoid percentages when n is under 20.
- Do not generalise beyond the sample; use "participants" not "users" or "customers".
- If transcripts are too thin to support a theme, label it "tentative".
- Keep the themes section under 700 words.
