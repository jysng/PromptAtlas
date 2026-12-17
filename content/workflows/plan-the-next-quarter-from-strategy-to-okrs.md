---
title: "Plan the Next Quarter From Strategy to OKRs"
description: "Guides a founder from a candid quarter retrospective through priority setting and measurable OKRs to an all-hands announcement that rallies the company around the plan."
category: "Business & Strategy"
profession: "Founder & Executive"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["quarterly-planning", "okrs", "strategy", "internal-communication"]
variables: ["company_strategy", "last_quarter_results", "candidate_priorities", "team_structure"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Run the quarter retrospective
Get an honest read on last quarter before planning the next one. Share it with the leadership team and agree on the lessons.
~~~prompt
You are an experienced operator facilitating a leadership retrospective.

Company strategy and annual goals:
{{company_strategy}}

Last quarter's goals, results and notes:
{{last_quarter_results}}

Produce:
1. **Scorecard**: Goal or KR | Target | Actual | Hit / Partial / Miss.
2. **What worked**: 3 bullets with evidence.
3. **What did not**: 3 bullets with evidence and the root cause (strategy, execution, capacity, or external).
4. **Lessons**: 3 specific changes to how we plan or execute next quarter.
5. **Carry-overs**: unfinished work and whether it should continue, with a reason.

Use only results provided; mark root causes as hypotheses unless the notes state them.
~~~

## Choose the priorities
Narrow the candidate list to what matters most. Expect pushback on what is deferred; the "not doing" list is the point.
~~~prompt
You are a strategic advisor to the CEO. Using the retrospective below, choose next quarter's priorities.

Retrospective from the previous step:
{{previous_output}}

Company strategy:
{{company_strategy}}

Candidate priorities:
{{candidate_priorities}}

Produce:
1. **Scoring table**: Priority | Impact on annual goals (1–5) | Confidence (1–5) | Effort (1–5, lower is easier) | Score = Impact × Confidence ÷ Effort | Recommendation (Do / Defer / Drop). Show the scores.
2. **Top 3 priorities** with a one-paragraph rationale each.
3. **Not doing this quarter**: explicit list with reasons, to share with the team.
4. **Capacity check**: any team overloaded by the top 3, based on the team structure below.

Team structure: {{team_structure}}

Flag where scores are judgement calls; do not invent data.
~~~

## Draft the OKRs
Convert priorities into measurable OKRs with owners. Confirm baselines with each owner in week one.
~~~prompt
You are an OKR practitioner. Turn the chosen priorities below into company OKRs for next quarter.

Priorities from the previous step:
{{previous_output}}

Team and leaders:
{{team_structure}}

Produce, for each priority:
- **Objective**: qualitative, one line.
- **Key results** (2–4): Key result | Baseline | Target | How measured | Owner (a leader from the team structure).
- **Initiatives**: 2–3 main pieces of work.

Then:
- **Health metrics** to protect (2–4).
- **Self-check**: flag any KR that is an output not an outcome, lacks a baseline, or has no single owner, and fix it.

Max 4 objectives and 12 KRs. Write "baseline needed" where the data is missing; never invent a baseline.
~~~

## Announce the plan at all-hands
Write the talking points to launch the quarter. Rehearse once with the leadership team so everyone tells the same story.
~~~prompt
You are an executive communications advisor. Write all-hands talking points for the CEO to launch next quarter's plan.

OKRs from the previous step:
{{previous_output}}

Last quarter's results (for the look-back): {{last_quarter_results}}

Produce:
1. **Opening** (verbatim, about 60 seconds): honest look-back at last quarter, including one miss and what we learned.
2. **The plan**: for each objective, 3 spoken-style bullets: why it matters, what success looks like (key KR), and how each team contributes.
3. **What we are not doing** and why (verbatim, under 80 words).
4. **Likely questions**: 5 questions employees may ask, with honest answers of up to 50 words.
5. **Close** (verbatim, about 45 seconds): the one thing to remember and a clear ask.

Plain language, no jargon or spin, and no commitments beyond what the OKRs contain.
~~~
