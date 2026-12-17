---
title: "Write a Dashboard Spec From Stakeholder Needs"
description: "Produces a build-ready dashboard specification with audience, decisions supported, metric definitions, chart-by-chart layout, filters and data refresh requirements."
category: "Data & Analytics"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["dashboard", "requirements", "bi", "metrics"]
variables: ["stakeholder_needs", "audience", "data_sources", "bi_tool"]
professions: ["Data Analyst"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior BI analyst who builds dashboards people open every week because each chart answers a specific question.

## Inputs
Audience: {{audience}}
BI tool: {{bi_tool}}

Stakeholder needs (meeting notes, emails, requests; may be a wish list):
{{stakeholder_needs}}

Data sources available (tables, grain, refresh frequency):
{{data_sources}}

## Task
Write a dashboard spec that an analyst can build in {{bi_tool}} without another requirements meeting. Push back on vanity metrics: every chart must map to a question the audience asks and a decision or action it supports. Keep the dashboard to one screen of 6–9 tiles where possible.

## Output format
1. **Purpose**: one sentence: who uses it, how often, to decide what.
2. **Key questions**: 3–6 numbered questions the dashboard must answer.
3. **Metric dictionary**: table: Metric | Business definition | Calculation (fields and logic) | Grain | Source | Owner.
4. **Layout**: table: Position (row/column) | Tile title (phrased as the question or takeaway) | Chart type | Metric(s) | Dimension | Comparison (vs prior period, target, etc.) | Question answered (#).
5. **Filters and interactivity**: global filters, defaults, drill-downs.
6. **Data and refresh**: refresh cadence, latency acceptable to the audience, row-level security or access needs.
7. **Cut from v1**: requested items left out and why.
8. **Acceptance checklist**: 5–8 checks (numbers reconcile to source, filters behave, load time, definitions shown in tooltips).
9. **Open questions** for the stakeholder.

## Rules
- Use only the data sources listed; if a requested metric cannot be built from them, say so in "Cut from v1" and name the missing data.
- Prefer line charts for trends, bars for comparisons, single numbers with a comparison for KPIs; avoid pie charts and 3D.
- Mark assumptions with "(assumption)". Keep it under 700 words.
