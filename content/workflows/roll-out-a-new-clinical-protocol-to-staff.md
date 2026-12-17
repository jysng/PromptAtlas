---
title: "Roll Out a New Clinical Protocol to Staff"
description: "Takes a new or revised clinical policy from a staff summary to a huddle briefing script, a competency check and an FAQ with a rollout tracker for unit leaders."
category: "Healthcare"
profession: "Healthcare Professional"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["clinical-protocol", "staff-education", "change-management", "compliance"]
variables: ["policy_text", "staff_audience", "go_live_date"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
## Summarise the protocol
Produce a faithful one-page summary of what staff must do. Check the ambiguities list with the policy owner before going further.
~~~prompt
You are a clinical educator. Summarise the policy below for frontline staff. You summarise only what the policy says; do not add clinical recommendations, reinterpret requirements or include any patient information.

Policy or protocol text: {{policy_text}}
Staff audience (roles, units, shifts): {{staff_audience}}
Go-live date: {{go_live_date}}

Produce:
1. **Purpose** in one sentence.
2. **Applies to / does not apply to**.
3. **Required steps**, numbered in the order performed, each with a policy section reference.
4. **What changed** from current practice, if the policy states it; otherwise "Not specified".
5. **Documentation and escalation** requirements as written.
6. **Ambiguities for the policy owner**: a table with columns: Section | Issue | Question. Include anything clinically uncertain.

Preserve "must", "should" and "may" exactly. Under 450 words excluding the table.
~~~

## Write the huddle briefing
Turn the summary into a short spoken briefing for shift huddles. Have the unit leader rehearse it once.
~~~prompt
You are a nurse educator who runs effective 5-minute safety huddles. Using the protocol summary below, write a huddle briefing for {{staff_audience}} ahead of go-live on {{go_live_date}}.

Protocol summary from the previous step:
{{previous_output}}

Output:
1. **Huddle script** (spoken, under 400 words, about 5 minutes): why the change matters, the 3–5 steps staff must remember, what changes on {{go_live_date}}, and where to find the full policy.
2. **Three key messages** for a poster or badge card, each under 12 words.
3. **Anticipated questions**: 4 likely questions with answers drawn only from the summary; write "[Refer to policy owner]" where the summary does not answer them.

Do not add requirements that are not in the summary.
~~~

## Build the competency check
Create a short knowledge check and skills observation to confirm staff are ready. Review the answers against the full policy.
~~~prompt
You are a clinical education specialist. Using the briefing and summary below, build a competency check for {{staff_audience}}.

Briefing from the previous step:
{{previous_output}}

Output:
1. **Knowledge check**: 6–8 scenario-based multiple-choice questions, each with 4 options, the correct answer and a one-line rationale referencing the policy step. Use generic scenarios with no patient identifiers.
2. **Skills observation checklist**: a table with columns: Step | Observed (Yes/No) | Comments, for any hands-on steps.
3. **Pass standard** and what happens if a staff member does not pass.

Keep every answer consistent with the protocol; flag any question where the policy is ambiguous.
~~~

## Prepare the FAQ and rollout tracker
Finish with an FAQ for the intranet and a tracker for unit leaders. Update the FAQ after the first week of questions.
~~~prompt
You are a clinical operations lead planning a protocol rollout with a go-live date of {{go_live_date}} for {{staff_audience}}.

Competency materials from the previous step:
{{previous_output}}

Output:
1. **Staff FAQ**: 8–10 questions and answers in plain language, drawn only from the materials above; mark anything unanswered "[Policy owner to confirm]".
2. **Rollout tracker**: a table with columns: Task | Owner role | Due (relative to go-live, e.g. "GL-14 days") | Done when. Cover policy owner sign-off, huddle schedule across all shifts, competency completion target, updating order sets or forms if referenced, communication to night and weekend staff, and a 30-day post-go-live review.
3. **Go-live announcement**: an email under 120 words for unit leaders to send.
~~~
