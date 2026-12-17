---
title: "Meeting Notes → Action Items"
description: "Turns raw meeting notes into a summary, decisions and owner-assigned action items."
category: "Productivity"
models: ["Claude Haiku 5.5", "Claude Sonnet 5.5", "GPT-4o"]
tags: ["meetings", "summarization"]
variables: ["notes", "audience"]
verified_date: "2026-12"
---
Summarize the meeting notes below for {{audience}}.

Return three sections:
- **Summary** (max 5 bullets)
- **Decisions made**
- **Action items** as a table: Owner | Task | Due date (write "TBD" if not stated)

Do not invent owners or dates that are not in the notes.

Notes:
{{notes}}
