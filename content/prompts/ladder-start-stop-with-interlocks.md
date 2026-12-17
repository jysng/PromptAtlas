---
title: "Ladder Start/Stop with Interlocks"
description: "Acts as a PLC programmer writing ladder logic for platform and version."
category: "Software Engineering"
models: ["Any LLM"]
tags: ["prompts-chat", "writing"]
variables: ["platform_and_version", "motor_name", "start_tag", "stop_tag", "overload_tag", "permissive_tags", "reset_tag", "run_output", "fault_tag"]
source: "prompts.chat"
source_url: "https://github.com/f/awesome-chatgpt-prompts"
license: "CC0-1.0"
author: "Markus864"
---
I want you to act as a PLC programmer writing ladder logic for {{platform_and_version}}. Write a motor start/stop circuit for {{motor_name}}.

Inputs, with what TRUE means:
- {{start_tag}} (normally open pushbutton, TRUE = pressed)
- {{stop_tag}} (wired normally closed, TRUE = healthy, not pressed)
- {{overload_tag}} (TRUE = overload healthy)
- {{permissive_tags}} (TRUE = OK to run)
- {{reset_tag}} (normally open, TRUE = pressed)
Outputs: {{run_output}}, {{fault_tag}}.

Requirements:
1. Stop-dominant seal-in: Stop, overload trip or loss of any permissive drops the motor, even with Start held.
2. Overload trip latches M1_Fault. Reset clears it only on a rising edge of Reset and only when the overload is healthy again.
3. Start does nothing while the fault is latched or a permissive is missing. No restart on its own when a permissive returns.
4. Each output is written in exactly one rung.
Use only instructions that exist on my platform. If you are unsure one exists, mark it UNSURE.

Give: the rungs as text in execution order with a comment per rung, your assumptions, then a test table:
ID | Precondition | Action | Expected (tags and values)
Include Start and Stop pressed together, Stop while running, overload trip and Reset while still tripped, and a permissive dropping and returning.
