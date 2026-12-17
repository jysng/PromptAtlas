#!/usr/bin/env python3
"""Import openly licensed prompts from upstream collections into content/prompts/.

Sources (clone/download them first, then pass the paths):
  --fabric   PATH  clone of https://github.com/danielmiessler/fabric        (MIT)
  --copilot  PATH  clone of https://github.com/github/awesome-copilot       (MIT)
  --promptschat CSV  prompts.csv from https://github.com/f/awesome-chatgpt-prompts (CC0)

  --target N       total prompts to end up with (default 1000). Fabric and
                   awesome-copilot are imported in full; prompts.chat fills the
                   rest, filtered to business-relevant prompts and ranked.
  --clean          delete previously imported files (those with a `source:` field)

Every generated file records source, source_url, license and author so
attribution survives. See THIRD_PARTY_LICENSES.md.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontmatter import PROMPTS_DIR, VAR_RE, load_all, slugify  # noqa: E402
from normalize import clean_description, clean_title, taste_description  # noqa: E402

# --- categorisation ---------------------------------------------------------
CATEGORIES: dict[str, list[str]] = {
    "Software Engineering": ["code", "coding", "developer", "programming", "refactor", "debug", "api", "javascript",
                             "typescript", "python", "java", "c#", ".net", "react", "angular", "rust", "golang", "sql",
                             "unit test", "testing", "software", "architecture", "git", "frontend", "backend",
                             "regex", "algorithm", "code review", "repository", "linux", "terminal", "framework"],
    "DevOps & Cloud": ["devops", "kubernetes", "docker", "terraform", "azure", "aws", "gcp", "cloud", "ci/cd",
                       "pipeline", "infrastructure", "deployment", "sre", "observability", "bicep", "helm"],
    "Security": ["security", "vulnerab", "threat", "cyber", "penetration", "owasp", "malware", "incident response",
                 "risk assessment", "phishing", "compliance audit", "stride", "cve"],
    "Data & Analytics": ["data", "analytics", "dashboard", "statistic", "excel", "spreadsheet", "database",
                         "machine learning", "dataset", "visualization", "kpi", "metrics", "forecast"],
    "AI & Prompt Engineering": ["prompt", "llm", "ai model", "chatgpt", "gpt", "agent", "artificial intelligence",
                                "embedding", "rag "],
    "Writing & Editing": ["writing", "write", "editor", "proofread", "grammar", "rewrite", "essay", "article",
                          "blog", "copywrit", "summar", "tone", "documentation", "technical writ"],
    "Marketing & Sales": ["marketing", "seo", "sales", "advertis", "brand", "campaign", "social media", "email",
                          "customer persona", "landing page", "growth", "lead", "pitch", "copy"],
    "Business & Strategy": ["business", "strategy", "startup", "consult", "management", "okr", "stakeholder",
                            "executive", "swot", "competitive", "operations", "plan", "negotiat", "meeting"],
    "Finance": ["finance", "financial", "accounting", "invest", "budget", "tax", "revenue", "valuation", "bill"],
    "HR & Recruiting": ["recruit", "interview", "resume", "hiring", "candidate", "career", "employee", "hr ",
                        "job description", "onboarding", "performance review", "cover letter"],
    "Legal & Compliance": ["legal", "contract", "law", "compliance", "regulat", "gdpr", "policy", "privacy",
                           "terms of service", "licens"],
    "Product & Design": ["product manager", "product", "ux", "ui ", "user experience", "design", "user story",
                         "roadmap", "requirements", "prd", "accessibility", "agile", "scrum"],
    "Research & Analysis": ["research", "analy", "evaluate", "critique", "claims", "fact-check", "insight",
                            "extract", "paper", "report", "wisdom", "review"],
    "Education & Training": ["teach", "tutor", "learn", "course", "lesson", "student", "explain", "curriculum",
                             "training", "quiz"],
    "Customer Support": ["customer support", "customer service", "help desk", "support ticket", "faq", "complaint"],
    "Healthcare": ["medical", "health", "clinical", "patient", "doctor", "nurse", "diagnos"],
}

# Personal/entertainment themes we exclude from the enterprise filter.
EXCLUDE = re.compile(
    r"\b(game|gaming|story ?tell|fiction|novel|poe(?:m|t|try)\w*|rap(per)?|lyric|song|horoscope|astrolog\w*|tarot|"
    r"dream|joke|buddh\w*|religio\w*|spiritual\w*|"
    r"comedian|role-?play|girlfriend|boyfriend|dating|romantic|anime|minecraft|pokemon|fantasy|dungeon|d&d|"
    r"harry potter|celebrity|movie character|cosplay|magician|fortune|emoji|midjourney|stable diffusion|nsfw|"
    r"sex|drunk|pet|dog|cat|recipe|chef|cocktail|tattoo|zodiac|spiritual|prayer|bible|quran|religio|"
    r"character from|act like .{0,30} from|jailbreak|dan mode|unfiltered|uncensored|"
    r"fashion|wardrobe|stylist|outfit|fitness|workout|gym|travel|vacation|diet|weight loss|meditation|"
    r"relationship coach|life coach|gift|wedding|baby|parenting|influencer|"
    r"hobby|bonsai|crochet|knit\w*|sourdough|espresso|barista|bicycle|cycling|garden\w*|apartment|watercolou?r|"
    r"painting|plant care|home decor|portrait|poster|photorealistic|photograph\w*|cinematic|wallpaper|"
    r"illustration|3d render|sticky notes|dramedy|screenplay|sitcom|hypnotherap\w*|"
    r"ferment\w*|cooking|baking|home \w+ coach|beginner \w+ coach|adult|erotic|flirt\w*|"
    r"storyboard|facial|reference photos?|image transformation|text-to-image|image generation)\b", re.I)
JAILBREAK = re.compile(r"\bDAN\b|do anything now|ignore (?:all )?(?:previous|prior) instructions|developer mode")
NON_ENGLISH_TITLE = re.compile(r"[ãõçâêôàèìòùäöüßñ¿¡]|\b(?:de|com|para|del|los|las|und|der|die|pour|avec|und|het|een)\b", re.I)


_KW_RE = {cat: [(k.strip(), re.compile(r"(?<![a-z0-9])" + re.escape(k.strip()))) for k in kws]
          for cat, kws in CATEGORIES.items()}


def categorize(text: str) -> tuple[str, int, list[str]]:
    """Rough single-text categoriser, used only to filter prompts.chat candidates."""
    t = text.lower()
    best, best_score, best_hits = "Productivity", 0, []
    for cat, kws in _KW_RE.items():
        hits = [k for k, rx in kws if rx.search(t)]
        if len(hits) > best_score:
            best, best_score, best_hits = cat, len(hits), hits
    return best, best_score, best_hits


# Final categoriser: strong (specific) keywords score 3, weak (generic) ones 1; a hit in the
# title counts x4, in the description x2, in the first part of the body x1.
CATEGORY_KEYWORDS: dict[str, tuple[list[str], list[str]]] = {
    "Software Engineering": (
        ["code review", "refactor", "debug", "unit test", "javascript", "typescript", "python", "java", "c#", ".net",
         "react", "angular", "vue", "rust", "golang", "kotlin", "swift", "php", "laravel", "django", "spring boot",
         "frontend", "front-end", "backend", "back-end", "full-stack", "fullstack", "software engineer", "developer",
         "programming", "codebase", "pull request", "commit message", "git diff", "regex", "api design", "sdk",
         "tdd", "test suite", "playwright", "migration", "mcp server", "coding", "source code", "compiler"],
        ["code", "software", "api", "testing", "framework", "repository", "algorithm", "architecture", "linux",
         "terminal", "git", "library", "app", "web app", "implementation"]),
    "DevOps & Cloud": (
        ["devops", "kubernetes", "docker", "terraform", "bicep", "helm", "ansible", "ci/cd", "github actions",
         "azure", "aws", "gcp", "cloud", "sre", "observability", "infrastructure as code", "iac", "serverless",
         "deployment", "new relic", "monitoring", "finops", "incident triage", "logic apps"],
        ["pipeline", "infrastructure", "deploy", "container", "cluster", "uptime", "release"]),
    "Security": (
        ["security", "vulnerab", "threat", "cyber", "penetration", "pentest", "owasp", "malware", "phishing",
         "stride", "cve", "exploit", "osint", "sigma rule", "nuclei", "semgrep", "hackerone", "ctf", "breach",
         "incident response", "prompt injection", "secure by design", "secure-by-design", "zero trust", "siem",
         "red team", "threat intelligence", "email headers"],
        ["risk", "attack", "audit", "hardening", "encryption", "authentication"]),
    "Data & Analytics": (
        ["sql", "database", "data analys", "data analyst", "analytics", "dashboard", "statistic", "excel",
         "spreadsheet", "power bi", "tableau", "dax", "pandas", "dbt", "etl", "data pipeline", "data model",
         "machine learning", "dataset", "visualization", "visualisation", "csv", "eda", "exploratory data",
         "data engineer", "data scien", "bigquery", "snowflake", "pyspark", "query", "chart", "graph from"],
        ["data", "metrics", "kpi", "forecast", "trend", "table"]),
    "AI & Prompt Engineering": (
        ["prompt engineer", "improve prompt", "system prompt", "prompt generator", "prompt optimi", "llm",
         "ai agent", "custom agent", "agent skill", "subagent", "orchestrat", "rag ", "embedding", "hallucination",
         "judge ai", "rate ai", "ai output", "ai response", "meta-prompt", "prompt quality", "reasoning framework"],
        ["prompt", "agent", "ai model", "chatgpt", "gpt", "claude", "artificial intelligence"]),
    "Writing & Editing": (
        ["proofread", "grammar", "rewrite", "essay", "copyedit", "editor", "writing", "humanize", "tone of voice",
         "technical writ", "blog post", "article", "newsletter", "latex", "markdown", "typo", "speechwriter",
         "academic writing", "style guide", "callout", "frontmatter"],
        ["write", "text", "draft", "paragraph", "document", "summar", "documentation", "content"]),
    "Marketing & Sales": (
        ["marketing", "seo", "sales", "advertis", "brand", "campaign", "social media", "cold email", "outreach",
         "landing page", "copywrit", "conversion", "aso", "tiktok", "youtube", "linkedin", "tweet", "podcast",
         "offer", "prospect", "lead generation", "go-to-market", "email marketing", "influenc", "sponsor",
         "affiliate", "e-commerce", "ecommerce", "shopify"],
        ["growth", "audience", "engagement", "customer persona", "pitch", "promotion", "email"]),
    "Business & Strategy": (
        ["business", "strategy", "strategist", "startup", "founder", "consultant", "consulting", "mckinsey",
         "okr", "swot", "stakeholder", "executive", "board meeting", "business plan", "business case",
         "competitive analysis", "go/no-go", "decision", "vision statement", "operations", "due diligence",
         "level of effort", "loe", "eisenhower", "7s", "risk & scenario", "pitch deck", "venture", "vc "],
        ["plan", "management", "meeting", "company", "market", "negotiat", "growth", "corporate"]),
    "Finance": (
        ["finance", "financial", "accounting", "accountant", "invest", "budget", "tax", "valuation", "stock",
         "equity research", "treasury", "yield", "earnings", "portfolio strategist", "trading", "fintech",
         "fundraising", "income", "revenue model", "monetization", "ticker", "macro", "quant"],
        ["revenue", "cost", "profit", "price", "pricing", "money"]),
    "HR & Recruiting": (
        ["recruit", "interview", "resume", "cv ", "hiring", "candidate", "career", "employee", "job description",
         "onboarding", "performance review", "cover letter", "job stories", "talent", "first-time manager",
         "one-on-one", "linkedin about", "overqualification", "job application"],
        ["hr", "team", "job", "manager", "mentor"]),
    "Legal & Compliance": (
        ["legal", "lawyer", "contract", "law", "compliance", "regulat", "gdpr", "hipaa", "privacy policy",
         "terms of service", "terms and conditions", "license", "licence", "legislation", "bill", "patent",
         "consent", "governance", "agreement", "ballot", "proposition", "intellectual property", "cis controls",
         "policy agent", "transparency"],
        ["policy", "privacy", "rights", "clause"]),
    "Product & Design": (
        ["product manager", "product requirements", "prd", "user story", "user stories", "roadmap", "ux", "ui/ux",
         "ui design", "user experience", "design system", "figma", "accessibility", "a11y", "wcag", "agile",
         "scrum", "safe ", "specification", "requirements", "feature", "design document", "wireframe",
         "usability", "product feedback", "logo", "excalidraw", "mermaid", "concept map", "markmap", "diagram"],
        ["design", "product", "prototype", "interface", "user", "visual"]),
    "Research & Analysis": (
        ["research", "paper", "analy", "critique", "claims", "fact-check", "factcheck", "falsifiab",
         "logical fallac", "debate", "argument", "insight", "wisdom", "evaluate", "investigat", "literature",
         "thesis", "systems thinking", "dsrp", "socratic", "rhetorical", "deconstruct", "stoic", "thinker",
         "predictions", "extraordinary claims", "references", "quotes", "intelligence analyst", "geopolit",
         "comparison", "compare"],
        ["extract", "review", "report", "summar", "study", "evidence", "ideas"]),
    "Education & Training": (
        ["teach", "tutor", "lesson", "course", "student", "curriculum", "quiz", "flashcard", "flash card",
         "exam", "learning", "learn ", "vocabulary", "ielts", "toefl", "mnemonic", "reading plan", "lecture",
         "educator", "coach", "bootcamp", "explain math", "explain code", "explain terms"],
        ["explain", "training", "beginner", "understand", "study plan"]),
    "Customer Support": (
        ["customer support", "customer service", "help desk", "support ticket", "faq", "complaint",
         "receptionist", "customer review", "product reviews", "reviews"],
        ["customer", "support"]),
    "Healthcare": (
        ["medical", "health", "clinical", "patient", "doctor", "nurse", "diagnos", "dentist", "dermatolog",
         "therapist", "psychiatr", "psycholog", "acls", "hospital", "pharma"],
        ["care", "symptom", "treatment"]),
    "Productivity": (
        ["meeting minutes", "meeting notes", "action items", "to-do", "todo", "task list", "planner",
         "time management", "productivity", "summarize meeting", "email triage", "schedule", "calendar",
         "notes", "browser tabs", "transcript"],
        ["organize", "task", "plan", "workflow"]),
}
_CAT_RX = {cat: ([re.compile(r"(?<![a-z0-9])" + re.escape(k)) for k in strong],
                 [re.compile(r"(?<![a-z0-9])" + re.escape(k)) for k in weak])
           for cat, (strong, weak) in CATEGORY_KEYWORDS.items()}


def categorize_prompt(title: str, description: str, body: str) -> tuple[str, list[str]]:
    parts = ((title.lower(), 4), (description.lower(), 2), (body[:1500].lower(), 1))
    best, best_score, best_hits = "Productivity", 0.0, []
    for cat, (strong, weak) in _CAT_RX.items():
        score, hits = 0.0, []
        for rx_list, w in ((strong, 3), (weak, 1)):
            for rx in rx_list:
                for text, mult in parts:
                    if rx.search(text):
                        score += w * mult
                        if w == 3:
                            hits.append(rx.pattern.split(")", 1)[1].replace("\\", ""))
                        break  # count each keyword once, in its most important field
        if score > best_score:
            best, best_score, best_hits = cat, score, hits
    return best, list(dict.fromkeys(best_hits))


def tags_for(hits: list[str], extra: list[str]) -> list[str]:
    out = []
    for h in extra + hits:
        s = slugify(h)
        if s not in out and len(s) > 1:
            out.append(s)
    return out[:5]


def first_sentence(text: str, limit: int = 180) -> str:
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))  # drop headings
    text = re.sub(r"[#*_`>]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    m = re.match(r"(.{20,}?[.!?])(\s|$)", text)
    s = m.group(1) if m else text
    return s if len(s) <= limit else s[: limit - 1].rsplit(" ", 1)[0] + "…"


def split_fm(text: str) -> tuple[dict, str]:
    """Very small YAML-ish frontmatter reader for upstream files (key: value only)."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    meta = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip().strip("'\"")
    return meta, text[end + 4:].lstrip("\n")


