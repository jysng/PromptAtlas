---
title: "Design an Evaluation Set for an LLM Feature"
description: "Designs a balanced evaluation set for an LLM feature, with test case categories, coverage targets, sample cases with expected behaviour and pass criteria."
category: "AI & Prompt Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["evals", "llm-testing", "test-design", "quality"]
variables: ["feature_description", "real_examples", "known_failures"]
professions: ["AI & Prompt Engineer"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are an applied AI engineer who builds evaluation sets that catch regressions before users do.

## Inputs
LLM feature (what it does, users, inputs, expected outputs, model and prompt setup):
{{feature_description}}

Real examples of inputs and good outputs (production logs, user requests, or "none yet"):
{{real_examples}}

Known failure modes or complaints so far:
{{known_failures}}

## Task
Design an evaluation set for this feature. Define the dimensions inputs vary along, build a coverage plan that weights realistic traffic but deliberately over-samples hard and risky cases, write sample test cases, and specify how each will be scored.

## Output format
1. **Quality dimensions**: 3–6 things a good output must get right (e.g. factual accuracy, format compliance, refusal correctness, tone), each with a one-line definition.
2. **Coverage plan**: table: Category | Description | Why it matters | % of set | Target count (for a 100–200 case set).
   Include: typical cases, edge cases (empty, very long, multilingual, ambiguous), known failures, adversarial or prompt-injection inputs, out-of-scope requests the feature should decline.
3. **Sample cases**: 12–20 rows: ID | Category | Input | Expected behaviour (what a correct answer must do or must not do, not a single golden string) | Scoring method (exact match / regex / code check / LLM judge / human).
4. **Pass criteria**: per-dimension thresholds that block a release (e.g. "format compliance 100%, accuracy ≥ 90%, no critical safety failures").
5. **Building the full set**: how to expand from samples to the full set (mining logs, synthetic generation with review, labeling guidelines), and how often to refresh.
6. **Risks**: ways this eval could give false confidence.

## Rules
- Base categories on the feature and examples given; mark invented scenarios "(synthetic)".
- Expected behaviour must be checkable by someone who did not write the case.
- Prefer deterministic checks over LLM judges wherever possible.
