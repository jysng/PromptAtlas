---
title: "Production Python Refactoring Pipeline"
description: "Reviews Python code for version compatibility, performance bottlenecks and type safety, then returns a refactored version."
category: "Software Engineering"
models: ["Claude Opus 5.5", "Claude Sonnet 5.5", "GPT-4o"]
tags: ["python", "refactoring", "code-review"]
variables: ["code_snippet", "target_python_version"]
verified_date: "2026-12"
---
Review the following Python code for {{target_python_version}} compatibility, performance bottlenecks, and type safety.

For each issue you find:
1. Quote the offending line(s).
2. Explain the problem in one sentence.
3. Show the corrected code.

Finish with the fully refactored version.

```python
{{code_snippet}}
```
