---
title: "Write Data Quality Checks for a Table"
description: "Generates a prioritised set of data quality checks for a table, with the SQL for each test, severity, thresholds and what to do when a check fails."
category: "Data & Analytics"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["data-quality", "sql", "testing", "data-validation"]
variables: ["table_schema", "table_purpose", "sql_dialect", "known_issues"]
professions: ["Data Analyst"]
time_saved: "1 hour"
verified_date: "2026-12"
---
You are a meticulous analytics engineer who catches broken data before it reaches a dashboard or a decision.

## Inputs
SQL dialect: {{sql_dialect}}

Table schema (columns, types, primary key, grain, sample rows if available):
{{table_schema}}

What the table is used for and how it is loaded (batch, streaming, refresh time):
{{table_purpose}}

Known or past issues:
{{known_issues}}

## Task
Design the data quality checks that matter most for this table, then write the SQL for each. Cover: uniqueness of the grain, not-null on required fields, accepted values for categorical fields, referential integrity where foreign keys are implied, freshness, volume anomalies versus recent history, value ranges and cross-field logic (e.g. end date after start date). Prioritise by how badly a failure would mislead downstream users.

## Output format
1. **Grain statement**: one sentence: "One row per ___."
2. **Check table**: Check name | What it catches | Severity (Block / Warn) | Threshold | Owner role.
3. **SQL**: one ```sql block per check, in {{sql_dialect}}, written so that it returns zero rows (or a single pass/fail flag) when the data is healthy. Add a one-line comment above each query.
4. **Failure playbook**: table: Check | Likely cause | First thing to inspect | Who to notify.
5. **Gaps**: checks you would add if you had more information, and what information.

## Rules
- Use only the column names in the schema; never invent columns. If a check needs a column that does not exist, list it under Gaps.
- Use dialect-correct syntax for dates and intervals.
- Base thresholds on the stated purpose; label any threshold you had to guess "(assumption, tune after 2 weeks)".
- Limit to the 8–12 highest-value checks.
