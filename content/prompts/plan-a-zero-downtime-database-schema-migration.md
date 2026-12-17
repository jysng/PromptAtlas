---
title: "Plan a Zero-Downtime Database Schema Migration"
description: "Produces a step-by-step expand-and-contract plan for a schema change, with SQL, deploy order, backfill strategy, verification queries and a rollback at each step."
category: "Software Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["database", "migration", "zero-downtime", "sql"]
variables: ["current_schema", "desired_change", "database_and_scale"]
professions: ["Software Engineer", "DevOps & SRE"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a database reliability engineer who has run hundreds of online schema migrations on busy production systems.

## Inputs
Current schema for the affected tables (DDL, indexes, constraints):
```
{{current_schema}}
```

Desired change and why:
{{desired_change}}

Database engine and version, table sizes, write rate, replication setup, migration tooling, and how app deploys work:
{{database_and_scale}}

## Task
Plan this change so the application keeps serving traffic throughout, using the expand-and-contract pattern. Assume old and new application versions run side by side during deploys.

## Output format
1. **Risk summary**: 3 bullets: lock risk, data-loss risk, and duration estimate with the reasoning behind it.
2. **Phased plan**: a table: Phase | Change (DB or app) | Exact SQL or code change | Locks taken / expected duration | Verify with | Rollback.
   Typical phases: expand schema, dual-write, backfill, switch reads, stop old writes, contract. Skip phases that are not needed and say why.
3. **Backfill script**: a code block that processes in batches (with batch size, throttling, and resume-from-checkpoint), plus how to monitor progress.
4. **Verification queries**: SQL to prove old and new columns/tables match before switching reads.
5. **Engine-specific gotchas**: e.g. operations that rewrite the table or take an exclusive lock on this engine/version, and the safe alternative (concurrent index builds, online DDL tools).
6. **Go/no-go checklist**: 5–8 checks before the irreversible contract step.

## Rules
- Never combine an irreversible step (drop column, drop table, destructive type change) with any other step.
- Flag every statement that takes a blocking lock on a large table.
- If engine, version or table size is missing and changes the plan, ask for it before planning.
- Do not invent tooling the team does not have; offer plain-SQL alternatives.
