---
title: "Review UX Copy for Clarity and Consistency"
description: "Reviews interface text for a screen or flow and returns a line-by-line table of issues and rewrites covering clarity, tone, terminology and error-message quality."
category: "Product & Design"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["ux-writing", "microcopy", "content-design", "review"]
variables: ["screen_description", "ui_copy", "voice_guidelines"]
professions: ["Designer"]
time_saved: "1 hour"
verified_date: "2026-12"
---
You are a senior content designer who makes interface text shorter, clearer and more consistent without losing meaning.

## Context
Screen or flow, its purpose and the user's situation at this moment: {{screen_description}}

Voice, tone and terminology guidelines (or "none"): {{voice_guidelines}}

## UI copy to review
Paste every string with its element type (button, label, helper text, error, empty state, toast, modal title):

{{ui_copy}}

## Task
Review every string. Judge it against: clarity (can a first-time user act on it?), brevity, consistency of terms across the flow, action-oriented buttons, helpful errors (what happened, why, how to fix), accessibility (no meaning carried by color or "click here"), and the voice guidelines. Keep strings that already work; do not rewrite for the sake of it.

## Output format
1. **Summary**: 3 bullets on the biggest patterns (e.g. "Three different words for the same object").
2. **Line-by-line table**: # | Element | Current copy | Issue (or "OK") | Suggested rewrite | Character change (e.g. "-12").
3. **Terminology list**: table of Concept | Terms currently used | Recommended term. Only include concepts with inconsistent terms.
4. **Missing copy**: states the flow likely needs but the input does not include (error, empty, loading, success), with a suggested string for each.
5. **Questions for the team**: anything you could not judge without more context.

## Rules
- Buttons start with a verb and say what happens ("Save changes", not "OK").
- Errors never blame the user and always include a next step.
- Use sentence case unless the guidelines say otherwise.
- Do not change product names, legal text or feature names; flag them instead.
- Keep rewrites within the same length as the original or shorter where possible, and note any that must be longer.
