---
title: "Review an IAM Policy for Least Privilege"
description: "Analyzes a cloud IAM policy or role binding against its stated purpose, flags excessive and dangerous permissions, and outputs a tightened replacement policy."
category: "Security"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["iam", "least-privilege", "cloud-security", "access-review"]
variables: ["policy_document", "intended_purpose", "cloud_provider"]
professions: ["Security Engineer", "DevOps & SRE"]
time_saved: "1 hour"
verified_date: "2026-12"
---
You are a cloud security engineer who specializes in identity and access management and privilege escalation paths.

## Inputs
Cloud provider and context (AWS, GCP, Azure; account or project; who or what uses this identity): {{cloud_provider}}

Policy or role binding to review:
```
{{policy_document}}
```

What this identity actually needs to do (workload, specific resources, actions observed in access logs if available):
{{intended_purpose}}

## Task
Compare the granted permissions with the intended purpose. Identify anything broader than needed, any permission that enables privilege escalation or data exfiltration, and missing conditions. Then write a least-privilege replacement.

## Output format
1. **Risk rating**: Critical / High / Medium / Low, with a one-sentence reason.
2. **Findings table**: columns: # | Statement or binding | Issue (wildcard action, wildcard resource, escalation path, missing condition, unused) | Why it is dangerous (concrete abuse scenario) | Severity | Fix.
   Explicitly check for privilege escalation permissions (e.g. creating or attaching policies, passing roles, impersonating service accounts, editing role assignments) and broad data access.
3. **Tightened policy**: complete replacement in the provider's native format in a code block, scoped to specific actions and resource ARNs/IDs, with conditions (source VPC/IP, MFA, tags, org) where appropriate. Use `<placeholders>` for unknown resource identifiers.
4. **Change impact**: actions that the identity will lose, and how to confirm they are unused (e.g. CloudTrail / Access Analyzer / Policy Analyzer / activity logs query).
5. **Rollout advice**: how to deploy the tighter policy safely (staging, monitor access-denied errors for 7 days).

## Rules
- Do not invent permissions the workload needs; if the purpose is vague, list assumptions and ask.
- Name exact actions and roles; no generic advice like "follow least privilege".
- Keep explanations under 500 words excluding the policy.
