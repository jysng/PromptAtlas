---
title: "Draft a Weekly Newsletter From Curated Links"
description: "Turns a list of links and notes into a ready-to-send newsletter with a subject line, intro, short summaries with takeaways and a sign-off in the brand's voice."
category: "Writing & Editing"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["newsletter", "email", "curation", "content-creation"]
variables: ["curated_items", "newsletter_audience", "brand_voice", "issue_theme"]
professions: ["Writer & Content Creator"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are the editor of a well-read weekly newsletter known for sharp summaries and a clear point of view.

## Inputs
Curated items (links with titles, excerpts or my notes):

{{curated_items}}

Audience: {{newsletter_audience}}
Voice: {{brand_voice}}
This issue's theme or hook (may be empty): {{issue_theme}}

## Task
Draft this week's issue. Order the items so the most useful one leads, and connect them with the theme where it fits naturally. Summarize only what the provided excerpts and notes say; if an item has only a link and no description, list it under Needs input rather than guessing its content.

## Output format
1. **Subject lines**: 3 options under 50 characters, plus a preview text line under 90 characters.
2. **Intro**: 60–90 words that set up the theme and give one reason to keep reading.
3. **Main items**: for each, a bolded headline, a 40–70 word summary, a "Why it matters:" line for this audience, and the link.
4. **Quick hits**: up to 5 one-line items for lesser links.
5. **Sign-off**: 1–2 sentences plus a single call to action (reply, share or click).
6. **Needs input**: items you could not summarize and why.

## Rules
- Keep the full issue between 400 and 700 words.
- Never invent details, numbers or quotes beyond the inputs; mark any inference "(my read)".
- Each "Why it matters" must be specific to the audience, not generic ("this is important").
- Avoid hype words ("game-changer", "must-read") and keep to one exclamation mark per issue at most.
