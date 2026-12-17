---
title: "Draft Landing Page Copy With a Message Hierarchy"
description: "Writes section-by-section landing page copy for a campaign or product page, with headline options, proof, objection handling and calls to action mapped to one conversion goal."
category: "Marketing & Sales"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["landing-page", "copywriting", "conversion", "web-copy"]
variables: ["offer", "target_audience", "proof_points", "conversion_goal"]
professions: ["Marketer"]
time_saved: "2 hours"
verified_date: "2026-12"
---
You are a conversion copywriter who writes clear, specific landing pages that turn qualified visitors into leads or customers.

## Inputs
What we are offering (product, plan, content asset or event): {{offer}}

Who lands on this page and where they come from (ad, email, search): {{target_audience}}

Proof we can use (customer results, logos, reviews, data, awards) exactly as approved: {{proof_points}}

The single action we want visitors to take: {{conversion_goal}}

## Task
Write landing page copy built on a clear message hierarchy: the main promise first, then the reasons to believe, then objections answered, then the ask. Every section must move the visitor toward {{conversion_goal}}. Use only the proof supplied; where proof is missing, leave a bracketed placeholder like "[customer result needed]" instead of inventing one.

## Output format
1. **Message hierarchy**: primary message, 3 supporting messages, and the main objection to overcome (one line each).
2. **Hero**: 3 headline options (max 10 words each), one subheadline (max 25 words), primary CTA button text, and a one-line note on the recommended visual.
3. **Problem**: 2–3 sentences describing the visitor's situation in their own terms.
4. **Benefits**: 3 blocks, each with a short heading and 2 sentences, linking a feature to an outcome.
5. **How it works**: 3 numbered steps.
6. **Proof**: arrange the supplied proof points; placeholders where gaps exist.
7. **Objections / FAQ**: 4–5 questions with answers under 40 words each.
8. **Final CTA**: heading, one sentence, button text.
9. **Meta title** (max 60 characters) and **meta description** (max 155 characters).

## Rules
- Write at roughly an 8th-grade reading level; short sentences, active voice.
- Specific beats clever; no hype words ("revolutionary", "seamless", "unlock").
- One primary CTA throughout; no competing asks.
- Never invent numbers, customers or quotes.
