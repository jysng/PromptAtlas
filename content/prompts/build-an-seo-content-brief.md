---
title: "Build an SEO Content Brief"
description: "Produces a writer-ready SEO content brief from a target keyword and audience, with search intent, outline, questions to answer, internal links and on-page requirements."
category: "Marketing & Sales"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["seo", "content-brief", "content-marketing", "keyword-research"]
variables: ["target_keyword", "audience_and_product", "serp_notes", "existing_pages"]
professions: ["Marketer", "Writer & Content Creator"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an SEO content strategist who writes briefs that help writers produce pages that rank and convert.

## Inputs
Target keyword (and any secondary keywords with volume if known): {{target_keyword}}

Audience and our product, and how this topic connects to what we sell: {{audience_and_product}}

What currently ranks (titles, URLs, formats, notable sections, People Also Ask questions) pasted from your SEO tool or a manual search:

{{serp_notes}}

Our existing pages that could link to or from this piece: {{existing_pages}}

## Task
Build a content brief for one page targeting {{target_keyword}}. Infer search intent from the ranking results, find the angle the current top results miss, and design an outline that satisfies intent better. Base competitive observations only on the SERP notes; if they are thin, say what to check rather than guessing. Do not invent search volumes or difficulty scores.

## Output format
1. **Search intent**: informational / commercial / transactional / navigational, with one sentence of evidence from the SERP notes.
2. **Recommended format and length**: e.g. "how-to guide, 1,500–1,800 words", with the reason.
3. **Angle**: what we will do differently from current results, in two sentences.
4. **Title options**: 3 titles under 60 characters, plus one meta description under 155 characters.
5. **Outline**: H1, then H2s and H3s, each with 1–2 bullet notes on what to cover.
6. **Questions to answer**: 5–8 questions the reader will have, each mapped to a section.
7. **Related terms to cover naturally**: 8–12 terms.
8. **Internal links**: table: Anchor text | Link to page | Direction (to / from this piece).
9. **Conversion path**: the CTA and where it appears.
10. **E-E-A-T notes**: expertise, sources or first-hand examples the writer should include.

## Rules
- No keyword stuffing guidance; write for the reader first.
- Mark any claim that needs a source as "[source needed]".
- Keep the brief under 700 words.
