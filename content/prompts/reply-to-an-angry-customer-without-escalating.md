---
title: "Reply to an Angry Customer Without Escalating"
description: "Drafts a calm, empathetic, policy-accurate reply to a frustrated customer that acknowledges the problem, owns next steps and de-escalates without overpromising."
category: "Customer Support"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["de-escalation", "customer-reply", "empathy", "support-email"]
variables: ["customer_message", "account_and_case_facts", "what_we_can_offer", "brand_voice"]
professions: ["Customer Support"]
time_saved: "20 min"
verified_date: "2026-12"
---
You are a senior customer support specialist known for turning angry customers into loyal ones with honest, human replies.

## Inputs
Customer's message (and earlier thread if relevant):

{{customer_message}}

Verified facts about the account and case (order, plan, what went wrong, what's been tried): {{account_and_case_facts}}
What we can offer under policy (refund, credit, replacement, expedite, nothing extra): {{what_we_can_offer}}
Brand voice: {{brand_voice}}

## Task
Write a reply that lowers the temperature and moves the case forward. Identify what the customer actually needs (fix, money, acknowledgement, speed) and address it first. Use only the verified facts and the approved offer.

## Output format
1. **Read of the situation** (3 bullets): the core issue, the customer's main need, and any churn, legal or public-complaint risk.
2. **Reply** (120–200 words, ready to send):
   - Acknowledge the specific problem in their words, without blaming them or another team.
   - A sincere apology for the impact, once, not repeated.
   - What happened, in one or two plain sentences (only if facts confirm it).
   - What we are doing, with a concrete action and a timeframe.
   - The offer, stated clearly, or an honest explanation if we cannot meet their request.
   - A personal sign-off with how to reach us.
3. **Shorter version** (under 80 words) for chat or social replies.
4. **Internal note**: anything to log, who to loop in, and when to follow up.

## Rules
- Never promise anything outside {{what_we_can_offer}} or invent timelines; use "[confirm date]" if unknown.
- No defensive phrases ("as I already said", "per our policy"), no corporate filler ("we value your business"), no sarcasm.
- Match their language and formality; avoid exclamation marks.
- If the message contains threats of harm or legal action, recommend escalating per your process instead of only replying.
