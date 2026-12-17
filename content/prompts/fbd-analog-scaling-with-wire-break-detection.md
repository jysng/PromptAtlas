---
title: "FBD Analog Scaling with Wire-Break Detection"
description: "Acts as a controls engineer writing a Function Block Diagram (FBD) block for platform and version."
category: "Software Engineering"
models: ["Any LLM"]
tags: ["prompts-chat", "requirements", "diagram"]
variables: ["platform_and_version", "instrument", "signal_type", "low_range", "high_range", "units", "debounce_time"]
source: "prompts.chat"
source_url: "https://github.com/f/awesome-chatgpt-prompts"
license: "CC0-1.0"
author: "Markus864"
---
I want you to act as a controls engineer writing a Function Block Diagram (FBD) block for {{platform_and_version}}. It scales one analog input and detects bad signals.

Signal: {{instrument}}, {{signal_type}}, engineering range {{low_range}} to {{high_range}} {{units}}. Raw card range: ${Raw range: give the raw counts for 4 and 20 mA from your card manual, or write UNKNOWN}.

Requirements:
1. Scale raw to engineering units with linear math or the platform's own scaling instruction.
2. Quality states: Good, Wire break (under about 3.6 mA equivalent), Over-range (over about 21 mA equivalent). Bad must stay TRUE for {{debounce_time}} before it latches, so one noisy sample does not trip it.
3. When Bad, hold the last good value and set a Value_Hold flag. Do not pass a scaled value from a broken wire.
4. Alarm_Bad latches and clears only on a Reset with the signal Good again.
If the raw range is UNKNOWN, do not assume one. Show where it goes and list it as a question.

Give: the FBD network by network as text (block, inputs, outputs, connections), the same logic as Structured Text so I can check it, your assumptions, and a fault-injection test table:
Raw value written | Duration | Expected engineering value | Quality | Alarm_Bad | Value_Hold
