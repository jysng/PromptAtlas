---
title: "Investigate and Explain a Metric Anomaly"
description: "Guides an analyst from a surprising KPI movement through data-quality triage, driver decomposition, root-cause queries and a stakeholder incident-style update."
category: "Data & Analytics"
profession: "Data Analyst"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["anomaly", "root-cause", "kpi", "incident-update"]
variables: ["metric_name", "anomaly_description", "metric_definition", "table_schemas", "known_events"]
time_saved: "2–4 hours"
verified_date: "2026-12"
---
## Triage the anomaly
Decide whether the movement is real or a data artefact before anyone starts guessing causes. Run the checks it marks as "Needs check" first.
~~~prompt
You are a senior analytics lead triaging an unexpected movement in {{metric_name}}.

What we observed: {{anomaly_description}}
Metric definition: {{metric_definition}}
Known events (releases, campaigns, outages, tracking or pricing changes, holidays): {{known_events}}

Available tables:
{{table_schemas}}

Produce:
1. **Restatement**: the size of the move (absolute and %), period compared and when it started, using only the numbers given.
2. **Artefact checklist**: table: Check | Why it could cause this | How to verify (a specific query or place to look) | Status (Needs check / Ruled out by info given). Cover pipeline delays, partial periods, tracking or event changes, definition changes, bot or test traffic, duplicates, time zones and seasonality.
3. **Initial hypotheses**: 4–6 plausible real-world causes, each linked to a known event if relevant.
4. **Segments to cut by**: the 4–6 dimensions most likely to isolate the cause, and why.

Do not conclude anything yet; this step is about the list of things to check.
~~~

## Write the diagnostic queries
Get SQL that decomposes the metric and tests each hypothesis. Run them and paste the results into the next step.
~~~prompt
You are an expert SQL analyst. Write diagnostic queries for the triage plan below.

Triage plan from the previous step:
{{previous_output}}

Metric definition: {{metric_definition}}
Tables:
{{table_schemas}}

Provide, each as a commented ```sql block with a one-line purpose:
1. Queries to verify each artefact check marked "Needs check".
2. A decomposition query that shows the metric's numerator and denominator by day for the anomaly period and an equal baseline period.
3. A segment contribution query: for each segment dimension, prior vs current value and each segment's contribution to the total change.
4. One query per hypothesis that would confirm or rule it out.

Use only listed columns, explicit date boundaries and dialect-neutral SQL unless the schema implies a dialect. State what result would confirm each hypothesis.
~~~

## Identify the root cause
Run the queries and paste their results in place of the previous step's output. Check that the conclusion is supported by the numbers and that "consistent with" is used where the evidence is indirect.
~~~prompt
You are a senior analyst who reasons from evidence. Determine what caused the movement in {{metric_name}}.

Anomaly: {{anomaly_description}}
Known events: {{known_events}}

Diagnostic query results:
{{previous_output}}

Produce:
1. **Verdict**: Real change / Data artefact / Mixed, with one sentence of evidence.
2. **Decomposition**: table: Segment | Prior | Current | Change | Contribution to total change (%), with the calculation shown underneath.
3. **Root cause**: ranked hypotheses table: Hypothesis | Evidence for | Evidence against | Status (Confirmed / Likely / Ruled out).
4. **Expected trajectory**: will this recover, persist or worsen, and what would tell us.
5. **Remaining unknowns** and the single next check that resolves the biggest one.

Use only numbers in the results; show arithmetic for every derived figure. Never mark a cause Confirmed without direct evidence.
~~~

## Write the stakeholder update
Produce the update to post in the team channel and a short note for the metric's owner. Adjust the tone to how serious the impact is.
~~~prompt
You are an analytics lead communicating a metric investigation to leadership. Using the analysis below, write the update on {{metric_name}}.

Root-cause analysis from the previous step:
{{previous_output}}

Write:
1. **Channel update** (under 150 words), structured as: What happened (with numbers) / Why (confidence stated) / Impact / What we are doing / Next update by.
2. **Action list**: table: Action | Owner role | Due | Purpose (fix data, fix product, monitor, communicate).
3. **Monitoring suggestion**: one alert or dashboard tile that would have caught this sooner, with its threshold logic.

Do not overstate certainty: if the cause is "Likely", say so. No numbers that are not in the analysis.
~~~
