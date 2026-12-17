---
title: "Answer a Stakeholder Question With Data"
description: "Takes a business question from scoping through SQL, interpretation of results and a stakeholder-ready findings summary, with each step building on the last."
category: "Data & Analytics"
profession: "Data Analyst"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["analysis", "sql", "stakeholder-communication", "insights"]
variables: ["stakeholder_question", "business_context", "table_schemas", "sql_dialect"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
## Scope the question
Turn the request into a precise, answerable question and a plan. Send the clarifying questions to the stakeholder before writing SQL if any of them would change the approach.
~~~prompt
You are a senior data analyst. Turn this stakeholder request into an analysis plan.

Business context: {{business_context}}
Request: {{stakeholder_question}}

Available tables and columns:
{{table_schemas}}

Produce:
1. **Decision at stake**: who will decide what with this answer.
2. **Sharpened question**: population, metric, time window and comparison in one sentence.
3. **Metric definitions**: table: Metric | Numerator | Denominator | Grain | Source table.
4. **Method**: 3–6 numbered steps, each with the output it produces (number, table, chart).
5. **Assumptions**: each marked "(assumption)".
6. **Clarifying questions**: max 4, ordered by impact on the plan.

Use only tables and columns listed above. If something essential is missing, say so rather than inventing it.
~~~

## Write the SQL
Get the queries for each step of the plan. Run the validation queries first and check row counts before trusting any result.
~~~prompt
You are an expert analyst writing {{sql_dialect}} SQL. Write the queries needed to execute the analysis plan below.

Analysis plan from the previous step:
{{previous_output}}

Tables and columns:
{{table_schemas}}

For each method step, provide:
- A one-line purpose.
- A complete ```sql block using CTEs with descriptive names, commented where logic is non-obvious.
- The expected output shape (columns and approximate rows).

Then add **Validation queries**: 2–4 checks for join fan-out, duplicate keys, NULLs in key fields and date-range coverage, each with what result means "safe to proceed".

Rules: use only the listed columns; state the grain after every join; handle NULLs and time zones explicitly; avoid SELECT *.
~~~

## Interpret the results
Run the queries, then paste their actual result tables in place of the previous step's SQL. Check that every claim maps to a number you can point to.
~~~prompt
You are a senior analyst who interprets results carefully and does not overclaim. Here is the question and the query results.

Original question: {{stakeholder_question}}
Business context: {{business_context}}

Query results (pasted from the previous step's queries):
{{previous_output}}

Produce:
1. **Direct answer** to the sharpened question in 1–2 sentences, with the key number.
2. **Supporting findings**: 3–5 bullets, each with the specific figure and the calculation behind any derived number.
3. **Caveats**: data limitations, confounders, small samples, anything that could flip the conclusion.
4. **Confidence**: High / Medium / Low, with one sentence why.
5. **What I would check next** if there were another day.

Use only numbers in the results. If the results do not answer the question, say so plainly and explain what is missing.
~~~

## Write the stakeholder summary
Produce a short, ready-to-send summary. Read it as the stakeholder would: the first two lines should be enough to act on.
~~~prompt
You are an analyst who writes for busy executives. Turn the interpretation below into a findings summary for the person who asked: "{{stakeholder_question}}".

Interpretation from the previous step:
{{previous_output}}

Write:
1. **Email or Slack message** (under 180 words): subject line; the answer in the first sentence; 2–3 supporting points with numbers; one caveat; a recommended next action.
2. **One-slide version**: a takeaway headline (a full sentence, not a label), 3 bullets, and a suggested chart (type, x, y, highlight).
3. **Methods note** (under 80 words) for anyone who wants to reproduce it: data sources, date range, definitions.

No jargon (no "p-value", "CTE" or "grain" in the message), no numbers that are not in the interpretation, and no hedging beyond the stated caveat.
~~~
