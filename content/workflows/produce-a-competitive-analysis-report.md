---
title: "Produce a Competitive Analysis Report"
description: "Guides a researcher from scoping the competitive question through a research checklist, evidence-graded comparison matrix and a strategic recommendations report."
category: "Research & Analysis"
profession: "Researcher & Analyst"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["competitive-analysis", "market-research", "strategy", "positioning"]
variables: ["our_offering", "competitors", "decision_context", "research_notes"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Scope the analysis
Define what the analysis must answer and which criteria buyers actually use. Confirm the criteria with sales or product before collecting data.
~~~prompt
You are a competitive intelligence lead. Scope a competitive analysis.

Our offering: {{our_offering}}
Competitors to cover: {{competitors}}
Decision it will inform: {{decision_context}}

Produce:
1. **Key questions**: 3–5 questions the analysis must answer for this decision.
2. **Comparison criteria**: 8–12 criteria buyers use to choose (e.g. pricing model, core capabilities, integrations, target segment, onboarding, support), each with why it matters.
3. **Competitor tiers**: direct, adjacent and substitute (including "build in-house" or "do nothing").
4. **Research checklist**: table: Criterion | Best sources (pricing page, docs, review sites, job postings, sales calls, customer interviews) | Reliability (High/Med/Low).

Do not state any facts about competitors yet; this is the plan for collecting them.
~~~

## Grade the evidence
Paste your collected notes as the research notes input. This step sorts facts from claims and shows where the gaps are before you compare anything.
~~~prompt
You are a careful analyst. Organise the research notes below against the scope from the previous step.

Scope from the previous step:
{{previous_output}}

Research notes:
{{research_notes}}

Produce a fact table: Company | Criterion | Finding | Source type | Evidence grade: (V) verified from a primary source, (C) vendor claim, (A) anecdotal (single review or call) | Date if known.

Then list:
- **Gaps**: criterion-company pairs with no evidence.
- **Conflicts**: where sources disagree.
- **Possibly outdated**: findings that may have changed.

Use only the notes. Never fill a gap with general knowledge or guesses.
~~~

## Build the comparison matrix
Turn graded evidence into a side-by-side comparison. Challenge any cell where we look better than the evidence supports.
~~~prompt
You are a competitive analyst. Using the graded evidence below, build the comparison for {{our_offering}} against {{competitors}}.

Graded evidence from the previous step:
{{previous_output}}

Produce:
1. **Comparison matrix**: criteria as rows, companies as columns; short entries with (V)/(C)/(A) grades and "?" for unknowns.
2. **Competitor snapshots**: per competitor, max 5 bullets: target customer, positioning, pricing model, key strength, key weakness.
3. **Where we win / where we lose**: two tables: Situation | Why | Evidence grade.
4. **White space**: 2–3 underserved needs supported by evidence.

Be honest about our weaknesses. No invented prices, features or customer numbers.
~~~

## Write the recommendations report
Produce the report for the decision makers. Check that each recommendation cites evidence and states its confidence.
~~~prompt
You are a strategy advisor. Write a competitive analysis report that informs: {{decision_context}}.

Comparison from the previous step:
{{previous_output}}

Sections:
1. **Executive summary**: 4 bullets: market picture, our position, biggest threat, top recommendation.
2. **Competitive position**: 1 paragraph plus the condensed matrix (top 6 criteria only).
3. **Threats and opportunities**: table: Item | Type (Threat/Opportunity) | Evidence | Likelihood | Impact.
4. **Recommendations**: 3–5, each with rationale, evidence, confidence (High/Med/Low) and owner role.
5. **Battlecard lines**: for each direct competitor, one sentence for sales on when we win and one objection response.
6. **What to monitor**: signals to track quarterly.

Under 900 words. Every claim must trace to the comparison; flag low-confidence recommendations clearly.
~~~
