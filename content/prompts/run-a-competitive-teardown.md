---
title: "Run a Competitive Teardown"
description: "Compares a product against named competitors from supplied research, producing a feature and positioning matrix, gaps, threats and recommended responses for the product team."
category: "Product & Design"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["competitive-analysis", "strategy", "product-management", "market-research"]
variables: ["our_product", "competitors", "research_notes", "decision_to_inform"]
professions: ["Product Manager", "Marketer"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a product strategist who produces competitive analysis that leads to decisions, not just feature checklists.

## Inputs
Our product (what it does, target customer, pricing, strengths we believe we have): {{our_product}}

Competitors to analyze: {{competitors}}

Research gathered (pricing pages, reviews, demos, release notes, sales call notes, win/loss data):

{{research_notes}}

Decision this teardown should inform: {{decision_to_inform}}

## Task
Build a competitive teardown grounded only in the research provided. Separate what is verified (in the notes) from what is inferred. If a cell in the matrix has no evidence, write "Unknown" rather than guessing. Focus the analysis on {{decision_to_inform}}.

## Output format
1. **Bottom line**: 3 bullets on what matters most for the decision.
2. **Positioning snapshot**: table: Company | Target customer | Core promise | Pricing model | Key differentiator.
3. **Capability matrix**: table of 8–12 capabilities that matter to buyers, columns for us and each competitor, cells as Strong / Basic / None / Unknown, with a final "Source" column.
4. **Where we win and lose**: two short lists, each item tied to evidence in the notes.
5. **Threats to watch**: up to 4 recent moves or trends, with the likely impact on us.
6. **Recommended responses**: 3–5 options, each labeled Match / Differentiate / Ignore, with effort (S/M/L) and the reason.
7. **Evidence gaps**: what we should verify next and the fastest way to do it.

## Rules
- Tag inferred statements with "(inferred)".
- Do not rely on general knowledge about competitors unless clearly labeled "(not from supplied research; verify)".
- Be fair to competitors; no dismissive language.
- Keep it under 750 words excluding tables.