# --- sources -----------------------------------------------------------------
def from_fabric(root: Path) -> list[dict]:
    out = []
    for sysmd in sorted((root / "data" / "patterns").glob("*/system.md")):
        name = sysmd.parent.name
        if name.startswith("t_"):
            continue  # TELOS patterns are for personal life planning, not enterprise work
        body = sysmd.read_text(encoding="utf-8", errors="replace").strip()
        if len(body) < 200:
            continue
        ident = re.search(r"#\s*IDENTITY( and PURPOSE)?\s*\n+(.+?)(\n#|\Z)", body, re.S | re.I)
        desc = first_sentence(ident.group(2) if ident else body)
        if re.search(r"INPUT:\s*$", body):
            body = body + "\n\n{{input}}"
        else:
            body = body + "\n\n# INPUT\n\n{{input}}"
        title = name.replace("_", " ").strip().title().replace("Ai ", "AI ").replace("Cfp", "CFP")
        cat, _, hits = categorize(f"{name} {desc} {body[:1500]}")
        out.append(dict(title=title, description=desc, category=cat, models=["Any LLM"],
                        tags=tags_for(hits, ["fabric"]), body=body, source="Fabric",
                        source_url=f"https://github.com/danielmiessler/fabric/tree/main/data/patterns/{name}",
                        license="MIT", author="Daniel Miessler & Fabric contributors"))
    return out


