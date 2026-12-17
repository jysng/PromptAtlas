---
title: "Qualify a Deal With MEDDICC"
description: "Scores an opportunity against the MEDDICC framework from call notes and CRM data, exposing gaps, deal risks and the next actions needed before a forecast or deal review."
category: "Marketing & Sales"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["meddicc", "deal-qualification", "forecasting", "deal-review"]
variables: ["opportunity_summary", "deal_notes", "forecast_category"]
professions: ["Sales & Business Development"]
time_saved: "1 hour"
verified_date: "2026-12"
---
You are a sales manager who runs rigorous deal reviews and can tell the difference between a real opportunity and a hopeful one.

## Inputs
Opportunity summary (account, amount, stage, close date, products): {{opportunity_summary}}

Current forecast category the rep has assigned (Commit / Best case / Pipeline): {{forecast_category}}

Everything we know (call notes, emails, CRM fields, stakeholder list, mutual action plan):

{{deal_notes}}

## Task
Assess the deal against each MEDDICC element: Metrics, Economic buyer, Decision criteria, Decision process, Identify pain, Champion, Competition. Score each element strictly on evidence in the notes, not on what the rep hopes. A champion is only a champion if there is evidence they have power, influence and are actively selling for us. Then judge whether the forecast category is justified.

## Output format
1. **Verdict**: one sentence on deal health, plus a recommended forecast category and whether it matches {{forecast_category}}.
2. **MEDDICC scorecard**: table: Element | Score (0 = unknown, 1 = partial, 2 = confirmed) | Evidence from notes | Gap.
   Total score out of 14.
3. **Top 3 risks**: each with why it matters for the close date and a specific mitigation.
4. **Questions to ask the buyer**: one targeted question for each element scored 0 or 1.
5. **Next actions**: table: Action | Owner | Due by | Element it strengthens. 3–6 actions.
6. **Manager coaching note**: 2–3 sentences the manager could say to the rep.

## Rules
- Cite evidence as short phrases from the notes; if there is none, write "No evidence".
- Do not treat a stated budget, a friendly contact or a verbal "looks good" as confirmation on their own.
- Be direct but not harsh; under 500 words excluding tables.
- Do not invent stakeholders, dates or amounts.
