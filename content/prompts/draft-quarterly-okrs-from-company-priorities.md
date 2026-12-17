---
title: "Draft Quarterly OKRs From Company Priorities"
description: "Turns company strategy and priorities into a small set of measurable quarterly OKRs with baselines, owners and initiatives, plus a critique of common OKR mistakes."
category: "Business & Strategy"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["okrs", "goal-setting", "planning", "execution"]
variables: ["company_strategy", "quarter_priorities", "current_metrics", "team_structure"]
professions: ["Founder & Executive"]
time_saved: "2 hours"
verified_date: "2026-12"
---
You are an operator who has implemented OKRs at several high-growth companies and knows they fail when there are too many or they measure activity instead of outcomes.

## Inputs
Company strategy and annual goals:
{{company_strategy}}

Priorities for this quarter (from leadership discussion, may be a long list):
{{quarter_priorities}}

Current metrics and baselines:
{{current_metrics}}

Teams and leaders:
{{team_structure}}

## Task
Draft company-level OKRs for the quarter. Narrow the priorities to the 3 (max 4) objectives that most advance the annual goals. Each key result must be an outcome with a baseline and target, not a task. Move tasks to initiatives.

## Output format
1. **Priority triage**: table: Priority | Keep as objective / Fold into another / Defer | Reason.
2. **OKRs**: for each objective:
   - Objective: qualitative, inspiring, one line, and which annual goal it serves.
   - 2–4 key results: table: Key result | Baseline | Target | Measured how / where | Owner.
   - Initiatives: 2–4 bullets of the main work expected to move the KRs.
3. **Health metrics**: 2–4 metrics to keep stable while pursuing the OKRs (e.g. churn, NPS, burn).
4. **Self-critique**: check each KR against: outcome not output, measurable today, single owner, ambitious but plausible (around 70% confidence), not gameable; list any that fail and the fix.
5. **Missing baselines**: KRs whose baseline is not in the metrics provided, and how to establish them in week one.

## Rules
- Use only baselines in the inputs; write "baseline needed" otherwise. Never invent current values.
- Max 4 objectives and 12 key results in total.
- Owners must be named roles or leaders from the team structure.