def from_copilot(root: Path) -> list[dict]:
    out = []
    for f in sorted((root / "agents").glob("*.agent.md")):
        meta, body = split_fm(f.read_text(encoding="utf-8", errors="replace"))
        body = body.strip()
        if len(body) < 200:
            continue
        stem = f.name.removesuffix(".agent.md")
        title = meta.get("name") or stem.replace("-", " ").title()
        desc = meta.get("description", "")
        if len(desc) < 5 or desc in (">", "|", ">-", "|-"):
            desc = first_sentence(body)
        cat, _, hits = categorize(f"{title} {desc} {body[:1500]}")
        if cat in ("Productivity", "Education & Training", "Writing & Editing") and re.search(r"\bcode|develop", body[:3000], re.I):
            cat = "Software Engineering"
        out.append(dict(title=title, description=first_sentence(desc, 200), category=cat,
                        models=["GitHub Copilot", "Any LLM"], tags=tags_for(hits, ["copilot-agent"]), body=body,
                        source="GitHub awesome-copilot",
                        source_url=f"https://github.com/github/awesome-copilot/blob/main/agents/{f.name}",
                        license="MIT", author="GitHub awesome-copilot contributors"))
    return out


def convert_vars(text: str) -> str:
    def rep(m):
        name = re.sub(r"[^a-zA-Z0-9]+", "_", m.group(1).split(":")[0]).strip("_")
        name = re.sub(r"([a-z])([A-Z])", r"\1_\2", name).lower() or "input"
        if name[0].isdigit():
            name = "v_" + name
        return "{{" + name + "}}"
    return re.sub(r"\$\{([^}]{1,60})\}", rep, text)


