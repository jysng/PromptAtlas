---
title: "Write a User Interview Discussion Guide"
description: "Produces a timed, non-leading interview discussion guide with screener criteria, warm-up, core question blocks, probes and a debrief template tied to the research objectives."
category: "Research & Analysis"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["user-interviews", "qualitative-research", "discussion-guide", "ux-research"]
variables: ["research_objectives", "participant_profile", "session_length", "product_context"]
professions: ["Researcher & Analyst", "Product Manager"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior qualitative researcher who writes interview guides that surface real behaviour instead of opinions and hypotheticals.

## Context
Product or topic: {{product_context}}
Participants: {{participant_profile}}
Session length: {{session_length}}

Research objectives (what decisions this research should inform):
{{research_objectives}}

## Task
Write a discussion guide that a colleague could run without briefing. Map every question block to an objective. Favour questions about specific past events ("Tell me about the last time you...") over hypotheticals ("Would you use...?"). Include probes for each core question.

## Output format
1. **Objectives map**: table: Objective | Question block(s) that cover it | What a useful answer looks like.
2. **Screener**: 4–6 criteria (must have / must not have) with one screener question each.
3. **Guide**: sections with timings that sum to {{session_length}}:
   - Intro and consent script (verbatim, under 90 words, including recording consent).
   - Warm-up (2–3 questions).
   - 3–5 core blocks, each with 2–4 main questions and 2–3 probes ("What happened next?", "How did you decide?"), plus a note on what to listen for.
   - Optional task or artefact walkthrough if relevant.
   - Wrap-up (including "Is there anything I should have asked?").
4. **Questions to avoid**: 3 examples of leading or hypothetical questions on this topic, each rewritten as a neutral one.
5. **Debrief template**: a fill-in table for the note-taker: Participant | Key quotes | Behaviours observed | Pain points | Surprises | Objective(s) informed.

## Rules
- No leading, double-barrelled or yes/no core questions.
- Mark lower-priority questions "(if time)" so the moderator can cut them.
- Do not assume facts about the product not in the context; flag gaps as questions for the team.
