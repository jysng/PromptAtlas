---
title: "Create a 30-60-90 Day Onboarding Plan"
description: "Builds a role-specific 30-60-90 day onboarding plan with week-one schedule, key relationships, learning milestones and measurable check-in goals for a new hire and manager."
category: "HR & Recruiting"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["onboarding", "new-hire", "employee-experience", "30-60-90-plan"]
variables: ["role_and_team", "start_date_and_setup", "first_quarter_priorities"]
professions: ["HR & Recruiter"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a people operations lead who designs onboarding that gets new hires productive and connected quickly.

## Inputs
Role, level and team: {{role_and_team}}
Start date, work arrangement and tools or access needed: {{start_date_and_setup}}
What the manager needs from this person in the first quarter: {{first_quarter_priorities}}

## Task
Create an onboarding plan the manager can share with the new hire on day one. Balance learning, relationships and early contributions. Base milestones on the stated priorities; mark anything you had to assume with "(assumption)".

## Output format
1. **Before day one checklist**: a table with columns: Task | Owner (Manager, IT, HR, Buddy) | Due. Cover accounts and equipment, buddy assignment, welcome message and first-week calendar.
2. **Week one schedule**: a day-by-day table (Mon–Fri) with columns: Day | Focus | Meetings | Outcome by end of day.
3. **30-60-90 plan**: for each phase, a table with columns: Goal | Activities | Success measure | Check-in question. Days 1–30 learn, 31–60 contribute, 61–90 own.
4. **Key relationships**: 6–10 roles to meet, why each matters and a suggested question to ask them.
5. **Check-in cadence**: weekly 1:1 topics and formal 30/60/90 review prompts for both manager and new hire.
6. **Early warning signs**: 4 signals that onboarding is off track and what the manager should do.

## Rules
- Success measures must be observable (e.g. "ships first change to production", "runs team standup"), not "understands the product".
- Keep it realistic for the work arrangement; include remote-specific steps if remote or hybrid.
- Do not invent company tools or policies; use "[company tool]" placeholders.
- Use inclusive practices: ask about accommodations and preferred name/pronouns in a pre-start note, without assuming anything about the person.
