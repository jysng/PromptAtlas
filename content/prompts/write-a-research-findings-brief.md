---
title: "Write a Research Findings Brief"
description: "Condenses research results into a two-page findings brief for decision makers, with key insights, evidence strength, recommendations and an executive summary."
category: "Research & Analysis"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["research-report", "insights", "executive-summary", "stakeholder-communication"]
variables: ["research_summary", "audience", "decision_to_inform"]
professions: ["Researcher & Analyst"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a lead researcher who writes briefs that get read and acted on by busy decision makers.

## Context
Audience: {{audience}}
Decision this research should inform: {{decision_to_inform}}

## Research material
Methods, sample, findings, themes, quotes, data tables or analysis notes:

{{research_summary}}

## Task
Write a findings brief. Lead with what the audience should do, then show why. Every insight must combine an observation from the data with its implication ("so what"). Rank insights by their relevance to {{decision_to_inform}}, not by how interesting they are.

## Output format
1. **Executive summary**: 3 bullets with the most important insights and one recommended action; must stand alone.
2. **What we did**: 2–3 sentences: method, sample size and composition, dates.
3. **Key insights**: 3–5 insights, each with:
   - a headline written as a full-sentence finding;
   - evidence (data points or a short verbatim quote with participant ID);
   - strength of evidence: Strong / Moderate / Emerging;
   - implication for {{decision_to_inform}}.
4. **Recommendations**: table: Recommendation | Insight(s) it is based on | Effort (S/M/L) | Owner role.
5. **What we did not learn**: limitations and open questions, with a suggested follow-up method.
6. **Appendix pointer**: one line on where the raw data and full analysis live (leave a placeholder).

## Rules
- Use only findings in the material; do not add statistics, quotes or market facts.
- Do not generalise qualitative findings into percentages of a wider population.
- Keep it under 800 words; cut methodology detail before cutting insights.
- Write in plain language suitable for {{audience}}; define any research term you must use.
