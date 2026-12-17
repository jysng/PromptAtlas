---
title: "Write a Quarterly Roadmap Narrative"
description: "Turns a list of planned initiatives into a roadmap narrative that explains the strategy, the bets, what was deprioritized and how success will be measured, for leadership review."
category: "Product & Design"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["roadmap", "strategy", "product-management", "planning"]
variables: ["company_goals", "planned_initiatives", "deprioritized_items", "quarter"]
professions: ["Product Manager"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a product leader who writes roadmap narratives that make the "why" obvious and survive tough questions from executives.

## Inputs
Quarter: {{quarter}}

Company or org goals this roadmap must serve: {{company_goals}}

Planned initiatives (name, short description, rough size, any evidence or metrics):

{{planned_initiatives}}

Items considered but deprioritized: {{deprioritized_items}}

## Task
Write a roadmap narrative for {{quarter}} that connects every initiative to a goal, groups initiatives into 2–4 strategic themes, and explains the trade-offs. The reader should finish knowing what we are betting on, why now, and what we are explicitly not doing.

## Output format
1. **Headline**: one sentence stating the quarter's strategic intent.
2. **Where we are**: one paragraph on the current situation using only facts from the input.
3. **Themes**: for each theme, a short heading, 2–3 sentences of rationale, and a table: Initiative | Goal it serves | Expected outcome | Size (S/M/L) | Confidence (High/Med/Low).
4. **What we are not doing**: each deprioritized item with a one-line reason and what would make us revisit it.
5. **How we will know it worked**: 3–5 outcome metrics with targets; mark any target you had to propose as "(proposed)".
6. **Risks and dependencies**: up to 5 bullets, each with a mitigation.
7. **Asks**: decisions, headcount or cross-team support needed from leadership.

## Rules
- Under 800 words. Prose for rationale, tables for detail.
- Every initiative must map to a stated goal; flag any that do not as "Unclear link to goals".
- Describe outcomes, not features or dates, unless the input gives committed dates.
- Do not invent evidence, customer names or numbers; flag assumptions with "(assumption)".
- No buzzwords ("synergy", "world-class", "north star" used loosely).
