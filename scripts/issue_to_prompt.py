#!/usr/bin/env python3
"""Convert a 'Submit a prompt' issue-form body into content/prompts/<slug>.md.

Reads the issue body from the ISSUE_BODY env var (never interpolate untrusted
issue text into shell commands). Prints the created slug on stdout.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import PROMPTS_DIR, VAR_RE, slugify  # noqa: E402

FIELDS = {"Title": "title", "Description": "description", "Category": "category",
          "Models": "models", "Tags": "tags", "Prompt": "prompt"}


def parse_issue(body: str) -> dict:
    out, current = {}, None
    for line in body.replace("\r\n", "\n").split("\n"):
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            current = FIELDS.get(m.group(1))
            if current:
                out[current] = []
            continue
        if current:
            out[current].append(line)
    vals = {k: "\n".join(v).strip() for k, v in out.items()}
    return {k: ("" if v == "_No response_" else v) for k, v in vals.items()}


def split_list(s: str) -> list[str]:
    return [x.strip() for x in re.split(r"[,\n]", s) if x.strip()]


def main() -> int:
    f = parse_issue(os.environ.get("ISSUE_BODY", ""))
    missing = [k for k in ("title", "description", "category", "models", "prompt") if not f.get(k)]
    if missing:
        print(f"Missing fields: {', '.join(missing)}", file=sys.stderr)
        return 1
    prompt = re.sub(r"^```[a-z]*\n|\n```$", "", f["prompt"].strip())
    slug = slugify(f["title"])[:80].strip("-")
    target = PROMPTS_DIR / f"{slug}.md"
    n = 2
    while target.exists():
        target = PROMPTS_DIR / f"{slug}-{n}.md"
        n += 1
    meta = {
        "title": f["title"].replace("\n", " "),
        "description": f["description"].replace("\n", " "),
        "category": f["category"].strip(),
        "models": split_list(f["models"]),
        "tags": [slugify(t) for t in split_list(f.get("tags", ""))],
        "variables": list(dict.fromkeys(VAR_RE.findall(prompt))),
    }
    header = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in meta.items())
    target.write_text(f"---\n{header}\n---\n{prompt}\n", encoding="utf-8")
    print(target.stem)
    return 0


if __name__ == "__main__":
    sys.exit(main())
