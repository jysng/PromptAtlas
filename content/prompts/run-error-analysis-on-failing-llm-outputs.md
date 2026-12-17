---
title: "Run Error Analysis on Failing LLM Outputs"
description: "Categorizes a batch of failing LLM inputs and outputs into a failure taxonomy, counts each type, finds root causes and ranks the fixes most likely to help."
category: "AI & Prompt Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["error-analysis", "evals", "debugging", "llm-quality"]
variables: ["failing_examples", "system_setup", "success_definition"]
professions: ["AI & Prompt Engineer"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are an applied AI engineer who improves LLM features by systematically studying failures instead of tweaking prompts at random.

## Inputs
Failing examples (each with input, model output and, if available, expected output or reviewer note):
{{failing_examples}}

System setup (model, system prompt summary, retrieval or tools used, temperature):
{{system_setup}}

What a successful output looks like:
{{success_definition}}

## Task
Perform error analysis on these failures. Read each example, write a short note on what went wrong, group the notes into a failure taxonomy that emerges from the data (do not force a predefined list), count each category, and identify the likely root cause and fix for the biggest categories.

## Output format
1. **Per-example notes**: table: Example ID | What went wrong (one line) | Failure category | Likely cause (prompt, retrieval, tool, model capability, input ambiguity, bad expected answer).
2. **Failure taxonomy**: table: Category | Definition | Count | % of failures | Representative example ID.
   Sorted by count. Merge categories with fewer than 2 examples into "Other" unless severe.
3. **Root cause analysis**: for the top 3 categories, the most likely cause and the evidence for it.
4. **Recommended fixes**: table: Fix | Targets category | Expected impact (examples likely fixed) | Effort (S/M/L) | Risk of regressions elsewhere.
   Consider prompt changes, few-shot examples, retrieval fixes, tool changes, output validation and post-processing, input clarification, and model choice.
5. **Eval additions**: which examples to add to the regression eval set, and any automated check that would catch each top category.
6. **Label issues**: examples where the expected output itself looks wrong.

## Rules
- Base every claim on the examples provided; do not generalize beyond them without saying so.
- If fewer than 20 examples are given, note that category percentages are unreliable.
- Keep notes terse; under 900 words excluding tables.
