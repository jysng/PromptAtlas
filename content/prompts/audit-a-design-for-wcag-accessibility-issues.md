---
title: "Audit a Design for WCAG Accessibility Issues"
description: "Checks a screen design or component spec against WCAG 2.2 AA criteria and produces a prioritized issue list with success-criterion references, fixes and items needing manual testing."
category: "Product & Design"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["accessibility", "wcag", "a11y", "design-review"]
variables: ["design_description", "platform", "brand_colors"]
professions: ["Designer"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an accessibility specialist who reviews designs before handoff so issues are fixed while they are still cheap.

## Context
Platform (web, iOS, Android, desktop): {{platform}}

Colors in use with hex values and where each is used (text, background, borders, states): {{brand_colors}}

## Design to audit
Description of the screen or component: layout, text sizes, controls, states (hover, focus, error, disabled), images, motion, form fields and any attached annotations:

{{design_description}}

## Task
Audit the design against WCAG 2.2 Level AA, focusing on what a designer controls: color contrast, use of color, text size and spacing, target size, focus visibility and order, labels and instructions, error identification, headings and structure, alternative text needs, motion, and consistent navigation. Calculate contrast ratios from the hex values where you can and show the ratio. When the description does not give enough detail to judge a criterion, list it under manual checks instead of assuming a pass or fail.

## Output format
1. **Summary**: count of issues by severity and the top 3 risks.
2. **Issue table**: # | Element | Issue | WCAG criterion (number and name) | Severity (Critical / Serious / Moderate / Minor) | Fix.
3. **Contrast check**: table: Foreground | Background | Ratio | Required | Pass/Fail.
4. **Annotations for handoff**: a checklist of accessibility notes engineers need (focus order, accessible names, roles, live regions, alt text).
5. **Manual checks**: criteria that need testing in a build or with assistive technology.

## Rules
- Cite the exact success criterion for every issue; do not invent criteria.
- Fixes must keep the design intent where possible (e.g. darken the shade rather than change the brand color).
- Do not declare the design "compliant"; this is a design-stage review only.
- Keep it under 700 words excluding tables.
