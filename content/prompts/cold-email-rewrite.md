---
title: "Cold Email Rewriter"
description: "Rewrites a draft outreach email to be shorter, clearer and more specific, with subject line options."
category: "Writing & Editing"
models: ["Claude Sonnet 5.5", "GPT-4o"]
tags: ["email", "sales", "editing"]
variables: ["draft_email", "recipient_role", "goal"]
verified_date: "2026-12"
---
Rewrite this cold email to a {{recipient_role}}. The goal of the email is: {{goal}}.

Rules:
- Under 120 words.
- One clear ask in the final sentence.
- No buzzwords ("synergy", "leverage", "circle back").
- Give 2 subject line options.

Draft:
{{draft_email}}
