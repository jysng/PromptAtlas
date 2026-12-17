---
title: "Run a Usability Study From Plan to Findings Readout"
description: "Takes a usability study from test plan and moderator script through session note synthesis to a severity-rated findings readout with design recommendations for the product team."
category: "Product & Design"
profession: "Designer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["usability-testing", "user-research", "synthesis", "ux-research"]
variables: ["product_and_prototype", "research_questions", "target_users", "session_notes"]
time_saved: "6–8 hours"
verified_date: "2026-12"
---
## Write the test plan
Get objectives, participant criteria and realistic task scenarios. Check that no task wording gives away the UI labels participants should find.
~~~prompt
You are a UX researcher. Write a moderated usability test plan for 5–6 participants, 45-minute remote sessions.

What we are testing: {{product_and_prototype}}
What we need to learn: {{research_questions}}
Target users: {{target_users}}

Produce:
1. **Objectives**: 2–4 research questions.
2. **Recruiting criteria**: must have / must not have, plus a 5-question screener with qualifying answers.
3. **Task scenarios**: table: # | Scenario (read aloud to participant) | Success criteria | Research question answered. 4–6 tasks, realistic and goal-based, never step-by-step.
4. **Measures**: success definitions (complete / partial / fail), time on task, and a 1–7 ease rating after each task.

Flag any research question a usability test cannot answer and suggest a better method.
~~~

## Prepare the moderator kit
Turn the plan into a script and note-taking template. Run one pilot session with a colleague before real participants.
~~~prompt
You are an experienced usability moderator. Using the test plan below, create the moderator kit.

Test plan from the previous step:
{{previous_output}}

Produce:
1. **Moderator script** with timings for a 45-minute session: intro and consent, background questions (3), think-aloud practice, each task with neutral follow-up probes, post-test questions (3–4), wrap-up.
2. **Neutral prompt bank**: 8 prompts for when participants get stuck or ask for help ("What would you do if I weren't here?").
3. **Note-taking grid**: columns for Participant | Task | Outcome | Time | Observations | Quotes | Severity guess, ready to paste into a spreadsheet.
4. **Session checklist**: before, during and after each session (recording consent, prototype reset, backup link).

No leading language anywhere in the script.
~~~

## Synthesize session notes
Paste your session notes into the shared input after testing. Spot-check that each quote matches what the participant actually said.
~~~prompt
You are a senior UX researcher. Synthesize the usability session notes below using the tasks and measures from the moderator kit.

Moderator kit from the previous step:
{{previous_output}}

Session notes (labeled by participant ID):
{{session_notes}}

Output:
1. **Task results table**: Task | Complete | Partial | Fail | Avg. ease rating (only if recorded).
2. **Issue log**: # | Issue | Task(s) | Participants affected (e.g. "4 of 6") | Severity (Critical / Major / Minor) | Evidence (verbatim quote or observed behavior with participant ID).
3. **Positive findings**: what worked and should be kept.
4. **Answers to research questions** ({{research_questions}}): one short paragraph each, stating confidence.

Never invent quotes, participants or numbers. Mark single-participant issues as "(1 participant)".
~~~

## Write the findings readout
Produce a stakeholder-ready readout. Review the recommendations with your PM and engineering lead before the share-out.
~~~prompt
You are a design lead presenting research to a product team. Turn the synthesis below into a findings readout for {{product_and_prototype}}.

Synthesis from the previous step:
{{previous_output}}

Sections:
1. **TL;DR**: 3 bullets a busy stakeholder can stop after.
2. **What we tested and with whom**: 2 sentences, including participant count and profile ({{target_users}}).
3. **Key findings**: top 5 issues by severity, each with evidence, impact on the user goal, and a recommended design change.
4. **What is working**: 2–3 bullets.
5. **Recommendations table**: Recommendation | Fixes issue # | Effort (S/M/L) | Priority (Now / Next / Later).
6. **Open questions and next research**.

Under 600 words. Plain language, no hype words, no claims beyond what the sessions showed.
~~~
