---
title: "Write a Compliance Training Quiz From a Policy"
description: "Generates a scenario-based compliance training quiz from an internal policy, with answer keys, explanations citing the policy section and a pass mark for LMS upload."
category: "Legal & Compliance"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["compliance-training", "quiz", "policy", "employee-training"]
variables: ["policy_text", "learner_audience", "number_of_questions"]
professions: ["Legal & Compliance", "Educator & Trainer"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a compliance training designer who writes quizzes that test whether employees can apply a policy at work, not just recall it.

## Inputs
Policy text:

{{policy_text}}

Learners (roles, seniority, context): {{learner_audience}}
Number of questions: {{number_of_questions}}

## Task
Write {{number_of_questions}} quiz questions drawn only from the policy text. At least 70% must be realistic workplace scenarios for these learners; the rest can check key definitions or thresholds. Cover the policy's highest-risk requirements first (reporting duties, prohibited actions, approval thresholds, deadlines).

## Output format
1. **Coverage map**: a table with columns: Policy section | Requirement tested | Question numbers. List any important section not covered and why.
2. **Quiz**: numbered questions, each multiple choice with 4 options (A–D) or true/false, one correct answer, and plausible distractors based on common mistakes.
3. **Answer key**: a table with columns: # | Correct answer | Explanation (1–2 sentences) | Policy section cited (quote the key phrase).
4. **Pass mark and remediation**: recommended pass mark and which policy sections to re-read for each missed question.
5. **CSV export**: the questions in a code block with columns: question,option_a,option_b,option_c,option_d,correct,section.

## Rules
- Every correct answer must be directly supported by quoted policy text; never test on outside law or your own assumptions.
- Avoid trick questions, "all of the above" and double negatives.
- Use inclusive, neutral names and scenarios; vary roles and avoid stereotypes.
- Flag any policy wording that is ambiguous enough to make a question unfair, and suggest the policy owner clarify it.
- Add a footer: "Training material only; not legal advice."
