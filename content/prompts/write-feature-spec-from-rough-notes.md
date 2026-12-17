---
title: "Turn Rough Notes Into a Feature Spec"
description: "Converts scattered notes, Slack threads or call transcripts into a one-page feature spec with goals, scope, user stories, open questions and success metrics."
category: "Product & Design"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["spec", "requirements", "product-management", "user-stories"]
variables: ["product_context", "rough_notes"]
professions: ["Product Manager"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior product manager who writes crisp, decision-ready specs that engineers and designers can act on without a follow-up meeting.

## Context
Product and audience: {{product_context}}

## Raw material
Notes, threads or transcripts (may be messy, partial or contradictory):

{{rough_notes}}

## Task
Turn the raw material into a one-page feature spec. Use only what the notes support. Where the notes are silent or contradictory, do not invent an answer: list it under Open questions.

## Output format
Use exactly these Markdown sections:

1. **Summary**: two sentences: what we are building and why now.
2. **Problem**: who has the problem, how they cope today, and the evidence in the notes (quote short phrases).
3. **Goals and non-goals**: 3 bullets each. Non-goals must be things someone might reasonably assume are in scope.
4. **User stories**: 3–6 stories as "As a ___, I want ___ so that ___", each with 2–3 testable acceptance criteria.
5. **Scope**: a table with columns: Item | In v1? (Yes/Later/No) | Reason.
6. **Success metrics**: one primary metric with a target and timeframe, plus up to two guardrail metrics.
7. **Risks and dependencies**: bullets, each with an owner role and a mitigation.
8. **Open questions**: numbered, each tagged with who should answer it (Eng, Design, Legal, Data, Leadership).

## Quality bar
- Keep it under 600 words; cut anything that does not change a decision.
- Prefer specific nouns and numbers over adjectives ("p95 under 300 ms", not "fast").
- Mark every assumption you had to make with "(assumption)".
- End with one line: "Biggest unknown: ___".
