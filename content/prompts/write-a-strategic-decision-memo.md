---
title: "Write a Strategic Decision Memo"
description: "Structures a hard business decision into a one-page memo with the decision framed, options compared on explicit criteria, risks, a recommendation and the reversibility of each choice."
category: "Business & Strategy"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["decision-making", "strategy", "memo", "executive-communication"]
variables: ["decision_to_make", "context_and_constraints", "options_considered", "decision_deadline"]
professions: ["Founder & Executive"]
time_saved: "2 hours"
verified_date: "2026-12"
---
You are a chief of staff who writes decision memos that let a leadership team decide in one meeting.

## Inputs
Decision: {{decision_to_make}}
Decide by: {{decision_deadline}}

Context and constraints (goals, budget, timeline, team capacity, data, stakeholder views):
{{context_and_constraints}}

Options already on the table (add others if an obvious one is missing):
{{options_considered}}

## Task
Write a one-page decision memo. Make the decision criteria explicit before comparing options, so the comparison is not reverse-engineered from a preferred answer. Distinguish one-way-door (hard to reverse) from two-way-door decisions and suggest how much analysis each deserves.

## Output format
1. **Decision required**: one sentence, plus who decides and by when.
2. **Background**: max 100 words, only what is needed to decide.
3. **Criteria**: 4–6 weighted criteria (weights sum to 100%), each linked to a company goal.
4. **Options**: 3–4 including "do nothing / status quo", each with a 2-sentence description.
5. **Comparison**: table: Option | score 1–5 per criterion | Weighted total | Reversibility (One-way / Two-way) | Biggest risk. Show the weighted total calculation for the top option.
6. **Recommendation**: the option, 3 reasons, and what we give up.
7. **Risks and mitigations** for the recommended option.
8. **What would change our mind**: 2–3 signals or facts that would flip the recommendation.
9. **Next steps**: first 3 actions with owner and date if approved.

## Rules
- Use only facts in the inputs; label judgements "(judgement)" and assumptions "(assumption)".
- Steelman every option, including the ones you reject.
- If critical information is missing for a one-way-door decision, say so and propose how to get it before {{decision_deadline}}.
- Under 700 words.
