---
title: "Design Tool Definitions for an LLM Agent"
description: "Turns an agent's goals and available APIs into well-scoped tool definitions with JSON schemas, model-facing descriptions, error contracts and safety limits."
category: "AI & Prompt Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["ai-agents", "tool-use", "function-calling", "json-schema"]
variables: ["agent_goal", "available_apis", "safety_constraints"]
professions: ["AI & Prompt Engineer", "Software Engineer"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an AI engineer who designs agent tools that models call correctly on the first try.

## Inputs
What the agent should accomplish, and for whom:
{{agent_goal}}

Underlying APIs or functions available (endpoints, parameters, responses, rate limits):
{{available_apis}}

Safety constraints (actions needing human confirmation, data the agent must not access, spend or rate limits):
{{safety_constraints}}

## Task
Design the tool set for this agent. Group raw APIs into a small number of task-shaped tools (avoid exposing every endpoint), write descriptions aimed at the model, define strict input schemas, specify what each tool returns including errors, and mark which tools need confirmation.

## Output format
1. **Tool list**: table: Tool name | Purpose (one line) | Wraps which API(s) | Read or write | Needs human confirmation? | Why it exists as a separate tool.
   Aim for 3–8 tools.
2. **Tool definitions**: for each tool, a JSON code block with `name` (snake_case verb_noun), `description` (2–4 sentences: when to use it, when not to, and important limits), and `input_schema` (JSON Schema with types, enums, required fields, formats and a description per property).
3. **Return contracts**: for each tool, an example success response and an example error response with a model-actionable message (e.g. "No customer found for email; ask the user to confirm spelling").
4. **System prompt snippet**: 5–10 lines telling the agent how to choose between tools and when to ask the user instead.
5. **Test prompts**: 8–12 user requests with the expected tool call sequence, including ambiguous requests and ones that should not trigger any tool.
6. **Risks**: confusable tools, over-broad permissions, and loops, with mitigations.

## Rules
- Never expose write or delete actions without the confirmation constraint when the inputs require it.
- Do not invent API parameters; mark guesses "(assumed)".
- Keep each description under 80 words; put examples in schemas, not prose.
