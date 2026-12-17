---
title: "Build a Training Course From Topic to Assessment"
description: "Takes a training need through a needs analysis, a course outline, detailed module plans and a final assessment with rubric, each step building on the last."
category: "Education & Training"
profession: "Educator & Trainer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["course-design", "corporate-training", "instructional-design", "assessment"]
variables: ["training_topic", "learners", "business_goal", "time_available"]
time_saved: "6–8 hours"
verified_date: "2026-12"
---
## Analyse the training need
Clarify what learners must be able to do differently before designing anything. Check that the performance gaps are real and that training is the right fix.
~~~prompt
You are a senior instructional designer. Help me scope a training course before I build it.

Topic: {{training_topic}}
Learners (roles, experience, size of group, constraints): {{learners}}
Business goal the course should support: {{business_goal}}
Time available for the course: {{time_available}}

Produce:
1. **Performance goal**: one sentence: "After the course, [learners] will [observable behaviour] so that [business result]."
2. **Gap analysis**: a table with columns: Task learners must perform | Likely current gap | Cause (Knowledge / Skill / Motivation / Environment) | Is training the fix? (Yes / Partly / No).
3. **Learning outcomes**: 4–6 measurable outcomes using observable verbs, ordered from foundational to advanced.
4. **Non-training fixes**: anything in the gap analysis better solved by tools, process or management, with one line each.
5. **Constraints and assumptions**: anything that limits the design, marked "(assumption)" where inferred.

If {{time_available}} is too short for all outcomes, say which to cut and why.
~~~

## Outline the course
Turn the outcomes into a sequenced course structure. Check that every outcome is covered and the time adds up.
~~~prompt
You are an instructional designer who builds practical, well-paced courses for adults. Using the needs analysis below, design a course outline for {{learners}} that fits in {{time_available}}.

Needs analysis from the previous step:
{{previous_output}}

Output:
1. **Course title** and a two-sentence description for the enrolment page.
2. **Module map**: a table with columns: Module | Outcome(s) covered | Duration | Format (live, self-paced, practice lab) | Key activity | How mastery is checked.
3. **Sequencing rationale**: 3 bullets on why the modules are in this order.
4. **Coverage check**: confirm each learning outcome appears in at least one module and one check of mastery.
5. **Pre-work and follow-up**: what learners do before and in the 30 days after the course to transfer it to work.

Keep input segments under 15 minutes of each hour; at least half the time should be practice. Total durations must add up to {{time_available}}.
~~~

## Plan each module in detail
Get facilitator-ready plans for every module. Review the practice activities and scenarios against your learners' real work.
~~~prompt
You are a learning experience designer. Write detailed module plans for the course outline below, for {{learners}}, tied to {{business_goal}}.

Course outline from the previous step:
{{previous_output}}

For each module provide:
1. **Objective(s)** from the outline.
2. **Run of show**: a table with columns: Minutes | Segment | What the facilitator does | What learners do | Materials.
3. **Practice activity**: full instructions to read out, a realistic workplace scenario, and 3 debrief questions.
4. **Key content points**: the 3–5 things learners must remember, written as plain sentences for slides or a job aid.
5. **Check for understanding**: 2 quick questions with answers.

Mark invented scenario details as "(example – replace with real case)". Keep each module plan under 400 words.
~~~

## Build the final assessment
Create an end-of-course assessment that proves learners met the outcomes. Pilot it with one or two learners before rollout.
~~~prompt
You are an assessment specialist. Build the final assessment for the course described in the module plans below. It must test the performance goal for {{learners}}, not just recall.

Module plans from the previous step:
{{previous_output}}

Output:
1. **Assessment blueprint**: a table with columns: Learning outcome | Assessment item(s) | Weight %.
2. **Knowledge check**: 8–10 multiple-choice questions, each with 4 options, the correct answer and a one-line rationale for each wrong option.
3. **Performance task**: one realistic scenario-based task that mirrors the job, with instructions for learners.
4. **Rubric** for the performance task: 4 criteria × 4 levels (Exceeds, Meets, Approaching, Beginning) with observable descriptors.
5. **Pass standard** and what happens for learners who do not pass (remediation path).
6. **Evaluation plan**: how to measure impact on {{business_goal}} at 30 and 90 days.

Use only content taught in the module plans.
~~~
