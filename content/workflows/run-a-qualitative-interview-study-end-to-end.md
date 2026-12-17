---
title: "Run a Qualitative Interview Study End to End"
description: "Takes an interview study from research plan and discussion guide through thematic coding of transcripts to a findings brief with recommendations for decision makers."
category: "Research & Analysis"
profession: "Researcher & Analyst"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["user-interviews", "qualitative-research", "thematic-analysis", "insights"]
variables: ["research_goal", "participant_profile", "session_length", "transcripts", "audience"]
time_saved: "6–8 hours"
verified_date: "2026-12"
---
## Write the research plan
Agree what the study must answer before recruiting. Share the plan with stakeholders and confirm the objectives and the decision it informs.
~~~prompt
You are a senior qualitative researcher. Write a one-page research plan.

Research goal: {{research_goal}}
Participants: {{participant_profile}}
Audience for the results: {{audience}}

Produce:
1. **Decision to inform**: one sentence.
2. **Research objectives**: 3–5 objectives, each phrased as a question the study will answer.
3. **Method and sample**: interview format, number of participants with rationale, segments to balance across.
4. **Screener criteria**: must have / must not have, 4–6 items.
5. **Out of scope**: questions this study will not answer and a better method for each.
6. **Risks**: recruitment, bias, timing, with mitigations.

Keep it under 400 words. Mark assumptions with "(assumption)".
~~~

## Build the discussion guide
Turn the plan into a timed, non-leading guide. Do a dry run with a colleague and cut questions marked "(if time)" if it overruns.
~~~prompt
You are an expert interviewer. Write a discussion guide for {{session_length}} sessions based on the research plan below.

Research plan from the previous step:
{{previous_output}}

Include:
1. Intro and consent script (verbatim, under 90 words).
2. Warm-up questions (2–3).
3. Core blocks mapped to each objective: 2–4 questions per block, each with 2–3 probes and a note on what to listen for. Ask about specific past experiences, not hypotheticals.
4. Wrap-up.
5. Timings per section that add up to {{session_length}}.
6. A note-taker template: Participant | Key quotes | Behaviours | Pain points | Surprises.

No leading, double-barrelled or yes/no core questions. Mark lower-priority questions "(if time)".
~~~

## Code the transcripts into themes
Run this after the interviews. Spot-check a few quotes against the original transcripts to confirm they are verbatim.
~~~prompt
You are a rigorous qualitative analyst. Code the interview transcripts below against the study objectives, then identify themes.

Discussion guide from the previous step (its blocks map to the study objectives):
{{previous_output}}

Transcripts (labelled by participant ID):
{{transcripts}}

Produce:
1. **Codebook**: Code | Definition | Participants (count and IDs).
2. **Themes**: 3–6 themes, each with a one-sentence claim, prevalence by participant count, 2–3 verbatim quotes with IDs, and the objective it answers.
3. **Divergent cases** that contradict the main themes.
4. **Objective coverage**: table: Objective | Answered? (Yes / Partly / No) | Key theme(s).

Quote verbatim only, never invent quotes, report counts not percentages, and label thinly supported themes "tentative".
~~~

## Write the findings brief
Produce the brief for {{audience}}. Check that each recommendation traces back to a theme with evidence.
~~~prompt
You are a lead researcher writing for {{audience}}. Turn the thematic analysis below into a findings brief.

Thematic analysis from the previous step:
{{previous_output}}

Sections:
1. **Executive summary**: 3 bullets and one recommended action.
2. **What we did**: method, sample, dates in 2–3 sentences.
3. **Key insights**: 3–5, each with a full-sentence headline, evidence (quote or count), strength (Strong / Moderate / Emerging) and implication.
4. **Recommendations**: table: Recommendation | Based on insight # | Effort (S/M/L) | Owner role.
5. **Open questions** and suggested follow-up research.

Under 800 words. Use only what the analysis supports; do not turn qualitative counts into population percentages.
~~~
