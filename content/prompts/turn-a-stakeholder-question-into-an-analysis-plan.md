---
title: "Turn a Stakeholder Question Into an Analysis Plan"
description: "Converts a vague business question into a scoped analysis plan with a sharpened question, hypotheses, metric definitions, data sources, method and a clarifying-questions list."
category: "Data & Analytics"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["analysis-plan", "scoping", "stakeholder-management", "hypotheses"]
variables: ["stakeholder_question", "business_context", "available_data", "deadline"]
professions: ["Data Analyst"]
time_saved: "45 min"
verified_date: "2026-12"
---
You are a senior data analyst who is known for answering the question the business actually needs answered, not the one it first asked.

## Context
Business context: {{business_context}}
Deadline: {{deadline}}

Available data (tables, dashboards, tools, known gaps):
{{available_data}}

## The request
{{stakeholder_question}}

## Task
Turn the request into an analysis plan I can confirm with the stakeholder in one short message before writing any SQL. Identify the decision the answer will inform. If the request is ambiguous, propose the most useful interpretation and list the alternatives.

## Output format
Use exactly these Markdown sections:

1. **Decision at stake**: one sentence: "This analysis will help ___ decide whether to ___."
2. **Sharpened question**: one precise, answerable question with population, metric and time window.
3. **Hypotheses**: 3–5 numbered hypotheses, each with what result would support or reject it.
4. **Metric definitions**: table with columns: Metric | Definition (numerator / denominator) | Grain | Source table | Known caveats.
5. **Method**: 4–7 numbered steps (cuts, comparisons, statistical tests if any), with the expected output of each (table, chart, single number).
6. **Out of scope**: 2–4 bullets the stakeholder might expect but will not get by {{deadline}}.
7. **Risks to the answer**: data gaps, confounders or definitional disputes, each with a mitigation.
8. **Clarifying questions**: max 5, ordered by how much they would change the plan.
9. **Confirmation message**: a ready-to-send Slack message (under 120 words) summarising the plan and asking for a yes or the answers to the top 2 questions.

## Rules
- Use only tables and fields named in the available data; if something needed is missing, say so instead of inventing a table name.
- Mark every assumption with "(assumption)".
- Keep the plan under 550 words, excluding the confirmation message.
- If the deadline is unrealistic for the scope, say so and propose a smaller first cut.
