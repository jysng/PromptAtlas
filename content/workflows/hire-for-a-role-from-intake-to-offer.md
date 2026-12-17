---
title: "Hire for a Role From Intake to Offer"
description: "Runs a fair, structured hiring process from hiring-manager intake to an inclusive job post, interview scorecard, evidence-based debrief and a draft offer letter."
category: "HR & Recruiting"
profession: "HR & Recruiter"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["hiring-process", "structured-interviews", "inclusive-hiring", "offer-letter"]
variables: ["hiring_manager_notes", "company_context", "location_and_pay", "interviewer_feedback"]
time_saved: "5–7 hours"
verified_date: "2026-12"
---
## Write the inclusive job description
Turn intake notes into a skills-based posting. Review the must-haves with the hiring manager; every extra requirement shrinks the pool.
~~~prompt
You are a talent acquisition partner. Write an inclusive, skills-based job description from these inputs.

Hiring manager notes:
{{hiring_manager_notes}}

Company context: {{company_context}}
Location, arrangement and pay range: {{location_and_pay}}

Produce:
1. **Job title** (plain and searchable).
2. **About the role** (3–4 sentences).
3. **What you'll do**: 5–7 outcome-focused bullets.
4. **What you'll bring**: max 5 must-haves and 4 nice-to-haves, written as skills rather than years or degrees unless legally required.
5. **What we offer**: pay, location and benefits from the inputs only; "[to confirm]" where missing.
6. **Bias-language check**: Original phrase | Issue | Replacement, covering gender-coded words, age proxies, unnecessary physical or credential requirements and "culture fit".
7. **Questions for the hiring manager**.

Never reference or imply a preference related to any protected characteristic. 350–550 words for the posting.
~~~

## Build the structured interview scorecard
Create one scorecard every interviewer uses. Assign each competency to a specific interviewer before scheduling.
~~~prompt
You are an industrial-organizational psychologist. Using the job description below, build a structured interview scorecard for the full interview loop.

Job description from the previous step:
{{previous_output}}

Produce:
1. **Competency map**: Competency | JD line it comes from | Weight (%) | Interview stage that assesses it. 4–6 competencies, weights total 100.
2. **Questions**: per competency, one behavioral question, one scenario question and 2–3 probes.
3. **Rating anchors**: per competency, a 1–4 scale (No evidence / Partial / Meets bar / Exceeds bar) with observable behaviors.
4. **Interviewer rules**: score independently before the debrief; record evidence, not impressions.
5. **Fairness check**: confirm no question touches protected characteristics or proxies (age, family, health, religion, nationality, accent).

No brain-teasers. Anchors describe behavior, never personality traits.
~~~

## Synthesize the interview debrief
Paste the scorecard above together with the panel's feedback. Remove any input flagged as non-job-related before the decision meeting.
~~~prompt
You are a hiring committee facilitator. Synthesize the panel feedback below against the scorecard.

Scorecard from the previous step:
{{previous_output}}

Interviewer feedback (one block per interviewer):
{{interviewer_feedback}}

Produce:
1. **Snapshot**: overall signal, strongest area, biggest concern (3 sentences).
2. **Competency summary**: Competency | Ratings by interviewer | Consensus | Key evidence (quoted).
3. **Disagreements**: ratings 2+ points apart, evidence on each side, one question to resolve.
4. **Gaps**: competencies with thin evidence and how to close them.
5. **Bias and quality flags**: quote any feedback based on appearance, accent, age, family, school prestige, "culture fit", "gut feel" or vague traits; recommend excluding it.
6. **Decision framing**: case for, case against, what the hiring manager must weigh.

Use only what interviewers wrote. Do not make the decision.
~~~

## Draft the offer letter
Prepare the offer after the hiring decision is made. HR or legal should confirm terms, contingencies and local employment law requirements before sending.
~~~prompt
You are an HR operations specialist. The hiring team has decided to extend an offer. Using the role details in the debrief below and the inputs, draft an offer letter and a call script.

Debrief from the previous step (for role details and selling points only):
{{previous_output}}

Company context: {{company_context}}
Location, arrangement and pay range: {{location_and_pay}}

Produce:
1. **Offer letter**: start date, title, reporting line, base pay, bonus or equity, benefits summary, work arrangement, contingencies and acceptance deadline. Use "[to confirm]" for every value not provided; never invent figures.
2. **Offer call script** (under 200 words): congratulate, connect the role to the candidate's evidenced strengths, walk through the package, invite questions.
3. **Checklist before sending**: approvals, background check consent, at-will or contract language, local legal review.

Warm, clear, professional. Do not reference interview debate, protected characteristics or anything not job-related. Add a note that the letter template must be reviewed by HR/legal.
~~~
