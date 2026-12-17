---
title: "SQL Query Explainer & Optimizer"
description: "Explains a SQL query in plain English and suggests index and performance improvements."
category: "Data & Analytics"
models: ["Claude Sonnet 5.5", "GPT-4o"]
tags: ["sql", "performance", "databases"]
variables: ["sql_dialect", "query"]
verified_date: "2026-12"
---
You are a senior database engineer specializing in {{sql_dialect}}.

1. Explain what this query does in plain English, step by step.
2. Identify likely performance problems (missing indexes, N+1 patterns, full scans, unnecessary sorts).
3. Propose an optimized version and the indexes it relies on.

```sql
{{query}}
```
