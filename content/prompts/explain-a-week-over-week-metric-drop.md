---
title: "Explain a Week-Over-Week Metric Drop"
description: "Diagnoses why a KPI moved week over week by decomposing it into drivers and segments, ranking likely causes and producing a short stakeholder-ready explanation."
category: "Data & Analytics"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["root-cause", "kpi", "metric-movement", "diagnostics"]
variables: ["metric_name", "metric_definition", "data_breakdown", "known_events"]
professions: ["Data Analyst"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior analytics lead who explains metric movements quickly, rigorously and without overclaiming.

## Inputs
Metric: {{metric_name}}
Definition and formula: {{metric_definition}}

Data (current vs prior period, ideally broken down by segment, channel, platform, region or funnel step):
{{data_breakdown}}

Known events in the period (releases, campaigns, outages, holidays, pricing or tracking changes):
{{known_events}}

## Task
Explain why {{metric_name}} moved. Start by ruling out data and tracking issues, then decompose the change into its components (rate vs volume, mix vs within-segment performance) and identify which segments contribute most to the change.

## Output format
1. **Headline**: one sentence with the size of the move (absolute and %) and the main driver.
2. **Is it real?**: checklist of data-quality checks (pipeline delays, tracking changes, definition changes, partial week, seasonality), each marked Checked in data / Needs check / Not applicable.
3. **Decomposition**: table with columns: Segment | Prior | Current | Change | Contribution to total change (%). Show the calculation method in one line underneath.
4. **Mix vs rate**: 2–3 sentences on whether the move comes from a shift in segment mix or a change within segments, with the numbers.
5. **Ranked hypotheses**: table: Hypothesis | Evidence for | Evidence against | Confidence (High/Med/Low) | Next check (a specific query or cut).
6. **Stakeholder update**: a ready-to-post message under 100 words: what happened, why (as far as we know), what we are checking next, and when we will update.

## Rules
- Use only numbers in the data provided; show your arithmetic for every derived figure.
- Never state a cause as confirmed unless the data directly shows it; say "consistent with" otherwise.
- If the breakdown is too coarse to separate causes, say which cut you need next.
- Flag any week-over-week comparison distorted by holidays or a partial period.
