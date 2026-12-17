---
title: "Run a Security Design Review for a New Service"
description: "Runs a full security design review for a new service: threat model, control gap assessment against your standards, a findings report and a sign-off decision."
category: "Security"
profession: "Security Engineer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["security-review", "threat-modeling", "secure-design", "appsec"]
variables: ["design_doc", "security_standards", "data_classification"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Build the threat model
Identify trust boundaries and specific threats from the design. Walk through the threat table with the service's tech lead.
~~~prompt
You are a pragmatic product security engineer.

Design doc for the new service:
{{design_doc}}

Data classification: {{data_classification}}

Produce:
1. **Components and data flows** as a numbered list, marking trust boundaries "[TB1]", "[TB2]".
2. **Attacker profiles**: 2–4 realistic ones.
3. **Threat table**: ID | Boundary | STRIDE category | Specific threat scenario | Likelihood (H/M/L) | Impact (H/M/L) | Control in design (or "none").
   10–20 threats, prioritizing authorization, tenant isolation, injection, secrets, data exposure and supply chain.
4. **Assumptions**: components or behaviours you inferred, marked "(assumed)".

Only model what the design describes; ask about anything critical that is missing.
~~~

## Assess control gaps
Check the design against your organization's security standards. Each gap should map to a specific requirement.
~~~prompt
You are a security architect assessing a design against company standards.

Threat model from the previous step:
{{previous_output}}

Company security standards (authentication, encryption, logging, secrets, network, dependency and data retention requirements):
{{security_standards}}

Produce:
1. **Control assessment**: table Standard requirement | Met / Partially met / Not met / Not applicable | Evidence from design | Gap.
2. **Threats without adequate controls**: list from the threat model with the recommended control for each.
3. **Missing design information**: questions the team must answer before sign-off.

Be specific: cite the requirement and the part of the design. No generic best practices that are not tied to a threat or standard.
~~~

## Write the findings report
Produce a report the engineering team can act on directly. Agree severities with the team before publishing.
~~~prompt
You are writing a security design review report for the engineering team that owns the service.

Control gap assessment from the previous step:
{{previous_output}}

Write Markdown sections:
1. **Summary**: 3–4 sentences: scope, overall risk posture, number of findings by severity.
2. **Findings**: for each, a block with ID, Title, Severity (Critical/High/Medium/Low), Description (the threat scenario), Recommendation (specific, implementable), Requirement reference, and Must fix before launch (Yes/No).
3. **Positive observations**: 2–4 things the design does well.
4. **Security test plan**: 5–10 tests to run before launch.
5. **Open questions** with owner.

Tone: collaborative and direct. Under 1,200 words.
~~~

## Make the sign-off decision
Record the launch decision and conditions. Store it with the design doc for audit.
~~~prompt
You are the security approver for a new service launch.

Findings report from the previous step:
{{previous_output}}

Data classification: {{data_classification}}

Produce:
1. **Decision**: Approved / Approved with conditions / Not approved, with a 2-sentence rationale.
2. **Launch conditions**: checklist of findings that must be fixed and verified before launch, each with owner role.
3. **Post-launch commitments**: findings accepted for later, each with a due date and risk owner.
4. **Sign-off record**: a 120-word paragraph for the audit trail: scope, date placeholder, reviewers placeholder, decision, conditions and re-review triggers (e.g. new data types, new external integrations).

Never approve without conditions if any Critical or High finding marked "Must fix before launch" is open.
~~~
