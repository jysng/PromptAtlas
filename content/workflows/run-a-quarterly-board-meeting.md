---
title: "Run a Quarterly Board Meeting"
description: "Takes a CEO from quarterly results to a board-ready narrative, a timed agenda and pre-read, rehearsed answers to tough questions and post-meeting minutes and follow-ups."
category: "Business & Strategy"
profession: "Founder & Executive"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["board-meeting", "governance", "pre-read", "executive-communication"]
variables: ["company_name", "quarter", "quarter_results", "decisions_needed", "meeting_notes"]
time_saved: "5–7 hours"
verified_date: "2026-12"
---
## Shape the quarter's narrative
Decide the story before building slides. Check that the narrative is honest about misses and that every claim maps to a number.
~~~prompt
You are a CEO coach preparing {{company_name}} for its {{quarter}} board meeting.

Quarter results and updates (metrics vs plan, cash, product, customers, team, risks):
{{quarter_results}}

Decisions or input needed from the board:
{{decisions_needed}}

Produce:
1. **The narrative in one sentence**: where the company stands and where it is heading.
2. **Three key messages** for the board, each backed by a figure from the results.
3. **Scorecard**: Metric | Actual | Plan | Status, using only figures provided.
4. **The hard truths**: 1–3 things the board will be worried about, stated plainly, with management's response.
5. **Strategic discussion topics**: the 2–3 questions where board input is most valuable, each framed as "Should we ___ or ___?".

Do not invent metrics. Flag any missing figure the board will expect (cash, burn, runway, pipeline).
~~~

## Build the agenda and pre-read
Turn the narrative into the agenda and pre-read memo. Send the pre-read at least 3 days before the meeting.
~~~prompt
You are a chief of staff. Using the narrative below, build the {{quarter}} board agenda and pre-read for {{company_name}}.

Narrative from the previous step:
{{previous_output}}

Decisions needed: {{decisions_needed}}

Produce:
1. **Agenda**: Time | Item | Type (Decision / Discussion / Information / Consent) | Lead. At least half the time on Discussion and Decision items; executive session at the end.
2. **Pre-read memo** (under 1,200 words): CEO summary (5 bullets, biggest worry included), scorecard, one section per discussion topic (context, options, management view, "The question for the board"), decisions requested with proposed resolution wording, and brief information items.
3. **Pre-wiring list**: which directors to brief before the meeting, on what, and why.
~~~

## Rehearse the tough questions
Stress-test the pre-read as a skeptical board would. Practise the low-confidence answers out loud.
~~~prompt
You are a demanding independent director with operating and investing experience. Review the pre-read below for {{company_name}}.

Agenda and pre-read from the previous step:
{{previous_output}}

Produce:
1. **Tough questions**: 10 questions directors are likely to ask, ordered by likelihood, each with a suggested answer of up to 60 words (using only facts in the pre-read) and a confidence rating.
2. **Weak spots** in the memo: unsupported claims, confusing numbers, missing context, with a fix for each.
3. **Likely objections** to each decision requested and how to address them.
4. **Backup material** to have ready (up to 4 items).

Be blunt; the goal is no surprises in the room.
~~~

## Write the minutes and follow-ups
Run this after the meeting with your notes. Have the company secretary or counsel review the minutes before circulating.
~~~prompt
You are a company secretary drafting board minutes for {{company_name}}'s {{quarter}} meeting.

Preparation materials from the previous steps (for context):
{{previous_output}}

Raw notes from the meeting:
{{meeting_notes}}

Produce:
1. **Draft minutes**: attendees, quorum confirmation (if noted), summary of each agenda item, and resolutions passed with exact wording and vote outcome. Record discussion at summary level without attributing opinions to individuals unless the notes do so.
2. **Action items**: table: Action | Owner | Due date | Source agenda item.
3. **Follow-up email to directors** (under 150 words): thanks, decisions made, actions and owners, date of next meeting.
4. **Items to verify**: anything in the notes that was ambiguous or that must be checked before the minutes are approved.

Use only what the notes record; never add resolutions, votes or statements that are not in them.
~~~
