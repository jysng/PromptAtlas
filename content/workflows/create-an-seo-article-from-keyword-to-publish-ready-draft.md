---
title: "Create an SEO Article From Keyword to Publish-Ready Draft"
description: "Takes a target keyword through search intent analysis, a content brief, a full article draft and an on-page SEO and distribution checklist, ready for editorial review."
category: "Marketing & Sales"
profession: "Marketer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["seo", "content-marketing", "blog", "content-brief"]
variables: ["target_keyword", "audience_and_product", "serp_notes", "brand_voice"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Analyze search intent
Understand what searchers want and what currently ranks. Check the intent call against the actual results page yourself.
~~~prompt
You are an SEO strategist. Analyze search intent for a target keyword using the ranking results I pasted.

Keyword: {{target_keyword}}
Our audience and product: {{audience_and_product}}
Current ranking results (titles, URLs, formats, People Also Ask, notable features):
{{serp_notes}}

Produce:
1. **Dominant intent** (informational / commercial / transactional / navigational) with evidence.
2. **What top results have in common**: format, depth, recurring sections.
3. **Gaps**: what top results miss or do poorly (outdated, generic, no examples, no first-hand experience).
4. **Our angle**: the one thing our piece will do better, in two sentences, connected to our product.
5. **Go / no-go**: should we target this keyword, and why.

Base observations only on the pasted results. Do not invent search volumes or difficulty scores.
~~~

## Write the content brief
Turn the analysis into a writer-ready outline. Make sure the angle from step one shows up in the H2s, not just the intro.
~~~prompt
You are an SEO content strategist. Write a content brief based on the intent analysis below.

Intent analysis from the previous step:
{{previous_output}}

Brief sections:
1. **Working title** (under 60 characters) and **meta description** (under 155 characters).
2. **Format and target length** with the reason.
3. **Outline**: H1, H2s and H3s, each with 1–2 bullets on what to cover.
4. **Questions to answer** (5–8), mapped to sections.
5. **Related terms** to use naturally (8–12).
6. **Examples, data or expert input needed**, marked "[source needed]".
7. **CTA** and where it appears.

Under 500 words.
~~~

## Draft the article
Produce a full first draft in your brand voice. Replace every bracketed placeholder with a real source or example before publishing.
~~~prompt
You are an expert writer for {{audience_and_product}}. Write the full article from the brief below.

Brief from the previous step:
{{previous_output}}

Brand voice: {{brand_voice}}

Requirements:
- Follow the outline and headings exactly; hit the target length within 10%.
- Open with a 2–3 sentence intro that names the reader's problem and promises the payoff; no throat-clearing.
- Answer each listed question clearly, ideally in the first sentence under its heading.
- Use short paragraphs, lists and one table where it helps comparison.
- Use "[source needed]" or "[example needed]" wherever a fact or example must be verified. Never invent statistics, quotes or case studies.
- Place the CTA where the brief says.
- No hype words, no filler phrases ("In today's fast-paced world").
~~~

## Finish on-page SEO and distribution
Get the final checklist and promotion copy. Run the checklist in your CMS before you hit publish.
~~~prompt
You are an SEO editor. Review the draft below for {{target_keyword}} and prepare it for publishing.

Draft from the previous step:
{{previous_output}}

Output:
1. **On-page checklist**: table: Item | Status (Pass / Fix) | Fix needed. Cover title tag, meta description, H1, keyword in first 100 words, heading structure, internal links (suggest 3–5 with anchor text), external sources, image alt text suggestions, URL slug, FAQ schema eligibility.
2. **Edits**: up to 10 specific line edits for clarity or search intent, as "Original → Revised".
3. **Distribution copy**: one LinkedIn post (under 120 words), one newsletter blurb (under 60 words), and 3 social one-liners, all in this voice: {{brand_voice}}.
4. **Refresh trigger**: when this piece should be reviewed and updated.
~~~
