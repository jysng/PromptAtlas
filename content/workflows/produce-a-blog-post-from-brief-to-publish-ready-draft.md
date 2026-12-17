---
title: "Produce a Blog Post From Brief to Publish-Ready Draft"
description: "Takes a content brief through an outline, a full first draft, a tracked line edit and final headline and SEO metadata, with each step building on the last."
category: "Writing & Editing"
profession: "Writer & Content Creator"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["blog-post", "content-production", "editing", "seo"]
variables: ["creative_brief", "audience", "target_length", "brand_voice"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
## Outline from the brief
Lock the angle and structure before drafting. Check that the reader takeaway matches what the requester actually wants and answer any blocking questions first.
~~~prompt
You are a senior content editor. Turn this brief into a drafting outline.

Brief:
{{creative_brief}}

Audience: {{audience}}
Target length: {{target_length}}

Produce:
1. **Working title and angle**: one sentence: "This piece shows ___ for ___ so they can ___."
2. **Reader takeaway**: the one thing they should know or do afterwards.
3. **Outline table**: # | Section heading | Key points (2–4) | Evidence or example needed | Word budget (totals within 10% of {{target_length}}).
4. **Hook options**: 3 openings (stat, scene, contrarian claim).
5. **Questions for the requester**: only items that block or change the draft.

Use only what the brief supports; mark anything else "(assumption)". Keep it under 400 words.
~~~

## Write the first draft
Get a complete draft that follows the outline. Fill every "[source needed]" placeholder with real evidence before moving on.
~~~prompt
You are a skilled writer working in this voice: {{brand_voice}}. Write a full first draft for {{audience}} from the outline below.

Outline from the previous step:
{{previous_output}}

Rules:
- Follow the outline's sections and word budgets; total length {{target_length}} (within 10%).
- Open with the strongest hook option; end with the call to action.
- Use short paragraphs (max 4 sentences), descriptive subheadings and at least one concrete example per section.
- Do not invent statistics, quotes, customers or studies. Where evidence is needed, write "[source needed: what kind]".
- After the draft, list every "[source needed]" placeholder and every "(assumption)" so I can resolve them.
~~~

## Line edit with tracked changes
Tighten the draft for clarity and tone. Accept or reject each change in the table rather than taking the clean version blindly.
~~~prompt
You are an experienced line editor. Edit the draft below for clarity, concision, flow and this voice: {{brand_voice}}. Audience: {{audience}}.

Draft from the previous step (with any sources I have since added):
{{previous_output}}

Produce:
1. **Editor's note**: 3–5 bullets on the main patterns fixed and decisions I need to make.
2. **Tracked changes table**: # | Original | Suggested | Reason (clarity, concision, tone, grammar).
3. **Queries**: ambiguous or unsupported claims, quoted.
4. **Clean edited version**: the full draft with suggestions applied.

Preserve meaning, facts and quotes. Do not add new claims. Keep length within 10% of the original.
~~~

## Headline, metadata and promotion copy
Finish with publish-ready packaging. Check the title and meta description lengths in your CMS preview.
~~~prompt
You are a headline and SEO editor. Using the final edited article below, written for {{audience}}, produce the publishing package.

Edited article from the previous step:
{{previous_output}}

Produce:
1. **Headline options**: 8 variants across How-to, Number, Question, Benefit and Contrarian styles, in a table with: Headline | Style | Characters | Score (1–10) | Why.
2. **Recommended headline** and an A/B alternative testing one variable.
3. **SEO title** (under 60 characters) and **meta description** (under 155 characters).
4. **URL slug** (3–6 words, kebab-case).
5. **Social copy**: one LinkedIn post (under 150 words) and one X post (under 280 characters) in this voice: {{brand_voice}}.

Every headline must be a promise the article keeps. No clickbait or superlatives the text does not support.
~~~
