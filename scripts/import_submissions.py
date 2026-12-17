#!/usr/bin/env python3
"""Turn approved community submissions (Supabase) into prompt files, for a pull request.

Used by .github/workflows/community-submissions.yml:

  python scripts/import_submissions.py --ids-out ids.txt           # write content/prompts/*.md
  python scripts/import_submissions.py --mark ids.txt --pr-url URL  # mark them published

Needs SUPABASE_SERVICE_KEY (secret or service_role key; never put it in the website) and
optionally SUPABASE_URL. Submissions already published but not yet merged are re-written each
run, so the pull request keeps every pending prompt until it is merged.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import PROMPTS_DIR, VAR_RE, slugify  # noqa: E402
from taxonomy import CATEGORY_META, PROFESSION_META  # noqa: E402
from validate import TIME_RE, check  # noqa: E402

URL = os.environ.get("SUPABASE_URL", "https://inrzanswnwfkbokwizfs.supabase.co").rstrip("/")
KEY = os.environ.get("SUPABASE_SERVICE_KEY", "")
MODELS = ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]


def api(path: str, method: str = "GET", body=None):
    req = urllib.request.Request(f"{URL}/rest/v1/{path}", method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"apikey": KEY, "Authorization": f"Bearer {KEY}",
                                          "Content-Type": "application/json", "Prefer": "return=minimal"})
    with urllib.request.urlopen(req, timeout=30) as res:
        data = res.read()
        return json.loads(data) if data else None


def q(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def to_markdown(s: dict) -> str:
    body = s["body"].strip().replace("\r\n", "\n")
    variables = list(dict.fromkeys(VAR_RE.findall(body)))
    lines = [
        "---",
        f"title: {q(s['title'].strip())}",
        f"description: {q(s['description'].strip())}",
        f"category: {q(s['category'] if s['category'] in CATEGORY_META else 'Productivity')}",
        f"models: {json.dumps(MODELS)}",
        f"tags: {json.dumps(['community'])}",
        f"variables: {json.dumps(variables)}",
    ]
    if s.get("profession") in PROFESSION_META:
        lines.append(f"professions: {json.dumps([s['profession']])}")
    if s.get("time_saved") and TIME_RE.match(s["time_saved"]):
        lines.append(f"time_saved: {q(s['time_saved'])}")
    lines += [
        f"source: {q('Community')}",
        f"author: {q(s.get('author_name') or 'Community member')}",
        f"license: {q('CC0-1.0')}",
    ]
    if s.get("author_url"):
        lines.append(f"source_url: {q(s['author_url'])}")
    return "\n".join(lines) + "\n---\n" + body + "\n"


def unique_slug(title: str, taken: set[str]) -> str:
    base = slugify(title)[:70].strip("-")
    slug, n = base, 2
    while slug in taken or (PROMPTS_DIR / f"{slug}.md").exists():
        slug, n = f"{base}-{n}", n + 1
    return slug


def fetch(ids_out: str) -> int:
    rows = api("submissions?status=in.(approved,published)&select=*&order=created_at.asc")
    taken: set[str] = set()
    written, skipped = [], []
    for s in rows:
        if s["status"] == "published" and s.get("slug") and (PROMPTS_DIR / f"{s['slug']}.md").exists():
            continue  # already merged into the library
        slug = s.get("slug") or unique_slug(s["title"], taken)
        taken.add(slug)
        path = PROMPTS_DIR / f"{slug}.md"
        path.write_text(to_markdown(s), encoding="utf-8")
        errs = check(path, {}, {})
        if errs:
            path.unlink()
            skipped.append((s["id"], s["title"], errs))
            continue
        written.append((s["id"], slug, s["status"]))
    Path(ids_out).write_text("\n".join(f"{i}\t{slug}" for i, slug, st in written if st == "approved"))
    print(f"Wrote {len(written)} prompt file(s); {len(skipped)} skipped.")
    for i, t, errs in skipped:
        print(f"  SKIPPED {i} {t!r}: " + "; ".join(errs))
    return 0


def mark(ids_file: str, pr_url: str) -> int:
    lines = [ln.split("\t") for ln in Path(ids_file).read_text().splitlines() if ln.strip()]
    for sid, slug in lines:
        if not re.fullmatch(r"[0-9a-f-]{36}", sid):
            continue
        api(f"submissions?id=eq.{sid}", "PATCH", {"status": "published", "slug": slug, "pr_url": pr_url})
    print(f"Marked {len(lines)} submission(s) as published ({pr_url}).")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids-out", default="community-ids.txt")
    ap.add_argument("--mark", metavar="IDS_FILE")
    ap.add_argument("--pr-url", default="")
    a = ap.parse_args()
    if not KEY:
        print("SUPABASE_SERVICE_KEY is not set; nothing to do.")
        return 0
    return mark(a.mark, a.pr_url) if a.mark else fetch(a.ids_out)


if __name__ == "__main__":
    sys.exit(main())