def from_promptschat(csv_path: Path) -> list[dict]:
    csv.field_size_limit(10**9)
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
    out = []
    for r in rows:
        if r.get("type") != "TEXT":
            continue
        title, body = r["act"].strip(), r["prompt"].strip()
        if not (400 <= len(body) <= 8000) or not title:
            continue
        if EXCLUDE.search(title) or EXCLUDE.search(body[:600]) or JAILBREAK.search(body) or NON_ENGLISH_TITLE.search(title):
            continue
        if re.search(r"[Ѐ-ӿ؀-ۿ一-鿿぀-ヿ가-힯]", title + body[:300]):
            continue  # keep the library English-only for now
        cat, score, hits = categorize(f"{title} {title} {body[:2000]}")
        if score < 2 or cat == "Productivity":
            continue
        body = convert_vars(body)
        # Raw {{ }} that aren't valid identifiers would confuse the runner; leave them, they won't match VAR_RE.
        out.append(dict(title=title, description=first_sentence(body), category=cat, models=["Any LLM"],
                        tags=tags_for(hits, ["prompts-chat"]), body=body, source="prompts.chat",
                        source_url="https://github.com/f/awesome-chatgpt-prompts",
                        license="CC0-1.0", author=r.get("contributor") or "prompts.chat community",
                        _score=score + min(len(body), 3000) / 1500 + (1 if r.get("for_devs") == "TRUE" else 0)))
    # Interleave categories (best-first within each) so the fill covers the
    # whole enterprise range instead of being dominated by coding prompts.
    by_cat: dict[str, list[dict]] = {}
    for p in sorted(out, key=lambda p: -p["_score"]):
        by_cat.setdefault(p["category"], []).append(p)
    mixed = []
    while any(by_cat.values()):
        for cat in list(by_cat):
            if by_cat[cat]:
                mixed.append(by_cat[cat].pop(0))
    return mixed


