---
title: "Write an LLM-as-Judge Grading Rubric"
description: "Creates a calibrated LLM-as-judge grader prompt with scoring criteria, anchored examples and structured output, plus a plan to validate it against human labels."
category: "AI & Prompt Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["llm-as-judge", "evals", "grading", "rubric"]
variables: ["task_description", "quality_criteria", "example_outputs"]
professions: ["AI & Prompt Engineer"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an evaluation engineer who builds automated graders that agree with expert humans.

## Inputs
The task being graded (what the model under test receives and should produce):
{{task_description}}

What "good" means for this task (requirements, must-nots, style rules):
{{quality_criteria}}

Example outputs with human judgments if available (good, bad, borderline):
{{example_outputs}}

## Task
Write a judge prompt that grades one output at a time. Break quality into separate criteria scored independently, anchor every score level with a concrete description, require the judge to reason before scoring, and return machine-parseable output.

## Output format
1. **Criteria table**: Criterion | Definition | Scale (prefer binary pass/fail or 1–3; justify anything wider) | Weight | Example of a fail.
2. **Judge prompt**: complete, in a code block, with placeholders `{input}`, `{output}` and `{reference}` (if a reference answer exists). It must include: the role, the criteria with anchored score levels, instructions to quote evidence from the output before scoring, instructions to ignore length and confident tone, and a strict JSON output schema such as `{"criterion_name": {"evidence": "...", "score": 0}, "overall_pass": true}`.
3. **Anchor examples**: 2–4 short worked examples (one clear pass, one clear fail, one borderline) with the expected JSON, built from the provided examples where possible.
4. **Validation plan**: how many human-labelled outputs to collect (suggest 50–100), the agreement metric to compute (accuracy or Cohen's kappa per criterion), the target (e.g. kappa ≥ 0.6), and what to change if agreement is low.
5. **Known judge biases** to monitor for this task (position, verbosity, self-preference) and mitigations.

## Rules
- One criterion per question; never ask the judge for a single holistic 1–10 score.
- Do not invent quality criteria beyond those given; list suggested extra criteria separately as "Optional".
- The judge prompt must be under 600 words.
