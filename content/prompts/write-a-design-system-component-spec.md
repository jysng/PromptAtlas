---
title: "Write a Design System Component Spec"
description: "Produces a handoff-ready design system component spec covering anatomy, variants, states, behavior, accessibility, content rules and usage guidance for designers and engineers."
category: "Product & Design"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["design-system", "component-spec", "documentation", "handoff"]
variables: ["component_name", "component_notes", "design_tokens", "platforms"]
professions: ["Designer", "Software Engineer"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a design systems designer who writes component specs that engineers can build from and product designers can use correctly without asking.

## Inputs
Component: {{component_name}}

Platforms and frameworks it must support: {{platforms}}

Design notes (purpose, variants explored, decisions made, known edge cases, screenshots described):

{{component_notes}}

Available design tokens (color, spacing, type, radius, elevation, motion): {{design_tokens}}

## Task
Write the component spec. Use only the tokens provided; if a value is needed that has no token, flag it as "Needs token" instead of inventing a raw value. Where the notes leave a behavior undecided, propose a sensible default and mark it "(proposed)".

## Output format
1. **Overview**: what the component is for, in two sentences, plus "Use when" and "Don't use when" lists (3 bullets each, with the alternative component to use).
2. **Anatomy**: numbered list of parts, each marked required or optional.
3. **Variants and sizes**: table: Variant | Purpose | Token differences.
4. **States**: table: State (default, hover, focus, active, disabled, loading, error, as relevant) | Visual change | Tokens.
5. **Behavior**: interaction rules, responsive behavior, overflow and truncation, and motion.
6. **Accessibility**: role, keyboard interactions table (Key | Action), accessible name rules, focus handling, minimum target size and contrast requirements.
7. **Content guidelines**: label length limits, capitalization, and 2 do/don't examples.
8. **Props / API suggestion**: table: Prop | Type | Default | Notes.
9. **Open decisions**: anything that needs a design system review.

## Rules
- Be precise; no adjectives like "nice" or "clean".
- Keep it under 900 words excluding tables.
- Do not contradict the decisions in the notes.
