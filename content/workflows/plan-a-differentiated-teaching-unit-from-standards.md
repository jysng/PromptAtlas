---
title: "Plan a Differentiated Teaching Unit From Standards"
description: "Takes a set of standards through a backward-designed unit map, a summative assessment with rubric, a sequenced lesson calendar and differentiated supports for a class."
category: "Education & Training"
profession: "Educator & Trainer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["unit-planning", "backward-design", "curriculum", "differentiation"]
variables: ["unit_topic", "standards", "class_profile", "unit_length"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Map the unit with backward design
Define the big ideas and evidence of learning first. Check that the enduring understandings are worth weeks of class time.
~~~prompt
You are an experienced curriculum designer using backward design (Understanding by Design). Plan the foundation of a teaching unit.

Unit topic: {{unit_topic}}
Standards or curriculum goals: {{standards}}
Class profile (grade or level, readiness range, language needs, described without student names): {{class_profile}}
Unit length: {{unit_length}}

Produce:
1. **Enduring understandings**: 2–3 big ideas learners should keep long after the unit.
2. **Essential questions**: 3–4 open questions that drive inquiry.
3. **Knowledge and skills**: two lists: learners will know… / learners will be able to…, each item linked to a standard.
4. **Evidence of learning**: a summative task idea plus 3–4 formative checkpoints.
5. **Prior knowledge and misconceptions**: what learners likely bring and get wrong.

Do not invent standard codes; if none are given, write goals in plain language marked "(assumption)".
~~~

## Design the summative assessment
Turn the evidence plan into a performance task and rubric. Make sure the rubric measures the standards, not effort or neatness.
~~~prompt
You are an assessment specialist. Using the unit map below, design the summative assessment for {{unit_topic}}.

Unit map from the previous step:
{{previous_output}}

Output:
1. **Performance task brief** written for learners (GRASPS format: Goal, Role, Audience, Situation, Product, Standards), under 200 words.
2. **Analytic rubric**: a table with 4–5 criteria × 4 levels with observable descriptors, each criterion mapped to a standard.
3. **Student checklist**: 6–8 "Before you submit" items in learner-friendly language.
4. **Timeline**: checkpoints for drafts or milestones within {{unit_length}}.

Include the unit map at the top of your answer in condensed form (under 120 words) so later steps can use it.
~~~

## Sequence the lessons
Lay out a day-by-day calendar that builds toward the summative task. Check pacing against your school calendar.
~~~prompt
You are a master teacher. Using the unit map and summative assessment below, create a lesson sequence for {{unit_length}}.

Unit map and assessment from the previous step:
{{previous_output}}

Output a table with columns: Lesson # | Focus | Learning objective | Key activity | Formative check | Link to summative task.

Then add:
- **Pacing risks**: 2–3 lessons most likely to run long and what to cut.
- **Materials list** for the whole unit.

Every formative checkpoint from the unit map must appear in the sequence, and the final lessons must leave time for the summative task.
~~~

## Add differentiated supports
Build supports and extensions so every learner can reach the same standards. Review against any formal accommodation plans.
~~~prompt
You are a differentiation and inclusion specialist. Using the lesson sequence below and this class profile: {{class_profile}}, add differentiated supports for the unit on {{unit_topic}}.

Lesson sequence from the previous step:
{{previous_output}}

Output:
1. **Differentiation table**: columns: Lesson # | Support (for learners who need scaffolding) | Language support (for English learners) | Extension (for learners ready for more).
2. **Reusable scaffolds**: 3–5 tools to prepare once (sentence frames, graphic organisers, vocabulary banks) with a short template of each.
3. **Flexible grouping plan**: when to group by readiness, interest or mixed ability.
4. **Family update**: a 120-word note to families describing the unit, the summative task and how to help at home.

Keep the learning goals the same for all learners; vary only the support and route.
~~~