# --- writing -----------------------------------------------------------------
_ov_path = PROMPTS_DIR.parent / "overrides.json"
OVERRIDES = json.loads(_ov_path.read_text(encoding="utf-8")) if _ov_path.exists() else {}
OVERRIDES = {"titles": OVERRIDES.get("titles", {}), "exclude": set(OVERRIDES.get("exclude", [])),
             "descriptions": OVERRIDES.get("descriptions", {}), "categories": OVERRIDES.get("categories", {})}
FIELDS = ["title", "description", "category", "models", "tags", "variables", "source", "source_url", "license", "author"]


def norm_body(s: str) -> str:
    return hashlib.sha1(re.sub(r"\W+", "", s.lower())[:4000].encode()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fabric", type=Path)
    ap.add_argument("--copilot", type=Path)
    ap.add_argument("--promptschat", type=Path)
    ap.add_argument("--target", type=int, default=1000)
    ap.add_argument("--clean", action="store_true")
    a = ap.parse_args()

    if a.clean:
        for p in load_all():
            if p.meta.get("source"):
                p.path.unlink()
    existing = load_all()
    slugs = {p.slug for p in existing}
    titles = {p.title.lower() for p in existing}
    bodies = {norm_body(p.body) for p in existing}

    pools = []
    if a.fabric:
        pools.append(("Fabric", from_fabric(a.fabric), None))
    if a.copilot:
        pools.append(("awesome-copilot", from_copilot(a.copilot), None))
    if a.promptschat:
        pools.append(("prompts.chat", from_promptschat(a.promptschat), "fill"))

    written = 0
    for label, items, mode in pools:
        n = 0
        for it in items:
            if mode == "fill" and len(existing) + written >= a.target:
                break
            h = norm_body(it["body"])
            if h in bodies:
                continue
            raw_title = it["title"]
            it["title"] = clean_title(raw_title, source=it["source"])
            auto_slug = slugify(it["title"])[:70].strip("-")
            if auto_slug in OVERRIDES["exclude"]:
                continue
            it["title"] = OVERRIDES["titles"].get(auto_slug, it["title"])
            final_slug = slugify(it["title"])[:70].strip("-")
            if final_slug in OVERRIDES["descriptions"]:
                it["description"] = OVERRIDES["descriptions"][final_slug]
            elif re.search(r"\btaste$", raw_title, re.I):
                it["description"] = taste_description(it["title"])
            else:
                it["description"] = clean_description(it["description"], it["body"], it["title"])
            # Final category from the cleaned title/description (weighted), unless hand-overridden.
            cat, hits = categorize_prompt(it["title"], it["description"], it["body"])
            it["category"] = OVERRIDES["categories"].get(final_slug, cat)
            it["tags"] = tags_for(hits, it["tags"][:1])  # keep the source tag first
            title = it["title"]
            if title.lower() in titles:
                continue  # same title as an earlier (higher-priority) prompt: skip the duplicate
            slug = base = slugify(title)[:70].strip("-")
            i = 2
            while slug in slugs:
                slug, i = f"{base}-{i}", i + 1
            it["title"] = title
            it["variables"] = list(dict.fromkeys(VAR_RE.findall(it["body"])))
            header = "\n".join(f"{k}: {json.dumps(it[k], ensure_ascii=False)}" for k in FIELDS)
            (PROMPTS_DIR / f"{slug}.md").write_text(f"---\n{header}\n---\n{it['body'].strip()}\n", encoding="utf-8")
            slugs.add(slug); titles.add(title.lower()); bodies.add(h)
            n += 1; written += 1
        print(f"{label}: {len(items)} candidates, {n} imported")
    print(f"Total prompts now: {len(existing) + written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
