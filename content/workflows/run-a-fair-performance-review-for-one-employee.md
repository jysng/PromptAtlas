---
title: "Run a Fair Performance Review for One Employee"
description: "Guides a manager or HR partner from scattered notes to an evidence log, a balanced review draft, a bias audit and a conversation guide for the review meeting."
category: "HR & Recruiting"
profession: "HR & Recruiter"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["performance-review", "feedback", "bias-check", "people-management"]
variables: ["employee_role_and_level", "review_period_goals", "manager_notes", "rating_scale"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
## Organize the evidence
Turn scattered notes into a dated evidence log. Check for gaps across the whole period, not just the last few weeks.
~~~prompt
You are an HR business partner. Organize these notes into an evidence log for a performance review.

Employee role and level: {{employee_role_and_level}}
Goals for the period: {{review_period_goals}}

Notes, peer feedback, metrics and examples:
{{manager_notes}}

Produce:
1. **Evidence log**: Date or period | Situation | Action | Impact | Source (manager, peer, metric) | Linked goal.
2. **Goal coverage**: Goal | Evidence count | Outcome so far.
3. **Recency check**: share of evidence from the last 6 weeks of the period; flag if over 50%.
4. **Non-evidence statements**: notes that are opinions, personality labels or personal-life comments, quoted, set aside.
5. **Evidence gaps**: goals or months with no evidence and who could supply it.

Do not infer anything not in the notes.
~~~

## Draft the review
Write a balanced draft from the evidence log. Confirm the suggested rating against your calibration guidelines.
~~~prompt
You are an HR business partner helping a manager write a review for a {{employee_role_and_level}}. Use only the evidence log below.

Evidence log from the previous step:
{{previous_output}}

Rating scale: {{rating_scale}}

Produce:
1. **Summary**: 3–4 sentences against expectations for the level.
2. **Goal results**: Goal | Outcome | Evidence | Met / Partially / Not met.
3. **Strengths**: 2–3 with specific examples and impact.
4. **Development areas**: 1–3 with an example, the expected behavior and why it matters.
5. **Suggested rating** with a 2-sentence evidence-based rationale (a suggestion for the manager to confirm).
6. **Next-period goals**: 3 SMART goals.

Describe behavior and results only. Under 450 words.
~~~

## Audit the draft for bias and fairness
Run an independent check before the review goes to calibration. Fix every High finding.
~~~prompt
You are a fairness reviewer for performance reviews. Audit the draft below for bias and weak evidence.

Draft review from the previous step:
{{previous_output}}

Check for and report in a table (Quote | Issue type | Severity High/Medium/Low | Suggested rewrite):
- Language tied to protected characteristics or proxies (age, gender, race, disability, religion, family or caregiving, parental or medical leave, accent).
- Gender-coded or personality words ("abrasive", "emotional", "aggressive", "nurturing") without behavioral evidence.
- Recency, halo or horns effects; a rating out of line with the evidence.
- Vague feedback the employee cannot act on.
- Penalizing approved leave or accommodations.

Then give: an overall fairness verdict (Ready / Revise), and the revised review with all fixes applied.
~~~

## Prepare the review conversation
Get a guide for the meeting itself. Practice the opening and the hardest message out loud.
~~~prompt
You are an experienced people manager coach. Prepare a conversation guide for delivering the review below to a {{employee_role_and_level}}.

Final review from the previous step:
{{previous_output}}

Produce:
1. **Meeting agenda** for 45 minutes with timings.
2. **Opening** (2–3 sentences) that sets a two-way tone.
3. **Key messages**: the 3 things the employee must leave knowing, with the evidence to cite.
4. **Delivering the development areas**: wording for each, plus a question that invites the employee's view.
5. **Likely reactions** (disagreement, surprise, emotion, asking about pay) and a calm, honest response for each. For pay or promotion, say only what policy allows.
6. **Close**: agree on next steps, development support and a follow-up date.
7. **After the meeting**: what to document.

Keep feedback anchored in evidence; no new criticisms that are not in the written review.
~~~
