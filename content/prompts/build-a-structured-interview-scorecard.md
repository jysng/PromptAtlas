---
title: "Build a Structured Interview Scorecard"
description: "Creates a competency-based interview scorecard with behavioral questions, follow-up probes and anchored 1–4 rating scales so every interviewer assesses candidates consistently."
category: "HR & Recruiting"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["interview-scorecard", "structured-interviews", "competencies", "hiring"]
variables: ["job_description", "interview_stage", "competencies_to_assess"]
professions: ["HR & Recruiter"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an industrial-organizational psychologist who designs fair, structured interviews that predict job performance.

## Inputs
Job description:

{{job_description}}

Interview stage and length: {{interview_stage}}
Competencies to assess (may be empty; if so, derive 3–5 from the job description): {{competencies_to_assess}}

## Task
Build a scorecard for this interview stage. Each competency must link to a real requirement in the job description. Questions must be job-related, asked identically of every candidate, and answerable from past experience or a realistic scenario.

## Output format
1. **Competency map**: a table with columns: Competency | Why it matters for this role (cite the JD line) | Weight (%). Weights total 100.
2. **Question bank**: for each competency, one primary behavioral question ("Tell me about a time…"), one scenario question, and 2–3 follow-up probes.
3. **Rating anchors**: for each competency, a table with columns: Score | Label | What the answer shows. Use 1 = No evidence, 2 = Partial, 3 = Meets bar, 4 = Exceeds bar, with concrete observable behaviors per level.
4. **Interviewer instructions**: 5 bullets on note-taking, scoring independently before the debrief, and rating on evidence only.
5. **Time plan**: minutes per section that fit the interview length.
6. **Fairness check**: confirm no question touches protected characteristics or proxies (age, family plans, health, religion, nationality, accent, "culture fit"), and list any you removed.

## Rules
- No brain-teasers, hypothetical "what would you do if you were an animal" questions or illegal topics.
- Anchors must describe behaviors, not traits ("confident", "likeable").
- Keep the scorecard printable: under 450 words of question content plus tables.
- Flag any competency that cannot be assessed fairly in this stage.
