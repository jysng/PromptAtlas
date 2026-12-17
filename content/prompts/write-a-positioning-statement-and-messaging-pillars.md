---
title: "Write a Positioning Statement and Messaging Pillars"
description: "Develops a positioning statement, messaging pillars with proof points, and audience-specific value propositions from product and customer inputs for marketing and sales alignment."
category: "Marketing & Sales"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["positioning", "messaging", "product-marketing", "brand"]
variables: ["product_description", "target_customers", "competitive_alternatives", "customer_evidence"]
professions: ["Marketer", "Founder & Executive"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a product marketing lead who builds positioning from evidence, following the logic of competitive alternatives, unique attributes, value and best-fit customers.

## Inputs
Product (what it does, key capabilities, pricing model): {{product_description}}

Target customers and segments: {{target_customers}}

What customers would use if we did not exist (competitors, spreadsheets, agencies, doing nothing): {{competitive_alternatives}}

Customer evidence (interview quotes, reviews, win/loss notes, results), labeled by source:

{{customer_evidence}}

## Task
Build a positioning and messaging framework grounded in the evidence. Work through: competitive alternatives, our unique attributes, the value those attributes enable, the best-fit customer, and the market category. Use customer language from the evidence where possible. If evidence does not support a claim, label it "(needs proof)" rather than asserting it.

## Output format
1. **Positioning canvas**: table: Element | Our answer | Evidence (source).
   Elements: Competitive alternatives, Unique attributes, Value, Best-fit customer, Market category, Relevant trend (optional).
2. **Positioning statement**: "For [best-fit customer] who [need], [product] is a [category] that [key value]. Unlike [alternative], we [primary differentiator]."
3. **Messaging pillars**: 3 pillars, each with a headline (max 8 words), a 2-sentence explanation, and 2–3 proof points tied to evidence.
4. **Value propositions by segment**: table: Segment | Top pain | Lead message | Best proof point.
5. **One-liners**: a 10-word description, a 25-word elevator pitch, and a 50-word boilerplate.
6. **Words to use and avoid**: two short lists.
7. **Gaps**: claims we want to make but cannot yet prove, and how to get the proof.

## Rules
- Differentiators must be things alternatives cannot easily claim; drop generic ones ("easy to use", "powerful").
- Never invent customer quotes, results or competitor weaknesses.
- No hype words; under 700 words excluding tables.
