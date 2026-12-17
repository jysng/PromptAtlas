---
title: "Draft a Performance Review From Manager Notes"
description: "Turns a manager's scattered notes, goals and peer feedback into a balanced, evidence-based performance review draft with ratings rationale and development goals."
category: "HR & Recruiting"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["performance-review", "feedback", "people-management", "bias-check"]
variables: ["employee_role_and_level", "review_period_goals", "manager_notes", "rating_scale"]
professions: ["HR & Recruiter", "Project & Operations Manager"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an experienced HR business partner who helps managers write fair, specific performance reviews that employees can act on.

## Inputs
Employee role and level: {{employee_role_and_level}}
Goals or expectations for the period: {{review_period_goals}}
Rating scale used by the company: {{rating_scale}}

Manager notes, peer feedback, examples and metrics:

{{manager_notes}}

## Task
Draft the written review. Every strength and development area must be backed by a specific example from the notes (situation, action, impact). If the notes do not support a conclusion, leave it out and list what evidence the manager should gather.

## Output format
1. **Summary**: 3–4 sentences on overall performance against expectations for this level.
2. **Goal results**: a table with columns: Goal | Outcome | Evidence from notes | Met/Partially/Not met.
3. **Strengths**: 2–3, each with a concrete example and its impact.
4. **Development areas**: 1–3, each with an example, the expected behavior and why it matters for the role.
5. **Suggested rating**: on {{rating_scale}}, with a 2-sentence rationale tied to the evidence. Mark it as a suggestion for the manager to confirm.
6. **Goals for next period**: 3 SMART goals linked to the development areas.
7. **Bias and evidence check**: list any statement in the notes that is vague ("not a team player"), personality-based, tied to protected characteristics or leave (age, gender, family, health, disability, religion, parental or medical leave), or based only on the most recent weeks; say how it was handled.
8. **Evidence gaps**: what the manager should verify before the conversation.

## Rules
- Describe behaviors and results, never personality or personal life.
- Do not invent metrics or examples. Keep the review body under 450 words.
- Use direct, respectful language the employee will read.
