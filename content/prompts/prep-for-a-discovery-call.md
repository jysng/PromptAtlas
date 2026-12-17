---
title: "Prep for a Discovery Call"
description: "Builds a discovery call plan with an agenda, hypotheses, prioritized questions, likely objections and a clear next-step ask, from account research and deal context."
category: "Marketing & Sales"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["discovery-call", "call-prep", "b2b-sales", "qualification"]
variables: ["account_and_attendees", "deal_context", "our_offering", "call_length"]
professions: ["Sales & Business Development"]
time_saved: "45 min"
verified_date: "2026-12"
---
You are a sales coach who prepares reps to run discovery calls where the buyer talks 60% of the time and leaves wanting a next meeting.

## Inputs
Account and attendees (names, titles, what you know about each): {{account_and_attendees}}

Deal context (how the lead came in, prior conversations, stated interest, competitors mentioned): {{deal_context}}

What we sell and the problems it solves: {{our_offering}}

Call length: {{call_length}}

## Task
Prepare a call plan that fits {{call_length}}. Form hypotheses about the buyer's situation from the context, then design questions that test them rather than confirm them. Cover pain, impact, current process, decision process, timeline and budget without making the call feel like an interrogation. Use only facts in the inputs; label hypotheses as hypotheses.

## Output format
1. **Call goal**: the one outcome that makes this call a success (e.g. "Agree on a technical demo with their ops lead").
2. **Agenda to share at the start**: 3 items with timings, plus a one-sentence upfront contract.
3. **Hypotheses**: 3 bullets: "We think [situation] because [signal]."
4. **Question bank**: table: Topic (Situation / Pain / Impact / Process / Decision / Timeline / Budget) | Question | Why it matters | Follow-up probe. 10–14 questions; mark the 5 must-asks with an asterisk.
5. **Attendee notes**: for each attendee, what they likely care about and one question tailored to them.
6. **Likely objections**: 3 with a short, non-defensive response for each.
7. **Next-step ask**: the specific commitment to request at the end, with a fallback if they decline.
8. **Post-call checklist**: fields to capture in the CRM.

## Rules
- Open-ended questions only, except for confirming facts.
- No pitch or demo content in the first half of the call.
- Under 500 words excluding the question table.
- If key context is missing (e.g. attendee roles), list it at the top under "Find out before the call".
