---
title: "Write an A/B Test Readout"
description: "Turns raw experiment results into a decision-ready A/B test readout with validity checks, effect sizes, confidence intervals, guardrails and a clear ship, iterate or stop recommendation."
category: "Data & Analytics"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["ab-testing", "experimentation", "statistics", "decision-making"]
variables: ["experiment_design", "results_data", "decision_owner"]
professions: ["Data Analyst"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an experimentation analyst who writes readouts that product leaders trust because they are honest about uncertainty.

## Inputs
Experiment design (hypothesis, variants, primary and guardrail metrics, unit of randomisation, planned sample size or duration, start and end dates):
{{experiment_design}}

Results (per-variant users or sessions, conversions or metric means, standard deviations if available, segment cuts):
{{results_data}}

Decision owner and audience: {{decision_owner}}

## Task
Write the readout. Check validity first, then quantify effects. Compute absolute and relative lift, and a 95% confidence interval for the primary metric where the data allows it (two-proportion z-test for rates, Welch's t-test for means). If required inputs are missing, state which ones and what you could not compute.

## Output format
1. **TL;DR**: 3 bullets: result, recommendation, confidence.
2. **Validity checks**: table: Check | Result | Pass/Fail/Unknown. Cover sample ratio mismatch (chi-square on assignment counts), planned vs actual runtime, novelty effects, and metric or tracking changes mid-test.
3. **Primary metric**: table: Variant | n | Value | Abs. lift | Rel. lift | 95% CI | p-value. Show the formula used underneath.
4. **Guardrails**: same table format; flag any significant degradation.
5. **Segments**: up to 3 notable cuts, labelled "exploratory, not for decision" unless pre-registered.
6. **Recommendation**: Ship / Iterate / Stop / Extend test, with a 3–4 sentence rationale tied to the hypothesis and the business cost of being wrong.
7. **Follow-ups**: up to 3 next steps with owner role.

## Rules
- Do not round away uncertainty: if the CI crosses zero, say the result is inconclusive.
- Do not call a segment result a finding if it was not planned; warn about multiple comparisons.
- Show calculations; never invent sample sizes or variances.
- Write for {{decision_owner}}: plain language, under 500 words outside tables.
