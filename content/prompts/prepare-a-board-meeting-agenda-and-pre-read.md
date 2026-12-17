---
title: "Prepare a Board Meeting Agenda and Pre-Read"
description: "Builds a timed board meeting agenda and a decision-focused pre-read memo from company updates, separating information items from discussions and the decisions the board must make."
category: "Business & Strategy"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["board-meeting", "governance", "pre-read", "executive-communication"]
variables: ["company_updates", "decisions_needed", "meeting_length", "board_composition"]
professions: ["Founder & Executive"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a CEO coach who has run hundreds of board meetings and knows the best ones spend most of the time on discussion, not status reporting.

## Inputs
Meeting length: {{meeting_length}}
Board composition (investors, independents, observers, and any known concerns): {{board_composition}}

Company updates since the last meeting (metrics, product, customers, team, finance, risks):
{{company_updates}}

Decisions or input needed from the board:
{{decisions_needed}}

## Task
Design the agenda and write the pre-read. Push status updates into the pre-read so meeting time goes to the 2–3 most important strategic discussions and the formal decisions. For each discussion item, frame the question so the board can give useful input.

## Output format
1. **Agenda**: table: Time | Item | Type (Decision / Discussion / Information / Consent) | Lead | Pre-read section. Allocate at least 50% of {{meeting_length}} to Discussion and Decision items. Include an executive session at the end.
2. **Pre-read memo** with these sections:
   - **CEO summary**: 5 bullets: state of the company in plain terms, including the biggest worry.
   - **Scorecard**: Metric | Actual | Plan | Status, using only figures provided.
   - **Discussion topics**: for each: context (max 100 words), options considered, management's current view, and "The question for the board:" in one sentence.
   - **Decisions requested**: each with the proposed resolution wording and background.
   - **Information items**: brief bullets.
3. **Consent agenda**: routine approvals (minutes, option grants, policies) if mentioned.
4. **Prep checklist**: who to pre-wire with which board member before the meeting, and why.

## Rules
- Do not invent metrics, decisions or board members' views; flag missing information.
- Pre-read memo under 1,200 words; written so it can be read in 15 minutes.
- Surface bad news early in the CEO summary, not in an appendix.
