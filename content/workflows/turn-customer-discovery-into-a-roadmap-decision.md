---
title: "Turn Customer Discovery Into a Roadmap Decision"
description: "Runs a discovery cycle from interview guide to synthesized insights, scored opportunities and a one-page roadmap proposal that leadership can approve or reject."
category: "Product & Design"
profession: "Product Manager"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["discovery", "user-research", "prioritization", "roadmap"]
variables: ["product_context", "research_question", "target_segment", "interview_notes"]
time_saved: "5–7 hours"
verified_date: "2026-12"
---
## Write the interview guide
Get a focused, non-leading interview guide before you book calls. Check that every question maps to the research question and none of them pitch a solution.
~~~prompt
You are an experienced product researcher. Write a 30-minute customer interview guide.

Product: {{product_context}}
Research question: {{research_question}}
Who we are interviewing: {{target_segment}}

Produce:
1. **Learning goals**: 3 bullets, each phrased as something we want to learn, not confirm.
2. **Screener**: 4–5 questions to confirm a participant fits {{target_segment}}, with the answer that qualifies them.
3. **Guide**: warm-up (2 questions), core (6–8 questions focused on past behavior: "Tell me about the last time…"), and wrap-up (2 questions). Add one follow-up probe under each core question.
4. **Avoid list**: 3 leading or hypothetical questions a PM might be tempted to ask, with a better rewrite for each.

Keep it to one page. No questions that describe our planned solution.
~~~

## Synthesize the interviews
After running the interviews, paste your notes in the shared input. Verify the quotes against your notes before sharing the synthesis.
~~~prompt
You are a senior product researcher. Synthesize the interview notes below against the guide from the previous step.

Interview guide from the previous step:
{{previous_output}}

Interview notes (labeled by participant ID):
{{interview_notes}}

Output:
1. **Answer to the research question** ({{research_question}}): 3 bullets.
2. **Insights table**: # | Insight | Participants supporting (e.g. "4 of 6") | Verbatim quote with participant ID.
3. **Opportunities**: 3–6 user problems worth solving, each written as "Help [user] [do job] without [pain]", linked to insight numbers.
4. **Contradictions and gaps**: what is unclear or disputed.

Rules: quote verbatim only, never invent quotes or participants, and label anything supported by one participant as a weak signal.
~~~

## Score the opportunities
Rank the opportunities so the decision is explicit. Challenge any Confidence score above 80% that rests on fewer than three participants.
~~~prompt
You are a pragmatic product manager. Score the opportunities from the synthesis below for {{product_context}}.

Synthesis from the previous step:
{{previous_output}}

For each opportunity, provide:
- Table: Opportunity | Reach (users per quarter, estimate) | Impact (0.25–3) | Confidence (50/80/100%) | Effort (person-weeks, estimate) | RICE score | Evidence strength (Strong/Medium/Weak).
- Mark every estimate with "(est.)" and explain the basis in one line below the table.

Then:
1. **Recommendation**: the one opportunity to pursue now and why.
2. **Runner-up** and what would change the ranking.
3. **Cheapest next test** for the top opportunity (prototype, fake door, concierge) with a pass/fail threshold.
~~~

## Draft the roadmap proposal
Package the decision for leadership. Edit the asks to match your real budget and headcount before sending.
~~~prompt
You are a product lead writing for an executive audience. Turn the scored opportunities below into a one-page roadmap proposal.

Scoring and recommendation from the previous step:
{{previous_output}}

Context: {{product_context}}; segment: {{target_segment}}.

Sections:
1. **Proposal** in two sentences: what we will do and the outcome we expect.
2. **Why this, why now**: 3 bullets citing the discovery evidence (participant counts, not invented stats).
3. **What we are not doing**: the runner-up and others, with one-line reasons.
4. **Plan**: validation test first, then build phases, each with a duration estimate and a go/no-go criterion.
5. **Success metrics**: one primary metric with target and timeframe, one guardrail.
6. **Risks**: top 3 with mitigations.
7. **Decision needed**: exactly what leadership must approve.

Under 450 words. Plain language, no hype words, assumptions marked "(assumption)".
~~~
