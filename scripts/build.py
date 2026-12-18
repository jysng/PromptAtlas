#!/usr/bin/env python3
"""Build the static prompt library into ./dist.

Env vars:
  BASE_PATH  URL prefix the site is served under, e.g. "/prompt-library/"
             for a GitHub Pages project site. Defaults to "/".
  SITE_URL   Absolute site URL (e.g. https://you.github.io/prompt-library)
             used for the sitemap and canonical links. Optional.
  REPO_URL   GitHub repo URL; enables the "Submit a prompt" button. Optional.
  SITE_NAME  Display name (default "PromptAtlas").
  SUPABASE_URL / SUPABASE_KEY  Supabase project URL and publishable (anon) key for feedback, usage
             stats, submissions and requests. The key is public by design; set either to "" to
             turn community features off.
  COFFEE_URL Buy Me a Coffee page for the header/footer support button
             (default https://buymeacoffee.com/jysng; set to "" to hide it).
  GOOGLE_SITE_VERIFICATION  Google Search Console verification token (defaults to the project's; the content of its
             <meta name="google-site-verification"> tag).
  GOATCOUNTER GoatCounter count endpoint for page-view analytics
             (default https://prompt-atlas.goatcounter.com/count; set to "" to turn it off).
"""
from __future__ import annotations

import datetime
import hashlib
import html
import json
import os
import random
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import Example, load_examples, PREV, ROOT, Prompt, Workflow, load_all, load_workflows, slugify  # noqa: E402
from taxonomy import (CATEGORY_META, FEATURED, PROFESSION_META, PROFESSIONS, QUICK_SEARCHES,  # noqa: E402
                      category_meta, professions_for)

DIST = ROOT / "dist"
STATIC = ROOT / "static"
SITE_NAME = os.environ.get("SITE_NAME", "PromptAtlas")

base = ("/" + os.environ.get("BASE_PATH", "/").strip("/") + "/").replace("//", "/")
site_url = os.environ.get("SITE_URL", "").rstrip("/")
repo_url = os.environ.get("REPO_URL", "").rstrip("/")
coffee_url = os.environ.get("COFFEE_URL", "https://buymeacoffee.com/jysng").strip()  # set to "" to hide
supa_url = os.environ.get("SUPABASE_URL", "https://inrzanswnwfkbokwizfs.supabase.co").strip().rstrip("/")
supa_key = os.environ.get("SUPABASE_KEY", "sb_publishable_6vcSVcqmhuyEv7agHA9GCg_gUU3F3St").strip()
COMMUNITY = bool(supa_url and supa_key)
google_verify = os.environ.get("GOOGLE_SITE_VERIFICATION", "0B9HpefS0m8HvKQzN7frU7KIRFGGGFrnC5xA5Fgr-R8").strip()  # "" to omit
goatcounter = os.environ.get("GOATCOUNTER", "https://prompt-atlas.goatcounter.com/count").strip()  # "" to disable

e = html.escape
# Cache-busting token for /assets/*: changes whenever any static file changes.
ASSET_V = hashlib.sha1(b"".join(f.read_bytes() for f in sorted(STATIC.iterdir()) if f.is_file())).hexdigest()[:8]


def url(path: str = "") -> str:
    return base + path.lstrip("/")


# --- SEO helpers ---------------------------------------------------------------
TAIL = "Fill in the blanks, then copy it or open it in Claude or ChatGPT."
LICENSE_URLS = {"MIT": "https://opensource.org/licenses/MIT",
                "CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/"}
OG_IMAGE = "assets/og.jpg"  # 1200x630 social preview, shipped from static/


def abs_url(path: str = "/") -> str:
    """Absolute URL for a site path like "/p/slug/" (needs SITE_URL)."""
    return site_url + "/" + path.lstrip("/") if site_url else ""


def clip(text: str, limit: int = 158) -> str:
    """Trim a meta description to what search engines show, on a word boundary."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",.;:—-") + "…"


def breadcrumbs_ld(items: list[tuple[str, str]]) -> dict:
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": name, **({"item": abs_url(path)} if site_url else {})}
        for i, (name, path) in enumerate(items, 1)]}


def ld_script(data: dict) -> str:
    return ('<script type="application/ld+json">'
            + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>")


# Last-changed date for each content file, from git history (falls back to file mtime).
def _git_dates() -> dict[str, str]:
    import subprocess
    try:
        out = subprocess.run(["git", "log", "--format=%x00%cs", "--name-only", "--", "content"], cwd=ROOT,
                             capture_output=True, text=True, timeout=60, check=True).stdout
    except Exception:
        return {}
    dates, current = {}, ""
    for line in out.splitlines():
        if line.startswith("\0"):
            current = line[1:]
        elif line and current:
            dates.setdefault(line, current)  # newest commit comes first
    return dates


GIT_DATES: dict[str, str] = {}
EXAMPLES: dict[str, "Example"] = {}  # slug -> example output (content/examples), loaded in main()


# --- tiny Markdown renderer for example outputs (headings, lists, tables, code, quotes, emphasis) ---
_LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)")


def md_inline(text: str) -> str:
    s = e(text, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?!\s)([^*\n]+?)\*(?!\w)", r"<em>\1</em>", s)
    return s


def md_to_html(text: str) -> str:
    lines, out, i = text.split("\n"), [], 0
    starts_block = re.compile(r"^\s*(([-*+]|\d+[.)])\s|#{1,6}\s|```|>|\|)")
    while i < len(lines):
        ln, st = lines[i], lines[i].strip()
        if not st:
            i += 1
            continue
        if st.startswith("```"):
            j, buf = i + 1, []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append(f"<pre><code>{e(chr(10).join(buf), quote=False)}</code></pre>")
            i = j + 1
            continue
        m = re.match(r"(#{1,6})\s+(.*)", st)
        if m:
            lvl = min(len(m.group(1)) + 2, 6)
            out.append(f"<h{lvl}>{md_inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", st):
            out.append("<hr>")
            i += 1
            continue
        if st.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            rows, j = [], i
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(lines[j].strip())
                j += 1
            cells = lambda r: [  # noqa: E731  (split on unescaped pipes; "\|" is a literal pipe)
                c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", r.strip().removeprefix("|").removesuffix("|"))
            ]
            head = "".join(f"<th>{md_inline(c)}</th>" for c in cells(rows[0]))
            body = "".join("<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in cells(r)) + "</tr>" for r in rows[2:])
            out.append(f'<div class="md-table"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
            i = j
            continue
        if st.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f"<blockquote>{'<br>'.join(md_inline(b) for b in buf)}</blockquote>")
            continue
        lm = _LIST_RE.match(ln)
        if lm:
            base, ordered = len(lm.group(1)), lm.group(2)[0].isdigit()
            items: list[list] = []
            while i < len(lines):
                m2 = _LIST_RE.match(lines[i])
                if m2 and len(m2.group(1)) <= base + 1 and m2.group(2)[0].isdigit() == ordered:
                    items.append([m2.group(3)])
                elif m2 and len(m2.group(1)) > base + 1 and items:
                    items[-1].append(m2.group(3))  # nested item
                elif items and lines[i].startswith(" ") and lines[i].strip() and not m2:
                    items[-1][0] += " " + lines[i].strip()  # wrapped continuation
                else:
                    break
                i += 1
            tag = "ol" if ordered else "ul"
            lis = "".join(f"<li>{md_inline(it[0])}" + (f"<ul>{''.join(f'<li>{md_inline(x)}</li>' for x in it[1:])}</ul>" if len(it) > 1 else "")
                          + "</li>" for it in items)
            out.append(f"<{tag}>{lis}</{tag}>")
            continue
        buf = [st]
        i += 1
        while i < len(lines) and lines[i].strip() and not starts_block.match(lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{'<br>'.join(md_inline(b) for b in buf)}</p>")
    return "\n".join(out)


def human_var(name: str) -> str:
    return name.replace("_", " ").strip().capitalize()


def example_section(slug: str, variables: list[str], kind: str = "prompt") -> str:
    ex = EXAMPLES.get(slug)
    if not ex:
        return ""
    rows = "".join(f'<div class="ex-input"><dt>{e(human_var(v))}</dt><dd>{e(ex.inputs[v])}</dd></div>'
                   for v in variables if v in ex.inputs)
    inputs = (f"""<div class="ex-inputs"><h3>Inputs used</h3><dl>{rows}</dl>
      <button type="button" class="btn btn-ghost btn-sm js-only" data-try-example>✨ Try with these inputs</button></div>""" if rows else "")
    what = "the final result of the workflow" if kind == "workflow" else "a sample answer"
    data = json.dumps(ex.inputs, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section class="panel example" id="example">
  <div class="panel-head"><h2>📄 Example output</h2><span class="muted">Illustrative: {what}. Real answers vary by model and input.</span></div>
  <div class="ex-grid{'' if rows else ' ex-grid-solo'}">
    {inputs}
    <div class="ex-output">
      <div class="ex-answer-head"><span class="ex-avatar" aria-hidden="true">✨</span>AI answer</div>
      <div class="md ex-md">{md_to_html(ex.output)}</div>
      <button type="button" class="link-btn ex-expand js-only" hidden>Show the full example ↓</button>
    </div>
  </div>
  <script type="application/json" id="example-data">{data}</script>
</section>"""


