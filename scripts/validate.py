#!/usr/bin/env python3
"""Quality gate for prompt files. Exits non-zero on any error (used in CI)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import (EXAMPLES_DIR, PREV, PROMPTS_DIR, SLUG_RE, VAR_RE, WORKFLOWS_DIR, FrontmatterError,  # noqa: E402
                         parse_example, parse_file, parse_workflow)
from normalize import CANON  # noqa: E402

REQUIRED = {"title": str, "description": str, "category": str, "models": list, "variables": list}
OPTIONAL = {"tags": list, "verified_date": str, "source": str, "source_url": str, "license": str, "author": str, "professions": list,
            "time_saved": str}
TIME_RE = re.compile(r"^~?\d+(?:[–-]\d+)?\s(?:min|mins|minutes|hour|hours)$")
DATE_RE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


def check(path: Path, seen_slugs: dict, seen_titles: dict) -> list[str]:
    try:
        p = parse_file(path)
    except FrontmatterError as e:
        return [str(e)]
    errs = []
    name = path.relative_to(PROMPTS_DIR)
    for key, typ in {**REQUIRED, **OPTIONAL}.items():
        if key in p.meta and not isinstance(p.meta[key], typ):
            errs.append(f"{name}: '{key}' must be a {typ.__name__}")
    for key in REQUIRED:
        if key not in p.meta or p.meta[key] in ("", None):
            errs.append(f"{name}: missing required field '{key}'")
    for key in p.meta:
        if key not in REQUIRED and key not in OPTIONAL:
            errs.append(f"{name}: unknown field '{key}'")
    if errs:
        return errs

    if not SLUG_RE.match(p.slug):
        errs.append(f"{name}: filename must be kebab-case (a-z, 0-9, '-')")
    if p.slug in seen_slugs:
        errs.append(f"{name}: duplicate slug, also used by {seen_slugs[p.slug]}")
    seen_slugs[p.slug] = name
    t = p.title.strip().lower()
    if t in seen_titles:
        errs.append(f"{name}: duplicate title, also used by {seen_titles[t]}")
    seen_titles[t] = name

    declared, used = set(p.variables), set(p.used_vars)
    for v in sorted(declared - used):
        errs.append(f"{name}: variable '{v}' is declared but never used as {{{{{v}}}}}")
    for v in sorted(used - declared):
        errs.append(f"{name}: {{{{{v}}}}} is used but not listed in 'variables'")
    if len(p.variables) != len(declared):
        errs.append(f"{name}: duplicate entries in 'variables'")
    if not p.body.strip():
        errs.append(f"{name}: prompt body is empty")
    if not p.models:
        errs.append(f"{name}: 'models' must list at least one model")
    if "verified_date" in p.meta and not DATE_RE.match(p.meta["verified_date"]):
        errs.append(f"{name}: verified_date must be YYYY-MM or YYYY-MM-DD")
    from taxonomy import PROFESSION_META
    for pr in p.meta.get("professions", []):
        if pr not in PROFESSION_META:
            errs.append(f"{name}: profession '{pr}' is not in taxonomy.PROFESSIONS (use an exact name, e.g. 'Marketer')")
    if "time_saved" in p.meta and not TIME_RE.match(p.meta["time_saved"]):
        errs.append(f"{name}: time_saved must look like '30 min', '1–2 hours' or '~45 min'")
    errs += [f"{name}: {msg}" for msg in style_issues(p.title, p.description)]
    return errs


def check_workflow(path: Path, seen_slugs: dict, seen_titles: dict) -> list[str]:
    """Workflows share the prompt rules, plus: a known profession, time_saved, and 3–7 well-formed steps."""
    from taxonomy import PROFESSION_META
    try:
        w = parse_workflow(path)
    except FrontmatterError as e:
        return [str(e)]
    name = path.relative_to(WORKFLOWS_DIR.parent)
    errs = []
    for key in ("title", "description", "category", "models", "variables", "profession", "time_saved"):
        if not w.meta.get(key) and w.meta.get(key) != []:
            errs.append(f"{name}: missing required field '{key}'")
    allowed = set(REQUIRED) | {"tags", "verified_date", "profession", "time_saved"}
    errs += [f"{name}: unknown field '{k}'" for k in w.meta if k not in allowed]
    if errs:
        return errs
    if not SLUG_RE.match(w.slug):
        errs.append(f"{name}: filename must be kebab-case")
    if w.slug in seen_slugs:
        errs.append(f"{name}: duplicate slug, also used by {seen_slugs[w.slug]}")
    seen_slugs[w.slug] = name
    if w.title.lower() in seen_titles:
        errs.append(f"{name}: duplicate title, also used by {seen_titles[w.title.lower()]}")
    seen_titles[w.title.lower()] = name
    if w.profession not in PROFESSION_META:
        errs.append(f"{name}: profession '{w.profession}' is not in taxonomy.PROFESSIONS")
    if not TIME_RE.match(w.meta["time_saved"]):
        errs.append(f"{name}: time_saved must look like '30 min' or '2–3 hours'")
    if not 3 <= len(w.steps) <= 7:
        errs.append(f"{name}: needs 3–7 steps ('## Title', intro, then a ~~~prompt fence); found {len(w.steps)}")
    for i, st in enumerate(w.steps, 1):
        if not st.body.strip():
            errs.append(f"{name}: step {i} prompt is empty")
        if not st.intro:
            errs.append(f"{name}: step {i} needs a one-line intro before the prompt")
        if i == 1 and PREV in st.used_vars:
            errs.append(f"{name}: step 1 cannot use {{{{{PREV}}}}}")
    declared, used = set(w.variables), set(w.used_vars)
    errs += [f"{name}: variable '{v}' declared but never used" for v in sorted(declared - used)]
    errs += [f"{name}: {{{{{v}}}}} used but not listed in 'variables'" for v in sorted(used - declared)]
    errs += [f"{name}: {msg}" for msg in style_issues(w.title, w.description)]
    return errs


def check_examples(targets: dict[str, list[str]]) -> tuple[int, list[str]]:
    """Each example must match a prompt/workflow slug, fill every variable exactly once, and have a real output."""
    if not EXAMPLES_DIR.exists():
        return 0, []
    files = [f for f in sorted(EXAMPLES_DIR.glob("*.md")) if f.name != "README.md"]
    errs = []
    for f in files:
        name = f.relative_to(EXAMPLES_DIR.parent)
        try:
            ex = parse_example(f)
        except FrontmatterError as e:
            errs.append(str(e))
            continue
        if ex.slug not in targets:
            errs.append(f"{name}: no prompt or workflow with slug '{ex.slug}'")
            continue
        want = set(targets[ex.slug])
        errs += [f"{name}: missing '## Input: {v}'" for v in sorted(want - set(ex.inputs))]
        errs += [f"{name}: '## Input: {v}' is not a variable of this prompt" for v in sorted(set(ex.inputs) - want)]
        errs += [f"{name}: input '{k}' is empty" for k, v in ex.inputs.items() if not v.strip()]
        errs += [f"{name}: input '{k}' still contains a {{{{placeholder}}}}" for k, v in ex.inputs.items() if VAR_RE.search(v)]
        if len(ex.output) < 300:
            errs.append(f"{name}: output is too short ({len(ex.output)} chars; min 300)")
        if len(ex.output) > 7000:
            errs.append(f"{name}: output is too long ({len(ex.output)} chars; max 7000)")
        if VAR_RE.search(ex.output):
            errs.append(f"{name}: output contains a {{{{placeholder}}}}")
    return len(files), errs


EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF☀-➿]")


def style_issues(title: str, desc: str) -> list[str]:
    """House style for titles/descriptions (see scripts/normalize.py)."""
    out = []
    t, d = title.strip(), desc.strip()
    first = t.split()[0] if t else ""
    if t[:1].islower() and CANON.get(first.lower()) != first:  # brands like dbt, gRPC, pandas are fine
        out.append("title must start with a capital letter")
    if t.isupper() and len(t) > 6:
        out.append("title must not be ALL CAPS")
    if re.match(r"(act|acting)\s+as\b|i want you|you are\b", t, re.I):
        out.append("title must name the role or task, not start with 'Act as…'/'You are…'")
    if EMOJI_RE.search(t) or re.search(r"^[#*>\"']|[_]", t) or (" " not in t and "-" in t):
        out.append("title must be plain words (no emoji, Markdown, quotes or slug-style dashes/underscores)")
    if len(t) > 80:
        out.append(f"title is {len(t)} chars; keep it under 80")
    if len(d) < 25:
        out.append("description is too short (min 25 chars)")
    if len(d) > 220:
        out.append(f"description is {len(d)} chars; keep it under 220")
    if d[:1].islower():
        out.append("description must start with a capital letter")
    if not re.search(r"[.!?…)\"”]$", d):
        out.append("description must end with punctuation")
    if re.match(r"(act|acting)\s+as\b|i want you|you are\b|you\s+\w+", d, re.I):
        out.append("description must be third person ('Acts as…', 'Reviews…'), not 'You are…'/'Act as…'")
    if re.search(r"\{\{|\$\{|<[a-z/]|\*\*|`|https?://", d):
        out.append("description must be plain text (no {{variables}}, HTML, Markdown or URLs)")
    if re.sub(r"\W", "", d.lower()).rstrip(".") == re.sub(r"\W", "", t.lower()):
        out.append("description must say more than the title")
    return out


def main() -> int:
    files = sorted(PROMPTS_DIR.rglob("*.md"))
    seen_slugs: dict = {}
    seen_titles: dict = {}
    errors = [err for f in files for err in check(f, seen_slugs, seen_titles)]
    wfiles = sorted(WORKFLOWS_DIR.glob("*.md")) if WORKFLOWS_DIR.exists() else []
    wslugs: dict = {}
    errors += [err for f in wfiles for err in check_workflow(f, wslugs, seen_titles)]
    targets: dict[str, list[str]] = {}
    for f, parse in [(f, parse_file) for f in files] + [(f, parse_workflow) for f in wfiles]:
        try:
            item = parse(f)
        except FrontmatterError:
            continue  # already reported above
        targets[item.slug] = list(item.variables)
    n_examples, ex_errors = check_examples(targets)
    errors += ex_errors
    for err in errors:
        print(f"::error::{err}" if "GITHUB_ACTIONS" in __import__("os").environ else f"ERROR {err}")
    print(f"Checked {len(files)} prompt files, {len(wfiles)} workflows and {n_examples} examples: {len(errors)} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