def modified(item) -> str:
    rel = item.path.relative_to(ROOT).as_posix()
    if rel in GIT_DATES:
        return GIT_DATES[rel]
    from datetime import date
    return date.fromtimestamp(item.path.stat().st_mtime).isoformat()


# --- layout ------------------------------------------------------------------
def page(title: str, body: str, *, description: str = "", canonical: str = "", scripts=(), active: str = "",
         noindex: bool = False, robots: str = "", og_type: str = "website", ld=()) -> str:
    description = clip(description) if description else ""
    desc = f'<meta name="description" content="{e(description)}">' if description else ""
    canon = f'<link rel="canonical" href="{e(site_url + canonical)}">' if site_url and canonical else ""
    core = ("app.js", "community.js") if COMMUNITY else ("app.js",)
    js = "".join(f'<script src="{url("assets/" + s)}?v={ASSET_V}" defer></script>' for s in (*core, *scripts))
    if COMMUNITY:
        submit = f'<a class="btn btn-primary btn-sm" href="{url("submit/")}">Submit a prompt</a>'
    else:
        submit = (f'<a class="btn btn-primary btn-sm" href="{e(repo_url)}/issues/new?template=submit-prompt.yml" '
                  f'rel="noopener">Submit a prompt</a>') if repo_url else ""
    supa = (f'window.SUPA = {json.dumps({"url": supa_url, "key": supa_key})};' if COMMUNITY else "")
    robots = f'<meta name="robots" content="{e(robots or "noindex")}">' if (noindex or robots) else ""
    social = [f'<meta property="og:type" content="{og_type}">',
              f'<meta property="og:site_name" content="{e(SITE_NAME)}">',
              '<meta property="og:locale" content="en_US">']
    if description:
        social.append(f'<meta property="og:description" content="{e(description)}">')
    if site_url and canonical:
        social.append(f'<meta property="og:url" content="{e(abs_url(canonical))}">')
    if site_url:
        social += [f'<meta property="og:image" content="{e(abs_url(OG_IMAGE))}">',
                   '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
                   f'<meta property="og:image:alt" content="{e(SITE_NAME)}: AI prompt library">',
                   '<meta name="twitter:card" content="summary_large_image">']
    else:
        social.append('<meta name="twitter:card" content="summary">')
    social.append(f'<meta name="twitter:title" content="{e(title)}">')
    if description:
        social.append(f'<meta name="twitter:description" content="{e(description)}">')
    if google_verify and canonical == "/":
        social.append(f'<meta name="google-site-verification" content="{e(google_verify)}">')
    social_html = "\n".join(social)
    ld_html = "\n".join(ld_script(d) for d in ld)
    # Page-view analytics (cookieless). Skipped on noindex pages such as /admin/.
    analytics = (f'<script data-goatcounter="{e(goatcounter)}" async src="https://gc.zgo.at/count.js"></script>\n'
                 if goatcounter and not noindex else "")
    community_footer = (f'<div><strong>Community</strong><a href="{url("submit/")}">Submit a prompt</a>'
                        f'<a href="{url("requests/")}">Request a prompt</a>'
                        f'<button type="button" class="link-btn footer-link" data-open-feedback>Send feedback</button>'
                        f'<a href="{url("privacy/")}">Privacy</a></div>') if COMMUNITY else ""
    coffee = (f'<a class="coffee-btn" href="{e(coffee_url)}" target="_blank" rel="noopener" title="Buy me a coffee">'
              f'<span aria-hidden="true">☕</span><span class="coffee-label">Buy me a coffee</span></a>') if coffee_url else ""
    coffee_footer = (f'<div class="footer-support"><strong>Support</strong><p>Find {e(SITE_NAME)} useful? Help keep it free and growing.</p>'
                     f'<a class="coffee-btn coffee-btn-lg" href="{e(coffee_url)}" target="_blank" rel="noopener">'
                     f'<span aria-hidden="true">☕</span>Buy me a coffee</a></div>') if coffee_url else ""

    def nav(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{url(href)}"{cur}>{label}</a>'

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
{desc}{canon}{robots}
<meta property="og:title" content="{e(title)}">
{social_html}
<meta name="theme-color" content="#6d4aff">
{ld_html}
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>✨</text></svg>">
<link rel="stylesheet" href="{url('assets/style.css')}?v={ASSET_V}">
<script>window.SITE_BASE = {json.dumps(base)};{supa}document.documentElement.classList.add("js");
try {{ var t = localStorage.getItem("theme"); if (t) document.documentElement.dataset.theme = JSON.parse(t); }} catch (e) {{}}</script>
{js}
{analytics}</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{url()}"><span class="logo">✨</span>{e(SITE_NAME)}</a>
    <nav class="main-nav">
      {nav('categories/', 'Categories', 'categories')}
      {nav('professions/', 'Professions', 'professions')}
      {nav('workflows/', 'Workflows', 'workflows')}
      {nav('#all', 'All prompts', 'all')}
    </nav>
    <form class="header-search" action="{url()}#all" role="search">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 21l-4.3-4.3M10.5 18a7.5 7.5 0 1 1 0-15 7.5 7.5 0 0 1 0 15z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
      <input id="hq" name="q" type="search" placeholder="Search prompts" aria-label="Search prompts" autocomplete="off" title="Search (press / or Ctrl K)">
      <kbd>/</kbd>
    </form>
    <a class="icon-btn header-saved js-only" id="header-saved" href="{url()}#mine" aria-label="Saved prompts" title="Saved prompts">{STAR_SVG}<span class="count" id="saved-count" hidden></span></a>
    <button type="button" class="icon-btn js-only" id="theme-toggle" aria-label="Toggle dark mode" title="Toggle dark mode"></button>
    {coffee}
    {submit}
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="container footer-inner">
    <div><strong>{e(SITE_NAME)}</strong><p>Free, open library of enterprise-grade AI prompts. Fill in variables, copy, or open in your favourite assistant.</p></div>
    <div><strong>Browse</strong><a href="{url('categories/')}">Categories</a><a href="{url('professions/')}">Professions</a><a href="{url('models/')}">Models</a><a href="{url('tags/')}">Tags</a></div>
    <div><strong>Sources</strong><a href="https://github.com/danielmiessler/fabric" rel="noopener">Fabric (MIT)</a><a href="https://github.com/github/awesome-copilot" rel="noopener">awesome-copilot (MIT)</a><a href="https://github.com/f/awesome-chatgpt-prompts" rel="noopener">prompts.chat (CC0)</a></div>
    {community_footer}
    {coffee_footer}
  </div>
</footer>
</body>
</html>
"""


# --- components ----------------------------------------------------------------
def chip(kind: str, label: str) -> str:
    return f'<a class="chip" href="{url(f"{kind}/{slugify(label)}/")}">{e(label)}</a>'


COPY_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/>'
            '<path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>')
STAR_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.9l-5.2 2.7 '
            '1-5.8-4.2-4.1 5.8-.8z"/></svg>')


def card_actions(slug: str) -> str:
    # Same markup as cardHTML() in static/app.js; keep the two in sync.
    return (f'<span class="card-actions js-only">'
            f'<button type="button" class="icon-btn" data-copy-slug="{slug}" aria-label="Copy prompt" title="Copy prompt (c)">{COPY_SVG}</button>'
            f'<button type="button" class="icon-btn save-btn" data-save-slug="{slug}" aria-label="Save prompt" aria-pressed="false" title="Save (s)">{STAR_SVG}</button>'
            f'</span>')


def community_bits(kind: str, slug: str) -> tuple[str, str, str]:
    """(stats line for the hero, feedback widget mount, report button) — empty when Supabase is off."""
    if not COMMUNITY:
        return "", "", ""
    return (f'<span class="stat-line js-only" data-stats-kind="{kind}" data-stats-slug="{slug}"></span>',
            f'<section class="panel fb-mount js-only" data-fb-kind="{kind}" data-fb-slug="{slug}"></section>',
            f'<div class="aside-block js-only"><h4>Something wrong?</h4><button type="button" class="link-btn" '
            f'data-report-kind="{kind}" data-report-slug="{slug}">Report a problem with this {kind}</button></div>')


def excerpt_html(body: str, limit: int = 260) -> str:
    """First few lines of a prompt for card previews, with {{blanks}} highlighted."""
    # Skip markdown headings and blank lines so the excerpt shows actual instructions.
    text = "\n".join(ln.rstrip() for ln in body.strip().splitlines() if ln.strip() and not ln.lstrip().startswith("#"))
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0] + " …"
    return re.sub(r"\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}", lambda m: f"<mark>{{{{{m.group(1)}}}}}</mark>", e(text))


def card(p: Prompt, featured: bool = False) -> str:
    # Same markup as cardHTML() in static/app.js (the featured excerpt is server-only).
    icon, hue, _ = category_meta(p.category)
    nvars = len(p.variables or p.used_vars)
    vars_txt = f"{nvars} variable{'s' if nvars != 1 else ''}" if nvars else "Ready to use"
    src = f'⏱ Saves {e(p.meta["time_saved"])}' if p.meta.get("time_saved") else e(p.meta.get("source", "Original"))
    search = e(f"{p.title} {p.description} {' '.join(p.tags)}".lower())
    pick = '<b class="pick" title="Written and tested by the PromptAtlas team">⭐ Editor\'s pick</b> · ' if not p.meta.get("source") else ""
    extra = f'<pre class="card-excerpt" aria-hidden="true">{excerpt_html(p.body)}</pre>' if featured else ""
    return f"""<article class="card{' card-feature' if featured else ''}" style="--h:{hue}" data-slug="{p.slug}" data-search="{search}" tabindex="-1">
  <div class="card-top"><span class="card-icon">{icon}</span><span class="card-cat">{e(p.category)}</span>{card_actions(p.slug)}</div>
  <h3><a href="{url(f'p/{p.slug}/')}">{e(p.title)}</a></h3>
  <p>{e(p.description)}</p>
  {extra}
  <div class="card-meta"><span>{pick}{vars_txt}</span><span>{src}</span></div>
</article>"""


def workflow_card(w: Workflow) -> str:
    # Same markup as the workflow branch of cardHTML() in static/app.js.
    _, picon, hue, *_ = PROFESSION_META.get(w.profession, ("", "🧩", 250))
    search = e(f"{w.title} {w.description} {' '.join(w.tags)} workflow".lower())
    return f"""<article class="card card-wf" style="--h:{hue}" data-wf="{w.slug}" data-prof="{e(w.profession)}" data-search="{search}" tabindex="-1">
  <div class="card-top"><span class="card-icon">{picon}</span><span class="card-cat">{e(w.profession)}</span><span class="wf-badge">Workflow</span></div>
  <h3><a href="{url(f'w/{w.slug}/')}">{e(w.title)}</a></h3>
  <p>{e(w.description)}</p>
  <div class="wf-steps" aria-hidden="true">{''.join('<i></i>' for _ in w.steps)}</div>
  <div class="card-meta"><span>{len(w.steps)} steps</span><span>⏱ Saves {e(w.meta.get("time_saved", ""))}</span></div>
</article>"""


def tile(kind: str, name: str, icon: str, hue: int, blurb: str, count: int) -> str:
    return f"""<a class="tile" style="--h:{hue}" data-name="{e(name)}" href="{url(f'{kind}/{slugify(name)}/')}">
  <span class="tile-icon">{icon}</span>
  <span class="tile-body"><strong>{e(name)}</strong><small>{e(blurb)}</small></span>
  <span class="tile-count">{count}</span>
</a>"""


def category_tiles(groups) -> str:
    items = sorted(groups["category"].items(), key=lambda kv: -len(kv[1]))
    return "".join(tile("category", n, *category_meta(n), len(v)) for n, v in items)


def profession_tiles(groups) -> str:
    out = []
    for name, icon, hue, blurb, *_ in PROFESSIONS:
        n = len(groups["profession"].get(name, []))
        if n >= 5:  # hide professions too thin to be useful yet
            out.append(tile("profession", name, icon, hue, blurb, n))
    return "".join(out)


SOURCE_RANK = {None: 0, "Community": 1, "Fabric": 1, "GitHub awesome-copilot": 2, "prompts.chat": 3}


def quality_order(p: Prompt):
    """Curated sources first (originals, Fabric, awesome-copilot), then community prompts; A–Z within each."""
    return (SOURCE_RANK.get(p.meta.get("source"), 3), p.title.lower())


def write(rel: str, content: str) -> None:
    out = DIST / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")


def daily_pool(prompts: list[Prompt]) -> list[Prompt]:
    """Prompts eligible for "Prompt of the day": curated sources with a complete, specific description.

    Shuffled with a fixed seed so consecutive days jump between categories; the browser picks
    pool[dayNumber % len(pool)], so everyone sees the same prompt on the same day.
    """
    pool = [p for p in prompts
            if SOURCE_RANK.get(p.meta.get("source"), 3) < 3
            and not p.description.endswith("…")
            and "helps with related tasks" not in p.description
            and 400 <= len(p.body) <= 12000]
    pool.sort(key=lambda p: p.slug)
    random.Random(2026).shuffle(pool)
    return pool


def daily_preview(p: Prompt, limit: int = 320) -> str:
    text = re.sub(r"^#+\s*", "", p.body.strip(), flags=re.M)
    text = re.sub(r"\n{2,}", "\n", text)
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + " …"


def daily_item(p: Prompt, profs: list[str]) -> dict:
    icon, hue, _ = category_meta(p.category)
    return {"slug": p.slug, "title": p.title, "description": p.description, "category": p.category,
            "icon": icon, "hue": hue, "vars": len(p.variables or p.used_vars), "professions": profs,
            "source": p.meta.get("source", "Original"), "preview": daily_preview(p)}


def daily_section(pool: list[Prompt], profs_of: dict[str, list[str]]) -> str:
    # Server-rendered pick for the build date, so the card works without JavaScript; daily.js
    # re-picks for the visitor's local date (the site may be built days before it is viewed)
    # and, when they've chosen a role, from the prompts that suit it.
    day = (datetime.date.today() - datetime.date(1970, 1, 1)).days
    pick = pool[day % len(pool)]
    d = daily_item(pick, profs_of[pick.slug])
    data = json.dumps([daily_item(p, profs_of[p.slug]) for p in pool], ensure_ascii=False).replace("</", "<\\/")
    nvars = f"{d['vars']} variable{'s' if d['vars'] != 1 else ''} to fill in" if d["vars"] else "Ready to use as-is"
    return f"""<section class="section container daily-wrap" data-browse>
  <article class="daily" id="daily" style="--h:{d['hue']}">
    <div class="daily-main">
      <div class="daily-kicker"><span class="daily-badge">🌟 Prompt of the day</span><time id="daily-date">{datetime.date.today():%A, %B %-d}</time></div>
      <div class="card-top"><span class="card-icon" data-d="icon">{d['icon']}</span><span class="card-cat" data-d="category">{e(d['category'])}</span></div>
      <h2><a data-d="link" href="{url(f"p/{d['slug']}/")}">{e(d['title'])}</a></h2>
      <p class="daily-desc" data-d="description">{e(d['description'])}</p>
      <div class="daily-meta"><span data-d="vars">{nvars}</span><span>·</span><span data-d="source">{e(d['source'])}</span></div>
      <div class="actions">
        <a class="btn btn-primary" data-d="cta" href="{url(f"p/{d['slug']}/")}">Use this prompt →</a>
        <button type="button" class="icon-btn icon-btn-lg js-only" data-d="copy" data-copy-slug="{d['slug']}" aria-label="Copy prompt" title="Copy prompt">{COPY_SVG}</button>
        <button type="button" class="icon-btn icon-btn-lg save-btn js-only" data-d="save" data-save-slug="{d['slug']}" aria-label="Save prompt" aria-pressed="false" title="Save">{STAR_SVG}</button>
        <button type="button" class="btn btn-ghost" id="daily-next" hidden>↻ Show me another</button>
        <button type="button" class="btn btn-ghost" id="daily-today" hidden>Back to today's pick</button>
      </div>
    </div>
    <pre class="daily-preview" data-d="preview" aria-label="Prompt preview">{e(d['preview'])}</pre>
  </article>
  <script type="application/json" id="daily-data">{data}</script>
</section>"""


def role_section(groups) -> str:
    chips = "".join(
        f'<button type="button" class="role-chip" data-role="{e(name)}" style="--h:{hue}"><span>{icon}</span>{e(name)}</button>'
        for name, icon, hue, *_ in PROFESSIONS if len(groups["profession"].get(name, [])) >= 5)
    return f"""<section class="container role-wrap js-only" id="role-wrap" data-browse>
  <div class="role-card" id="role-pick">
    <div class="role-intro"><strong>🎯 What's your role?</strong><span>Pick one and we'll put the prompts that suit it first. Saved on this device only.</span></div>
    <div class="role-chips swipe">{chips}</div>
  </div>
  <div class="role-set" id="role-set" hidden>
    <span class="role-set-icon" id="role-icon"></span>
    <span>Showing picks for <strong id="role-name"></strong></span>
    <button type="button" class="link-btn" id="role-change">Change</button>
    <button type="button" class="link-btn" id="role-clear">Clear</button>
  </div>
</section>"""


def mine_section() -> str:
    def block(key, title, blurb, extra=""):
        return f"""<div class="mine-block" id="{key}-block" hidden>
    <div class="section-head"><div><h2 id="{key}-title">{title}</h2><p id="{key}-blurb">{blurb}</p></div>{extra}</div>
    <div class="grid" id="{key}-grid"></div>
  </div>"""
    return f"""<div data-browse><section class="section container mine js-only" id="mine" hidden>
  {block("saved", "☆ Saved prompts", "Prompts you starred. Stored in this browser.")}
  {block("recent", "🕘 Recently used", "Prompts you previewed, copied or opened.", '<button type="button" class="link-btn link-more" id="recent-clear">Clear history</button>')}
  {block("foryou", "Picks for you", "", '<a class="link-more" id="foryou-more" href="#">See all →</a>')}
</section></div>"""


def home_workflows(workflows: list[Workflow]) -> str:
    if not workflows:
        return ""
    # One per profession first (taxonomy order), so the section shows the breadth; home.js re-orders by role.
    seen, first, rest = set(), [], []
    order = {name: i for i, (name, *_) in enumerate(PROFESSIONS)}
    for w in sorted(workflows, key=lambda w: (order.get(w.profession, 99), w.title)):
        (rest if w.profession in seen else first).append(w)
        seen.add(w.profession)
    picks = (first + rest)[:9]
    return f"""<section class="section container" data-browse>
  <div class="section-head"><div><h2>🔗 Step-by-step workflows</h2><p>Chained prompts that take a whole job from start to finish, built for each profession.</p></div><a class="link-more" href="{url('workflows/')}">All {len(workflows)} workflows →</a></div>
  <div class="grid" id="home-workflows">{''.join(workflow_card(w) for w in picks)}</div>
</section>"""


# --- pages ---------------------------------------------------------------------
DEMO_SLUG = "cold-email-rewrite"
DEMO_VALUES = {"recipient_role": "VP of Engineering", "goal": "book a 20-minute demo next week",
               "draft_email": "Hi Sam, I saw your team is scaling on-call. We help SRE teams cut pages by 40%…"}


def hero_demo(prompts: list[Prompt]) -> str:
    """Animated example card in the hero: blanks fill themselves in, then "Copied" (see home.js)."""
    p = next((x for x in prompts if x.slug == DEMO_SLUG), None)
    if not p:
        return ""
    lines = p.body.strip().splitlines()[:10]
    text = e("\n".join(lines).rstrip())

    def blank(m):
        name = m.group(1)
        ph = "{{" + name + "}}"
        return f'<mark class="mark-empty" data-ph="{e(ph)}" data-fill="{e(DEMO_VALUES.get(name, name))}">{e(ph)}</mark>'
    text = re.sub(r"\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}", blank, text)
    icon, hue, _ = category_meta(p.category)
    return f"""<div class="hero-demo js-only" id="hero-demo" style="--h:{hue}">
      <div class="demo-chrome"><i></i><i></i><i></i><span>See how it works</span></div>
      <div class="demo-top"><span class="card-icon">{icon}</span><span class="card-cat">{e(p.category)}</span></div>
      <h3>{e(p.title)}</h3>
      <pre class="demo-body" aria-hidden="true">{text}</pre>
      <div class="demo-actions"><span class="btn btn-primary btn-sm demo-copy">Copy prompt</span>
        <a class="btn btn-ghost btn-sm" href="{url(f'p/{p.slug}/')}">Try it yourself →</a></div>
    </div>"""


def index_page(prompts: list[Prompt], groups, featured: list[Prompt], profs_of: dict[str, list[str]],
               workflows: list[Workflow] = ()) -> str:
    prof_opts = "".join(f'<option value="{e(k)}">{e(k)}</option>'
                        for k, *_ in PROFESSIONS if len(groups["profession"].get(k, [])) >= 5)
    cats = sorted(groups["category"].items(), key=lambda kv: -len(kv[1]))
    cat_chips = '<button type="button" class="fchip is-on" data-cat="" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="fchip" data-cat="{e(n)}" aria-pressed="false" style="--h:{category_meta(n)[1]}">'
        f'<span>{category_meta(n)[0]}</span>{e(n)}</button>' for n, _ in cats)
    quick = "".join(f'<button type="button" class="pill" data-q="{e(q)}">{e(q)}</button>' for q in QUICK_SEARCHES)
    initial = "\n".join(card(p) for p in sorted(prompts, key=quality_order)[:24])
    cat_meta = {k: [v[0], v[1]] for k, v in CATEGORY_META.items()}
    prof_meta = [{"name": name, "icon": icon, "hue": hue, "slug": slugify(name), "categories": pcats}
                 for name, icon, hue, _, pcats, _ in PROFESSIONS if len(groups["profession"].get(name, [])) >= 5]
    meta = json.dumps({"categories": cat_meta, "professions": prof_meta, "quick": QUICK_SEARCHES}, ensure_ascii=False)
    demo = hero_demo(prompts)
    body = f"""<section class="hero{' hero-has-demo' if demo else ''}">
  <div class="container hero-grid">
    <div class="hero-main">
    <span class="eyebrow">✨ {len(prompts):,} enterprise-grade prompts · free &amp; open source</span>
    <h1>Find the right prompt<br><span class="grad">for the work you do.</span></h1>
    <p class="hero-sub">Curated prompts for engineers, analysts, marketers, managers and more. Search, fill in the blanks, then copy or open in Claude or ChatGPT.</p>
    <div class="searchbox">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 21l-4.3-4.3M10.5 18a7.5 7.5 0 1 1 0-15 7.5 7.5 0 0 1 0 15z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
      <input id="q" type="search" placeholder="Search {len(prompts):,} prompts… e.g. “code review”, “meeting notes”" autocomplete="off"
        aria-label="Search prompts" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="suggest">
      <kbd>/</kbd>
      <div id="suggest" class="suggest" role="listbox" aria-label="Suggestions" hidden></div>
    </div>
    <div class="fchips swipe" id="cat-chips" role="group" aria-label="Filter by category">{cat_chips}</div>
    <div class="pills"><span>Popular:</span>{quick}</div>
    </div>
    {demo}
  </div>
</section>

{role_section(groups)}

{daily_section(daily_pool(prompts), profs_of)}

{mine_section()}

<section class="section section-alt" data-browse id="browse">
  <div class="container">
    <div class="section-head"><div><h2>Browse the library</h2><p>Start from the kind of task, or from the job you do.</p></div>
      <div class="tabs js-only" role="tablist" aria-label="Browse by">
        <button type="button" role="tab" id="tab-task" data-tab="task" aria-controls="panel-task" aria-selected="true">📂 By task</button>
        <button type="button" role="tab" id="tab-role" data-tab="role" aria-controls="panel-role" aria-selected="false">👤 By role</button>
      </div></div>
    <div class="tab-panel" id="panel-task" data-panel="task" role="tabpanel" aria-labelledby="tab-task">
      <h3 class="panel-title">By task</h3>
      <div class="tiles swipe-tiles" id="category-tiles">{category_tiles(groups)}</div>
      <p class="tab-more"><a class="link-more" href="{url('categories/')}">All {len(groups['category'])} categories →</a></p>
    </div>
    <div class="tab-panel" id="panel-role" data-panel="role" role="tabpanel" aria-labelledby="tab-role">
      <h3 class="panel-title">By role</h3>
      <div class="tiles swipe-tiles" id="profession-tiles">{profession_tiles(groups)}</div>
      <p class="tab-more"><a class="link-more" href="{url('professions/')}">All {len(groups['profession'])} professions →</a></p>
    </div>
  </div>
</section>

{home_workflows(workflows)}

{'<div data-browse><section class="section container js-only" id="trending" hidden><div class="section-head"><div><h2>🔥 Trending this week</h2><p>Most copied and opened by people using the library in the last 7 days.</p></div></div><div class="grid" id="trending-grid"></div></section></div>' if COMMUNITY else ''}

<section class="section container" data-browse>
  <div class="section-head"><div><h2>Most-used tasks</h2><p>Coding, writing, summarizing and analysis are the top ways people use AI at work.</p></div></div>
  <div class="grid grid-feature" id="featured">{''.join(card(p, featured=i < 2) for i, p in enumerate(featured))}</div>
</section>

<section class="section container" id="all">
  <div class="section-head"><div><h2 id="results-title">All prompts</h2><p id="result-count" class="muted">{len(prompts):,} prompts · {len(workflows)} workflows</p></div></div>
  <div class="toolbar js-only">
    <div class="active-filters" id="active-filters"></div>
    <div class="toolbar-right">
      <label class="toggle"><input type="checkbox" id="f-ready"><span class="toggle-track"></span>Ready to use</label>
      <select id="f-profession" aria-label="Profession"><option value="">All professions</option>{prof_opts}</select>
      <select id="f-sort" aria-label="Sort"><option value="rec">Recommended</option>{'<option value="pop">Most popular</option>' if COMMUNITY else ''}<option value="az">A–Z</option><option value="vars">Fewest variables</option></select>
    </div>
  </div>
  <div id="results" class="grid">{initial}</div>
  <div id="empty-state" class="empty-state" hidden></div>
  <div class="load-more-wrap"><button type="button" id="load-more" class="btn btn-ghost" hidden>Load more</button></div>
  <p class="kbd-hint js-only"><kbd>/</kbd> or <kbd>⌘K</kbd> search <kbd>j</kbd><kbd>k</kbd> move <kbd>Enter</kbd> preview <kbd>c</kbd> copy <kbd>s</kbd> save <kbd>Esc</kbd> close</p>
</section>
<script type="application/json" id="home-meta">{meta}</script>"""
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME,
               "description": "Free library of AI prompts and step-by-step workflows for Claude, ChatGPT and other assistants."}
    if site_url:
        site_ld["url"] = abs_url("/")
        site_ld["potentialAction"] = {"@type": "SearchAction", "query-input": "required name=search_term_string",
                                      "target": {"@type": "EntryPoint", "urlTemplate": abs_url("/") + "?q={search_term_string}"}}
    return page(f"{SITE_NAME}: free AI prompt library for Claude & ChatGPT", body,
                description=(f"Free, searchable library of {len(prompts):,} AI prompts and {len(workflows)} step-by-step workflows "
                             "for engineers, analysts, marketers, managers and more. Fill in the blanks, then copy or open in Claude or ChatGPT."),
                canonical="/", scripts=["search.js", "home.js", "daily.js"], ld=[site_ld])


def banner(icon: str, hue: int, kicker: str, title: str, blurb: str, count: int) -> str:
    return f"""<section class="banner" style="--h:{hue}">
  <div class="container">
    <a class="crumb" href="{url()}">← Home</a>
    <div class="banner-row"><span class="banner-icon">{icon}</span>
      <div><span class="kicker">{e(kicker)}</span><h1>{e(title)}</h1><p>{e(blurb)}</p></div></div>
    <span class="banner-count">{count} prompts</span>
  </div>
</section>"""


def listing_page(kind: str, name: str, prompts: list[Prompt], canonical: str, extra: str = "",
                 workflows: list[Workflow] = ()) -> str:
    if kind == "category":
        icon, hue, blurb = category_meta(name)
        kicker = "Category"
    elif kind == "profession":
        _, icon, hue, blurb, *_ = PROFESSION_META[name]
        kicker = "Profession"
    else:
        icon, hue, blurb, kicker = ("🏷️" if kind == "tag" else "🧠"), 220, "", kind.title()
    cards = "\n".join(card(p) for p in sorted(prompts, key=quality_order))
    wf = (f"""<div class="wf-block"><div class="section-head"><div><h2>🔗 Step-by-step workflows</h2>
  <p>Chained prompts that take a whole job from start to finish.</p></div></div>
  <div class="grid">{''.join(workflow_card(w) for w in workflows)}</div></div>""" if workflows else "")
    body = f"""{banner(icon, hue, kicker, name, blurb, len(prompts))}
<section class="section container">
  {extra}
  {wf}
  {'<h2 class="list-title">All prompts</h2>' if workflows else ''}
  <div class="local-filter"><input id="local-filter" type="search" placeholder="Filter these {len(prompts)} prompts…" aria-label="Filter"></div>
  <div class="grid" id="local-grid">{cards}</div>
  <p class="empty" id="local-empty" hidden>No prompts match.</p>
</section>"""
    section = {"category": ("Categories", "/categories/"), "profession": ("Professions", "/professions/"),
               "model": ("Models", "/models/"), "tag": ("Tags", "/tags/")}[kind]
    noun = {"model": f"AI prompts for {name}", "profession": f"{name} AI prompts & workflows"}.get(kind, f"{name} AI prompts")
    label = name.replace("-", " ") if kind == "tag" else name
    desc = f"{len(prompts)} free {label} AI prompts" + (f" and {len(workflows)} step-by-step workflows" if workflows else "") + "."
    desc += f" {blurb.rstrip('.')}." if blurb else " Browse, fill in the blanks, then copy or open in Claude or ChatGPT."
    return page(f"{noun} · {SITE_NAME}", body, description=desc, canonical=canonical,
                robots="noindex,follow" if kind == "tag" and len(prompts) < 3 else "",
                ld=[breadcrumbs_ld([("Home", "/"), section, (name, canonical)])],
                scripts=["filter.js"], active={"category": "categories", "profession": "professions"}.get(kind, ""))


def group_index(kind: str, title: str, blurb: str, tiles_html: str, canonical: str) -> str:
    body = f"""<section class="banner" style="--h:250"><div class="container"><a class="crumb" href="{url()}">← Home</a>
<h1>{e(title)}</h1><p>{e(blurb)}</p></div></section>
<section class="section container"><div class="tiles">{tiles_html}</div></section>"""
    return page(f"{title} · {SITE_NAME}", body, description=f"{blurb} Browse free AI prompts on {SITE_NAME}.",
                canonical=canonical, active=kind, ld=[breadcrumbs_ld([("Home", "/"), (title, canonical)])])


def simple_index(kind: str, title: str, groups) -> str:
    items = "".join(f'<a class="chip chip-lg" href="{url(f"{kind}/{slugify(k)}/")}">{e(k)} <b>{len(v)}</b></a>'
                    for k, v in sorted(groups[kind].items(), key=lambda kv: -len(kv[1])))
    body = f"""<section class="banner" style="--h:220"><div class="container"><a class="crumb" href="{url()}">← Home</a><h1>{title}</h1></div></section>
<section class="section container"><div class="chips">{items}</div></section>"""
    what = "AI model" if kind == "model" else "tag"
    return page(f"{title} · {SITE_NAME}", body, canonical=f"/{title.lower()}/",
                description=f"Browse {len(groups[kind])} {what}s to find free AI prompts on {SITE_NAME}.",
                ld=[breadcrumbs_ld([("Home", "/"), (title, f"/{title.lower()}/")])])


def prompt_page(p: Prompt, profs: list[str], related: list[Prompt]) -> str:
    icon, hue, _ = category_meta(p.category)
    variables = p.variables or p.used_vars
    data = json.dumps({"body": p.body, "variables": variables})
    src_html = ""
    if p.meta.get("source"):
        src = e(p.meta["source"])
        if p.meta.get("source_url"):
            src = f'<a href="{e(p.meta["source_url"])}" rel="noopener">{src}</a>'
        author = p.meta.get("author", "")
        by = f' <span class="muted">by {e(author)}</span>' if author and author.lower() != "unknown" else ""
        src_html = f'<div class="pd-item"><span class="pd-label">Source</span><span>{src}{by}</span></div>'
        if p.meta.get("license"):
            src_html += f'<div class="pd-item"><span class="pd-label">License</span><span>{e(p.meta["license"])}</span></div>'
    verified = f'<span class="badge">✓ Verified {e(p.meta["verified_date"])}</span>' if p.meta.get("verified_date") else ""
    if p.meta.get("time_saved"):
        verified = f'<span class="badge badge-time">⏱ Saves {e(p.meta["time_saved"])}</span>' + verified
    prof_chips = "".join(chip("profession", x) for x in profs)
    rel_cards = "".join(card(r) for r in related)
    stat_line, fb_mount, _ = community_bits("prompt", p.slug)
    report = (f'<button type="button" class="link-btn pd-report js-only" data-report-kind="prompt" data-report-slug="{p.slug}">'
              f'⚑ Report a problem</button>') if COMMUNITY else ""
    body = f"""<section class="prompt-hero" style="--h:{hue}">
  <div class="container">
    <nav class="crumbs"><a href="{url()}">Home</a><span>/</span><a href="{url(f'category/{slugify(p.category)}/')}">{icon} {e(p.category)}</a></nav>
    <h1>{e(p.title)}</h1>
    <p class="lead">{e(p.description)}</p>
    <div class="chips">{verified}{'<a class="badge badge-ex" href="#example">📄 See example output</a>' if p.slug in EXAMPLES else ''}{''.join(chip('model', m) for m in p.models)}{''.join(chip('tag', t) for t in p.tags)}</div>
    {stat_line}
  </div>
</section>
<div class="container prompt-layout prompt-layout-wide">
  <div class="wf-main">
  <section class="runner panel{'' if variables else ' runner-novars'}" id="runner">
    {f"""<div class="runner-inputs">
      <div class="panel-head"><h2>1 · Fill in the blanks</h2><span class="muted">{len(variables)} field{'s' if len(variables) != 1 else ''}</span></div>
      <form id="runner-form" class="runner-form"></form>
    </div>""" if variables else ''}
    <div class="runner-preview">
      <div class="panel-head"><h2>{'2 · Your prompt' if variables else 'Your prompt'}</h2><span class="muted">{'Updates as you type' if variables else 'Ready to use, no blanks to fill'}</span></div>
      <pre id="runner-output" class="prompt-body">{e(p.body)}</pre>
      <div class="runner-bar">
        {('<div class="fill-progress js-only"><div class="fill-bar"><span id="fill-bar"></span></div><button type="button" class="link-btn" id="fill-next"></button>'
          + ('<button type="button" class="link-btn fill-example" data-try-example>✨ Try with example</button>' if p.slug in EXAMPLES else '') + '</div>') if variables else ''}
        <div class="actions">
          <button type="button" id="copy-btn" class="btn btn-primary">Copy prompt</button>
          <a id="open-claude" class="btn btn-ghost" target="_blank" rel="noopener"><span class="hide-sm">Open in </span>Claude ↗</a>
          <a id="open-chatgpt" class="btn btn-ghost" target="_blank" rel="noopener"><span class="hide-sm">Open in </span>ChatGPT ↗</a>
        </div>
        <span id="copy-status" class="muted copy-status" aria-live="polite"></span>
      </div>
    </div>
  </section>
  {example_section(p.slug, variables)}
  {fb_mount}
  </div>
  <section class="prompt-details" aria-label="About this prompt">
    <div class="pd-item"><span class="pd-label">Category</span><div class="chips">{chip('category', p.category)}</div></div>
    {f'<div class="pd-item"><span class="pd-label">Great for</span><div class="chips">{prof_chips}</div></div>' if profs else ''}
    {src_html}
    {report}
  </section>
</div>
{f"""<section class="container related-section">
  <div class="section-head"><div><h2>More like this</h2><p>Other {e(p.category)} prompts people use.</p></div>
    <a class="link-more" href="{url(f'category/{slugify(p.category)}/')}">All {e(p.category)} prompts →</a></div>
  <div class="grid">{rel_cards}</div>
</section>""" if rel_cards else ''}
<script type="application/json" id="prompt-data">{data.replace("</", "<\\/")}</script>"""
    canonical = f"/p/{p.slug}/"
    lic = p.meta.get("license", "")
    work = {"@context": "https://schema.org", "@type": "CreativeWork", "name": p.title, "headline": p.title,
            "description": p.description, "genre": p.category, "keywords": ", ".join(p.tags),
            "inLanguage": "en", "dateModified": modified(p), "learningResourceType": "AI prompt",
            "isAccessibleForFree": True, "audience": [{"@type": "Audience", "audienceType": x} for x in profs]}
    if lic:
        work["license"] = LICENSE_URLS.get(lic, lic)
    if p.meta.get("author") and p.meta.get("source") == "Community":
        work["author"] = {"@type": "Person", "name": p.meta["author"]}
    if site_url:
        work["url"] = abs_url(canonical)
        work["isPartOf"] = {"@type": "WebSite", "name": SITE_NAME, "url": abs_url("/")}
    crumbs = breadcrumbs_ld([("Home", "/"), (p.category, f"/category/{slugify(p.category)}/"), (p.title, canonical)])
    meta_desc = p.description if len(p.description) >= 90 else f"{p.description.rstrip('.')}. Free {p.category} AI prompt. {TAIL}"
    title = f"{p.title} – AI Prompt · {SITE_NAME}"
    if len(title) > 70:
        title = f"{p.title} – AI Prompt"
    return page(title, body, description=meta_desc,
                canonical=canonical, scripts=["runner.js"], og_type="article", ld=[work, crumbs])


def workflow_page(w: Workflow, related: list[Workflow]) -> str:
    _, picon, hue, *_ = PROFESSION_META.get(w.profession, ("", "🧩", 250))
    data = json.dumps({"slug": w.slug, "variables": w.variables,
                       "steps": [{"title": st.title, "body": st.body} for st in w.steps]}, ensure_ascii=False)
    steps_html = []
    for i, st in enumerate(w.steps, 1):
        prev = (f'<label class="wf-prev">Paste the result of step {i - 1}'
                f'<textarea data-prev="{i - 2}" rows="4" placeholder="Paste the result of step {i - 1} here…"></textarea></label>'
                if PREV in st.used_vars else "")
        steps_html.append(f"""<li class="wf-step panel" id="step-{i}" data-step="{i - 1}">
  <div class="wf-step-head"><span class="wf-num">{i}</span><div><h3>{e(st.title)}</h3><p class="muted">{e(st.intro)}</p></div>
    <label class="wf-done js-only"><input type="checkbox" data-done="{i - 1}"> Done</label></div>
  {prev}
  <pre class="prompt-body" data-out="{i - 1}">{e(st.body)}</pre>
  <div class="actions js-only">
    <button type="button" class="btn btn-primary btn-sm" data-copy-step="{i - 1}">Copy step {i}</button>
    <a class="btn btn-ghost btn-sm" data-claude="{i - 1}" target="_blank" rel="noopener">Open in Claude ↗</a>
    <a class="btn btn-ghost btn-sm" data-chatgpt="{i - 1}" target="_blank" rel="noopener">Open in ChatGPT ↗</a>
  </div>
</li>""")
    outline = "".join(f'<li><a href="#step-{i}">{e(st.title)}</a></li>' for i, st in enumerate(w.steps, 1))
    rel = "".join(f'<li><a href="{url(f"w/{r.slug}/")}">{e(r.title)}</a></li>' for r in related)
    nvars = len(w.variables)
    stat_line, fb_mount, report = community_bits("workflow", w.slug)
    body = f"""<section class="prompt-hero" style="--h:{hue}">
  <div class="container">
    <nav class="crumbs"><a href="{url()}">Home</a><span>/</span><a href="{url('workflows/')}">Workflows</a><span>/</span><a href="{url(f'profession/{slugify(w.profession)}/')}">{picon} {e(w.profession)}</a></nav>
    <h1>{e(w.title)}</h1>
    <p class="lead">{e(w.description)}</p>
    <div class="chips"><span class="badge badge-time">⏱ Saves {e(w.meta.get('time_saved', ''))}</span><span class="badge badge-wf">🔗 {len(w.steps)}-step workflow</span>{'<a class="badge badge-ex" href="#example">📄 See example output</a>' if w.slug in EXAMPLES else ''}{''.join(chip('tag', t) for t in w.tags)}</div>
    {stat_line}
  </div>
</section>
<div class="container prompt-layout">
  <div class="wf-main">
    <section class="panel wf-inputs" id="wf-inputs">
      <div class="panel-head"><h2>Your inputs</h2><span class="muted">{nvars} field{'s' if nvars != 1 else ''} · used across all steps</span></div>
      <form id="wf-form" class="runner-form"></form>
      <p class="muted wf-how">How it works: fill these in once, then run each step in order. Copy a step into Claude or ChatGPT, and paste the answer into the next step's box.</p>
      <div class="wf-progress js-only"><div class="wf-bar"><span id="wf-bar"></span></div><span id="wf-progress-text">0 of {len(w.steps)} steps done</span></div>
    </section>
    <ol class="wf-steps-list">{''.join(steps_html)}</ol>
    {example_section(w.slug, w.variables, "workflow")}
    {fb_mount}
  </div>
  <aside class="prompt-aside">
    <div class="aside-block"><h4>Steps</h4><ol class="wf-outline">{outline}</ol></div>
    <div class="aside-block"><h4>Made for</h4><div class="chips">{chip('profession', w.profession)}{chip('category', w.category)}</div></div>
    {f'<div class="aside-block"><h4>More workflows</h4><ul class="related">{rel}</ul></div>' if rel else ''}
    {report}
  </aside>
</div>
<script type="application/json" id="workflow-data">{data.replace("</", "<\\/")}</script>"""
    canonical = f"/w/{w.slug}/"
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": w.title, "description": w.description,
             "inLanguage": "en", "dateModified": modified(w), "keywords": ", ".join(w.tags),
             "tool": [{"@type": "HowToTool", "name": "Claude, ChatGPT or another AI assistant"}],
             "step": [{"@type": "HowToStep", "position": i, "name": st.title, "text": st.intro or st.title,
                       **({"url": abs_url(canonical) + f"#step-{i}"} if site_url else {})}
                      for i, st in enumerate(w.steps, 1)]}
    if site_url:
        howto["url"] = abs_url(canonical)
    crumbs = breadcrumbs_ld([("Home", "/"), ("Workflows", "/workflows/"), (w.title, canonical)])
    title = f"{w.title} – AI Workflow · {SITE_NAME}"
    if len(title) > 70:
        title = f"{w.title} – AI Workflow"
    return page(title, body, description=w.description,
                canonical=canonical, scripts=["workflow.js"], active="workflows", og_type="article", ld=[howto, crumbs])


def workflows_index(workflows: list[Workflow]) -> str:
    by_prof: dict[str, list[Workflow]] = defaultdict(list)
    for w in workflows:
        by_prof[w.profession].append(w)
    sections = []
    for name, icon, hue, *_ in PROFESSIONS:
        items = by_prof.get(name)
        if not items:
            continue
        sections.append(f"""<section class="wf-group" id="{slugify(name)}">
  <div class="section-head"><div><h2>{icon} {e(name)}</h2></div><a class="link-more" href="{url(f'profession/{slugify(name)}/')}">All {e(name)} prompts →</a></div>
  <div class="grid">{''.join(workflow_card(w) for w in sorted(items, key=lambda w: w.title))}</div>
</section>""")
    jump = "".join(f'<a class="chip" href="#{slugify(n)}">{i} {e(n)}</a>' for n, i, *_ in PROFESSIONS if by_prof.get(n))
    total = sum(len(w.steps) for w in workflows)
    body = f"""<section class="banner" style="--h:265"><div class="container"><a class="crumb" href="{url()}">← Home</a>
<div class="banner-row"><span class="banner-icon">🔗</span><div><span class="kicker">Workflows</span><h1>Step-by-step workflows</h1>
<p>Chained prompts that take a whole job from start to finish. Fill in your inputs once, then run each step in order.</p></div></div>
<span class="banner-count">{len(workflows)} workflows · {total} steps</span></div></section>
<section class="section container"><div class="chips subnav">{jump}</div>{''.join(sections)}</section>"""
    return page(f"Step-by-step AI workflows · {SITE_NAME}", body,
                description=(f"{len(workflows)} free step-by-step AI workflows that chain prompts together to finish whole tasks, "
                             "from hiring to incident postmortems. Built for Claude, ChatGPT and other assistants."),
                canonical="/workflows/", active="workflows",
                ld=[breadcrumbs_ld([("Home", "/"), ("Workflows", "/workflows/")])])


# --- community pages (Supabase) -------------------------------------------------
def simple_banner(icon: str, kicker: str, title: str, blurb: str, hue: int = 265) -> str:
    return f"""<section class="banner" style="--h:{hue}"><div class="container"><a class="crumb" href="{url()}">← Home</a>
<div class="banner-row"><span class="banner-icon">{icon}</span><div><span class="kicker">{e(kicker)}</span><h1>{e(title)}</h1>
<p>{e(blurb)}</p></div></div></div></section>"""


TIME_CHOICES = ["15 min", "30 min", "45 min", "1 hour", "1–2 hours", "2–3 hours", "3–4 hours", "4–6 hours"]


def submit_page(groups) -> str:
    cats = "".join(f'<option>{e(c)}</option>' for c in sorted(groups["category"]))
    profs = "".join(f'<option>{e(n)}</option>' for n, *_ in PROFESSIONS)
    times = "".join(f'<option>{t}</option>' for t in TIME_CHOICES)
    body = f"""{simple_banner("📝", "Community", "Submit a prompt", "Share a prompt that saves you time. A moderator reviews every submission before it is published, with credit to you.")}
<section class="section container submit-layout">
  <form id="submit-form" class="panel submit-form" novalidate>
    <div class="notice">🔒 Don't include confidential, customer, employee or patient information. Use {{{{variables}}}} for anything the user should fill in.</div>
    <label>Title <span class="muted">(start with a verb, e.g. “Write a Weekly Status Report”)</span>
      <input name="title" maxlength="80" required autocomplete="off"></label>
    <label>Description <span class="muted">(what it produces and for whom, 25–220 characters, third person)</span>
      <textarea name="description" rows="2" maxlength="220" required></textarea></label>
    <div class="form-row">
      <label>Category<select name="category" required><option value="">Choose…</option>{cats}</select></label>
      <label>Profession<select name="profession"><option value="">Any</option>{profs}</select></label>
      <label>Time saved<select name="time_saved"><option value="">Not sure</option>{times}</select></label>
    </div>
    <label>Prompt <span class="muted">(use {{{{double_braces}}}} for inputs, e.g. {{{{meeting_notes}}}})</span>
      <textarea name="body" rows="14" maxlength="12000" required class="mono" placeholder="You are a … &#10;&#10;## Task&#10;…&#10;&#10;## Output format&#10;…"></textarea></label>
    <div class="form-row">
      <label>Your name <span class="muted">(optional, for credit)</span><input name="author_name" maxlength="60" autocomplete="name"></label>
      <label>Link <span class="muted">(optional, https://)</span><input name="author_url" maxlength="200" type="url" placeholder="https://"></label>
    </div>
    <label>Notes for the moderator <span class="muted">(optional)</span><textarea name="notes" rows="2" maxlength="1000"></textarea></label>
    <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
    <p class="muted small">By submitting, you confirm you wrote this prompt (or have the right to share it) and agree to publish it under <a href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">CC0</a>, so anyone can use it.</p>
    <div class="actions"><button class="btn btn-primary" type="submit" id="submit-btn">Submit for review</button><span class="muted" id="submit-status" aria-live="polite"></span></div>
  </form>
  <aside class="prompt-aside">
    <div class="aside-block"><h4>Quality checks</h4><ul class="checks" id="submit-checks"></ul></div>
    <div class="aside-block"><h4>Detected variables</h4><div class="chips" id="submit-vars"><span class="muted">None yet</span></div></div>
    <div class="aside-block"><h4>What makes a great prompt</h4><ul class="tips">
      <li>A clear expert role and task</li><li>Labelled inputs as {{{{variables}}}}</li>
      <li>An exact output format (sections, tables, length)</li><li>Rules: don't invent facts, flag assumptions</li></ul></div>
  </aside>
</section>"""
    return page(f"Submit a prompt · {SITE_NAME}", body, description=f"Share a prompt you use at work with the {SITE_NAME} community. Approved prompts are published free for everyone, with credit to you.",
                canonical="/submit/", scripts=["submit.js"])


def requests_page() -> str:
    profs = "".join(f'<option>{e(n)}</option>' for n, *_ in PROFESSIONS)
    body = f"""{simple_banner("🙋", "Community", "Prompt requests", "Ask for a prompt or workflow you need, and upvote the requests you want too. Popular requests get written first.", 200)}
<section class="section container requests-layout">
  <div>
    <div class="section-head"><div><h2>Open requests</h2><p id="req-count" class="muted">Loading…</p></div></div>
    <ol class="req-list" id="req-list"></ol>
  </div>
  <form id="request-form" class="panel request-form" novalidate>
    <h2>Request a prompt</h2>
    <label>What do you need? <span class="muted">(8–120 characters)</span><input name="title" maxlength="120" required placeholder="e.g. Turn audit evidence into a SOC 2 control narrative"></label>
    <label>Details <span class="muted">(optional)</span><textarea name="details" rows="4" maxlength="1000" placeholder="Inputs you have, output you want, who it's for…"></textarea></label>
    <label>Profession<select name="profession"><option value="">Any</option>{profs}</select></label>
    <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
    <div class="actions"><button class="btn btn-primary" type="submit">Send request</button><span class="muted" id="request-status" aria-live="polite"></span></div>
    <p class="muted small">Requests appear after a quick moderation check.</p>
  </form>
</section>"""
    return page(f"Prompt requests · {SITE_NAME}", body, description=f"Can't find the prompt you need? Request it, or upvote other people's requests, and the {SITE_NAME} community will build the most wanted ones.",
                canonical="/requests/", scripts=["requests.js"])


def admin_page() -> str:
    body = f"""{simple_banner("🛡️", "Admin", "Moderation", "Review submissions, reports, requests and feedback.", 220)}
<section class="section container" id="admin-root"><p class="muted">Loading…</p></section>"""
    return page(f"Moderation · {SITE_NAME}", body, canonical="/admin/", scripts=["admin.js"], noindex=True)


def privacy_page() -> str:
    body = f"""{simple_banner("🔒", "Privacy", "Privacy", "What this site stores and why.", 160)}
<section class="section container prose">
<h2>On your device</h2>
<p>Saved prompts, recently used prompts, your chosen role, theme and workflow progress are stored in your browser's local storage. They never leave your device, and clearing site data removes them.</p>
<h2>Anonymous usage and feedback</h2>
<p>To show what's popular and improve prompts, the site records anonymous events (a prompt was viewed, copied or opened in an AI assistant) and any feedback you choose to send. Each browser gets a random ID so we can limit spam and count each vote once. We don't collect names, emails, IP-based profiles or the text you type into prompt variables.</p>
<h2>Submissions and requests</h2>
<p>Prompts, requests and reports you submit are stored for moderation. If you add your name or a link to a submission, it's shown as credit when the prompt is published. Please don't include confidential, customer, employee or patient information.</p>
<h2>Service providers</h2>
<p>Data is stored with Supabase. The site is hosted on GitHub Pages. Page views are counted with GoatCounter, which doesn't use cookies or track you across sites.</p>
</section>"""
    return page(f"Privacy · {SITE_NAME}", body, canonical="/privacy/",
                description=f"What {SITE_NAME} stores on your device and on our servers, and why.")


# --- main ------------------------------------------------------------------------
def main() -> int:
    prompts = load_all()
    workflows = load_workflows()
    wf_by_prof: dict[str, list[Workflow]] = defaultdict(list)
    for w in workflows:
        wf_by_prof[w.profession].append(w)
    GIT_DATES.update(_git_dates())
    EXAMPLES.update(load_examples())
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(STATIC, DIST / "assets")
    (DIST / ".nojekyll").write_text("")

    groups: dict[str, dict[str, list[Prompt]]] = {k: defaultdict(list) for k in ("category", "model", "tag", "profession")}
    profs_of: dict[str, list[str]] = {}
    for p in prompts:
        profs = professions_for(p.category, p.title, p.description, p.tags, p.meta.get("professions"))
        profs_of[p.slug] = profs
        groups["category"][p.category].append(p)
        for m in p.models:
            groups["model"][m].append(p)
        for t in p.tags:
            groups["tag"][t].append(p)
        for pr in profs:
            groups["profession"][pr].append(p)

    by_slug = {p.slug: p for p in prompts}
    featured = [by_slug[s] for s in FEATURED if s in by_slug][:12]

    pages = ["/"]
    write("index.html", index_page(prompts, groups, featured, profs_of, workflows))

    for w in workflows:
        rel = [r for r in workflows if r.slug != w.slug and r.profession == w.profession]
        rel += [r for r in workflows if r.slug != w.slug and r.profession != w.profession and r.category == w.category]
        write(f"w/{w.slug}/index.html", workflow_page(w, rel[:6]))
        pages.append(f"/w/{w.slug}/")
    write("workflows/index.html", workflows_index(workflows))
    if COMMUNITY:
        write("submit/index.html", submit_page(groups))
        write("requests/index.html", requests_page())
        write("admin/index.html", admin_page())
        write("privacy/index.html", privacy_page())
        pages += ["/submit/", "/requests/", "/privacy/"]
    pages.append("/workflows/")

    for p in prompts:
        same = [r for r in groups["category"][p.category] if r.slug != p.slug]
        mine = set(p.tags) | set(profs_of[p.slug])
        same.sort(key=lambda r: (-len(mine & (set(r.tags) | set(profs_of[r.slug]))), r.title))
        write(f"p/{p.slug}/index.html", prompt_page(p, profs_of[p.slug], same[:6]))
        # Used by the quick-preview drawer and card copy buttons (static/app.js).
        write(f"p/{p.slug}/prompt.json", json.dumps({
            "slug": p.slug, "title": p.title, "description": p.description, "category": p.category,
            "body": p.body, "variables": p.variables or p.used_vars, "source": p.meta.get("source", "Original"),
        }, ensure_ascii=False))
        pages.append(f"/p/{p.slug}/")

    for name, items in groups["category"].items():
        path = f"/category/{slugify(name)}/"
        write(path.strip("/") + "/index.html", listing_page("category", name, items, path))
        pages.append(path)
    for name, items in groups["profession"].items():
        top = Counter(p.category for p in items).most_common(5)
        extra = '<div class="chips subnav"><span class="muted">Top categories:</span>' + "".join(
            f'<a class="chip" href="{url(f"category/{slugify(c)}/")}">{category_meta(c)[0]} {e(c)} <b>{n}</b></a>' for c, n in top) + "</div>"
        path = f"/profession/{slugify(name)}/"
        write(path.strip("/") + "/index.html", listing_page("profession", name, items, path, extra, wf_by_prof.get(name, [])))
        pages.append(path)
    for kind in ("model", "tag"):
        for name, items in groups[kind].items():
            path = f"/{kind}/{slugify(name)}/"
            write(path.strip("/") + "/index.html", listing_page(kind, name, items, path))

    write("categories/index.html", group_index("categories", "Categories", "Prompts grouped by the kind of task.",
                                               category_tiles(groups), "/categories/"))
    write("professions/index.html", group_index("professions", "Professions", "Find prompts for the job you do.",
                                                profession_tiles(groups), "/professions/"))
    write("models/index.html", simple_index("model", "Models", groups))
    write("tags/index.html", simple_index("tag", "Tags", groups))
    pages += ["/categories/", "/professions/"]

    index = [{
        "slug": p.slug, "title": p.title, "description": p.description, "category": p.category,
        "professions": profs_of[p.slug], "models": p.models, "tags": p.tags,
        "vars": len(p.variables or p.used_vars), "source": p.meta.get("source", "Original"), "text": p.body[:600],
        "rank": SOURCE_RANK.get(p.meta.get("source"), 3), "time": p.meta.get("time_saved", ""),
    } for p in prompts] + [{
        "kind": "workflow", "slug": w.slug, "title": w.title, "description": w.description, "category": w.category,
        "professions": [w.profession], "models": w.models, "tags": w.tags + ["workflow"], "vars": len(w.variables),
        "steps": len(w.steps), "source": "Original", "time": w.meta.get("time_saved", ""), "rank": 0,
        "text": " ".join(f"{st.title}. {st.intro}" for st in w.steps)[:600],
    } for w in workflows]
    write("search-index.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))

    write("404.html", page(f"Not found · {SITE_NAME}",
                           f'<section class="banner"><div class="container"><h1>Page not found</h1><p><a href="{url()}">Back to the library</a></p></div></section>',
                           noindex=True))
    if site_url:
        # lastmod: a page changes when any prompt/workflow on it changes.
        newest = max([modified(x) for x in (*prompts, *workflows)] or [""])
        lastmod = {"/": newest, "/workflows/": max([modified(w) for w in workflows] or [newest])}
        for p in prompts:
            lastmod[f"/p/{p.slug}/"] = modified(p)
        for w in workflows:
            lastmod[f"/w/{w.slug}/"] = modified(w)
        for kind in ("category", "profession", "model", "tag"):
            for name, items in groups[kind].items():
                extra = wf_by_prof.get(name, []) if kind == "profession" else []
                lastmod[f"/{kind}/{slugify(name)}/"] = max(modified(x) for x in (*items, *extra))
        # Model pages and tag pages with enough prompts to be useful on their own.
        pages += [f"/model/{slugify(n)}/" for n in groups["model"]]
        pages += [f"/tag/{slugify(n)}/" for n, items in groups["tag"].items() if len(items) >= 3]
        pages += ["/models/", "/tags/"]
        seen, rows = set(), []
        for pth in pages:
            if pth in seen:
                continue
            seen.add(pth)
            mod = lastmod.get(pth, newest)
            rows.append(f"  <url><loc>{e(abs_url(pth))}</loc>" + (f"<lastmod>{mod}</lastmod>" if mod else "") + "</url>")
        write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")
        # Crawlers only read robots.txt at the domain root; this one matters if the site gets its own domain.
        write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: {base}admin/\n\nSitemap: {abs_url('/sitemap.xml')}\n")

    print(f"Built {len(prompts)} prompts, {len(workflows)} workflows, {len(groups['category'])} categories, "
          f"{len(groups['profession'])} professions -> {DIST.relative_to(ROOT)}/ (base {base})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
