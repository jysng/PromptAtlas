"""Normalize prompt titles and descriptions into one consistent house style.

House style
-----------
Title:        Title Case (AP-style small words lowercase), correct acronyms/brands,
              no "Act as…" prefix, no slugs, emoji, Markdown or trailing "Prompt",
              at most ~70 characters.
Description:  One or two plain-text sentences, third person ("Acts as…", "Extracts…",
              "Reviews…"), capitalized, ending in punctuation, at most 200 characters,
              no Markdown/HTML/{{variables}}/metadata, and never just a copy of the title.
"""
from __future__ import annotations

import re

SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "from", "in", "into", "nor", "of", "on", "or",
         "per", "the", "to", "via", "vs", "vs.", "with"}

# lower-cased token -> canonical spelling
CANON = {w.lower(): w for w in """
AI API APIs SQL UI UX CTF CSV JSON PRD SEO HTML CSS DM PR PRs LLM LLMs AWS GCP MCP CLI CI CD CI/CD OKR OKRs KPI KPIs
SRE QA HR B2B B2C SaaS SWE KQL XDR SIEM SOAR BIM ISC RPG CFP SPQA DSL HTTP HTTPS TLS SSH DNS VPN PDF SVG XML YAML URL URLs UUID ML NLP RAG REST gRPC GraphQL OAuth JWT SDK SDKs IaC CDK SLA SLO
SLOs ETL ELT BI CRM ERP CEO CTO CFO CMO COO VP OSINT STRIDE OWASP GDPR HIPAA SOC SOX PCI ISO WCAG ARIA SOLID MVC MVVM
DDD TDD BDD UML ERD PM PMs IT ROI ADR ADRs RFC RFCs CVE CVEs DevOps DevSecOps MLOps FinOps GitOps GitHub GitLab
JavaScript TypeScript Node.js NodeJS PostgreSQL MySQL SQLite MongoDB NoSQL Redis Kafka Kubernetes Terraform Ansible
iOS macOS Android VS Code VSCode .NET ASP.NET C# F# C++ PHP Laravel WordPress Shopify Salesforce HubSpot Excel
PowerPoint LinkedIn YouTube TikTok ChatGPT OpenAI Claude Copilot Azure Bicep Docker Helm Next.js React Vue Angular
Svelte Tailwind Django Flask FastAPI PyTorch TensorFlow NumPy pandas dbt Snowflake Databricks BigQuery Power BI Tableau
Jira Confluence Figma Playwright Selenium Jest Cypress Rust Go Golang Python Java Kotlin Swift Scala Ruby Rails Elixir
Haskell Bash PowerShell Linux Unix Windows Mermaid Markdown LaTeX H3 IELTS TOEFL STEM PhD MBA ESG M&A NPS EOD Q&A
""".split()}
CANON.update({"vscode": "VS Code", "javascript": "JavaScript", "typescript": "TypeScript", "github": "GitHub",
              "nodejs": "Node.js", "a11y": "a11y", "ai-powered": "AI-Powered", "e-commerce": "E-commerce",
              "ecommerce": "E-commerce", "devops": "DevOps", "ios": "iOS", "oss": "OSS", "faq": "FAQ", "faqs": "FAQs"})

EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍⬀-⯿]+")
PERSONA_PREFIX = re.compile(r"^(?:please\s+)?(?:i\s+want\s+you\s+to\s+|i\s+need\s+you\s+to\s+)?(?:act|acting|behave)\s+(?:as|like)\s+(?:an?\s+|the\s+|my\s+)?", re.I)


# --- titles ------------------------------------------------------------------------
def _case_word(word: str, first: bool, last: bool) -> str:
    # keep separators like "/" and "-" while casing each part
    if re.search(r"[/-]", word) and word.lower() not in CANON:
        parts = re.split(r"([/-])", word)
        return "".join(p if p in "/-" else _case_word(p, first and i == 0, last) for i, p in enumerate(parts))
    core = word.strip("()[]\"'“”‘’:,.!?")
    if not core:
        return word
    lead, trail = word[: word.find(core)], word[word.find(core) + len(core):]
    low = core.lower()
    ver = re.match(r"^(react|vue|angular|python|node|java|php|ruby|ios|android|html|css|es|net|django|rails)(\d[\d.]*)$", low)
    if ver:  # react18 -> React 18
        name = CANON.get(ver.group(1), ver.group(1).capitalize())
        return lead + f"{name} {ver.group(2)}" + trail
    if low in CANON:
        out = CANON[low]
    elif core.islower() and re.search(r"\d", core):
        out = core[:1].upper() + core[1:]  # alfa2 -> Alfa2, neo4j -> Neo4j
    elif re.search(r"[a-z][A-Z]|[A-Z].*[A-Z].*[a-z]|\d|^\.|[#+&]", core) and not core.isupper():
        out = core  # deliberate mixed case / versions: iPhone, OpenAPI, v2, .NET, C#
    elif core.isupper() and len(core) <= 5:
        out = core  # likely acronym: HLBPA, STEM
    elif low in SMALL and not first and not last:
        out = low
    else:
        out = low[:1].upper() + low[1:]
    return lead + out + trail


def title_case(s: str) -> str:
    words = s.split()
    out = []
    for i, w in enumerate(words):
        after_colon = i > 0 and re.search(r"[:–—]$", words[i - 1]) is not None
        out.append(_case_word(w, i == 0 or after_colon, i == len(words) - 1))
    return " ".join(out)


def clean_title(raw: str, *, source: str = "") -> str:
    t = EMOJI_RE.sub("", raw)
    t = re.sub(r"^[#>*\s\"'“”]+|[\"'“”*\s]+$", "", t)
    t = t.replace("_", " ")
    if " " not in t.strip() and "-" in t:  # slug: aws-cloud-expert
        t = t.replace("-", " ")
    t = PERSONA_PREFIX.sub("", t)
    t = re.sub(r"^(?:you\s+are\s+(?:an?\s+|the\s+)?)", "", t, flags=re.I)
    stripped = re.sub(r"\s+(?:system\s+)?prompt(?:\s+template)?$", "", t, flags=re.I)
    if len(stripped.split()) >= 2:  # keep "Improve Prompt"; drop the noise in "Cold Email Writer Prompt"
        t = stripped
    t = re.sub(r"\s+taste$", " Best Practices", t, flags=re.I)
    t = re.sub(r"\s+", " ", t).strip(" -–—:·.")
    if len(t) > 70:  # sentence-like title: cut at a natural break
        m = re.match(r"(.{12,70}?)(?:\s+(?:that|which|who|using|with|for)\s|[,:;(–—-]\s?)", t)
        t = m.group(1) if m else " ".join(t[:70].split()[:-1])
        t = t.strip(" -–—:,")
    if t.isupper() or t.islower() or source == "Fabric":
        t = t.lower()
    return title_case(t) if t else raw.strip()


# --- descriptions ------------------------------------------------------------------
META_LINE = re.compile(r"^\s*(?:[-*]\s*)?(?:name|title|author|version|v\d[\w.]*|date|updated|model|tags?|description|"
                       r"role|system prompt|prompt|identity|purpose|goal|context|who you are|license)\s*[:=]", re.I)

THIRD_PERSON_IRREGULAR = {"are": "is", "be": "is", "have": "has", "do": "does", "go": "goes"}


def _strip_markup(text: str) -> str:
    text = re.sub(r"<[^>\n]{0,80}>?", " ", text)                     # <tags>, <role
    text = re.sub(r"\{\{\s*([^}]+?)\s*\}\}", r"\1", text)            # {{var}} -> var
    text = re.sub(r"\$\{([^}:]+)(?::[^}]*)?\}", r"\1", text)         # ${var:default}
    text = re.sub(r"\{[a-z_]+:[^}]*\}", " ", text)                   # {date:last 14 days}
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)             # [link](url)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"[*_`#>|]+", " ", text)
    text = re.sub(r"^\s*(?://+|[-•]+|\d+[.)])\s*", "", text)          # leading bullets / comments
    return re.sub(r"\s+", " ", text).strip()


def _sentences(body: str) -> list[str]:
    lines = []
    raw = [l.strip() for l in body.splitlines()]
    for i, s in enumerate(raw):
        if not s or s.startswith(("#", "```", "|", "---")) or META_LINE.match(s):
            continue
        # heading-like line (short, no sentence punctuation) followed by more text: skip it
        nxt = next((x for x in raw[i + 1:] if x), "")
        if nxt and len(s.split()) <= 10 and not re.search(r"[.!?]$", s) and not s.startswith(("-", "*")):
            continue
        lines.append(_strip_markup(s))
    text = " ".join(l for l in lines if l)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", text)
    return [p.strip() for p in parts if len(p.strip()) > 3]


def _third_person(verb: str) -> str:
    if "-" in verb:  # stress-test -> stress-tests
        head, _, tail = verb.rpartition("-")
        return head.lower() + "-" + _third_person(tail)
    v = verb.lower()
    if v in THIRD_PERSON_IRREGULAR:
        return THIRD_PERSON_IRREGULAR[v]
    if re.search(r"(s|sh|ch|x|z|o)$", v):
        return v + "es"
    if re.search(r"[^aeiou]y$", v):
        return v[:-1] + "ies"
    return v + "s"


PRONOUNS = [(r"\bI am\b", "you are"), (r"\bI'm\b", "you're"), (r"\bI've\b", "you've"), (r"\bI'll\b", "you'll"),
            (r"\bI\b", "you"), (r"\bmy\b", "your"), (r"\bme\b", "you"), (r"\bmine\b", "yours"), (r"\bmyself\b", "yourself")]


def _voice(s: str) -> str:
    """Rewrite persona-style openers into third-person descriptions."""
    s = re.sub(r"^(?:system prompt|prompt|role|task|description|agent|identity|who you are|about you)\s*[:\-–]?\s*"
               r"(?=[A-Z])", "", s, flags=re.I)
    s = re.sub(r"^(?:hello|hi|hey)[,!]?\s+(?:chatgpt|claude|ai)?[,!.]?\s*", "", s, flags=re.I)
    s = re.sub(r"^please\s+", "", s, flags=re.I)
    s = re.sub(r"^(?:you\s+are\s+)?now\s+acting\s+as\b", "Act as", s, flags=re.I)
    # Drop a short heading-like prefix glued onto the real opener: "Expert coder You are…", "Agent: agent You are…"
    m = re.match(r"^[^.!?]{1,60}?\s(?=(?:You are|You will|Act as|Act like|I want you to)\b)", s)
    if m:
        s = s[m.end():]
    s = re.sub(r"^you\s+are\s+(?:currently\s+)?acting\s+as\b", "Act as", s, flags=re.I)
    s = re.sub(r"^you\s+are\s+tasked\s+with\b", "Tasked with", s, flags=re.I)
    s = re.sub(r"^you\s+(?:will|must|should)\s*:\s*", "", s, flags=re.I)  # "You will: Develop…" list header
    s = re.sub(r"^(?:adopt|assume|take\s+on|play)\s+the\s+(?:role|persona)\s+of\s+", "Act as ", s, flags=re.I)
    s = re.sub(r"^(?:objective|goal|purpose|aim|mission)\s*:\s*(?:to\s+)?", "", s, flags=re.I)
    if re.match(r"^(?:you\s|act\s|acting\s|behave\s)", s, re.I):
        # In "You are X, renowned for your…", "your" is the AI's own: make it "their" *before* my -> your.
        s = re.sub(r"\byour\b", "their", s)
        s = re.sub(r"\byourself\b", "themselves", s)
    # First-person *user* statements from "act as" prompts: describe what the prompt takes / helps with.
    s = re.sub(r"^I(?:'ll|\s+will)\s+(?:provide|give|share|send|describe|paste|type|input|tell|supply)"
               r"(?:\s+you)?(?:\s+with)?(?:\s+some)?\s+", "Takes ", s, flags=re.I)
    s = re.sub(r"^I\s+(?:want|need|would like)\s+to\s+", "Helps you ", s, flags=re.I)
    m = PERSONA_PREFIX.match(s)
    if m:
        art = re.match(r"^(?:i\s+want\s+you\s+to\s+)?(?:act|acting|behave)\s+(?:as|like)\s+(an?\s+|the\s+|my\s+)?", s, re.I)
        article = (art.group(1) or "").strip().lower() if art else ""
        article = {"my": "your"}.get(article, article)
        rest = s[m.end():]
        s = "Acts as " + (article + " " if article else "") + rest
    elif re.match(r"^you\s+are\b", s, re.I):
        rest = re.sub(r"^you\s+are\s+", "", s, flags=re.I)
        ing = re.match(r"^(\w+?)(?:ing)\b", rest)
        if ing and rest.split()[0].lower().endswith("ing"):
            return "You " + rest  # "You are running…": rejected by the caller, which tries the next sentence
        if re.match(r"(?:skilled|able|capable|responsible|known|great|good|excellent|proficient|experienced|"
                    r"adept|fluent|passionate|dedicated|committed|tasked|designed|built|trained|specialized)\b", rest, re.I):
            return "Is " + rest  # adjective phrase: "Is skilled in…", not "Acts as skilled in…"
        s = "Acts as " + re.sub(r"^my\b", "your", rest)
    else:
        for pat in (r"^you\s+(?:will|should|must|can|could|would|may|might|shall|need\s+to)\s+(?:also\s+)?",
                    r"^i\s+want\s+you\s+to\s+",
                    r"^your\s+(?:main\s+|primary\s+)?(?:task|job|goal|role|mission|purpose)\s+is\s+to\s*:?\s*", r"^you\s+"):
            m2 = re.match(pat + r"((?:\w+ly\s+)?)([\w-]+)", s, re.I)
            if m2:
                adverb = m2.group(1).strip()  # "critically assess" -> "Critically assesses"
                verb = _third_person(m2.group(2))
                s = (f"{adverb.capitalize()} {verb}" if adverb else verb.capitalize()) + s[m2.end():]
                break
    # "…and you provide honest advice" -> "…and provides honest advice"
    s = re.sub(r"\b(and|then)\s+you\s+(?:will\s+)?([a-z][\w-]+)",
               lambda m: f"{m.group(1)} {_third_person(m.group(2))}" if m.group(2) not in ("can", "should", "must") else m.group(0), s)
    for pat, rep in PRONOUNS:
        s = re.sub(pat, rep, s)
    # a/an agreement after our rewrites (and upstream typos): "Acts as a expert" -> "Acts as an expert"
    # (lowercase words only, so acronyms like "a UI"/"an SQL" are left alone)
    s = re.sub(r"\b([Aa]) (?!one\b|once\b|eu)([aeio][a-z]|u(?:n(?!i)|p|s(?!e|u|a)|t|l|m|g)[a-z]*)",
               lambda m: f"{m.group(1)}n {m.group(2)}", s)
    s = re.sub(r"\b([Aa])n (?!h)([b-df-gj-np-tv-z][a-z])", lambda m: f"{m.group(1)} {m.group(2)}", s)
    return s


def _finish(s: str, limit: int) -> str:
    s = re.sub(r"\s+([,.;:!?])", r"\1", s).strip(" -–—:;,")
    if len(s) > limit:
        cut = s[:limit]
        # prefer ending at a clause boundary
        m = re.search(r"^(.{60,})[,;]\s", cut)
        s = (m.group(1) if m else cut.rsplit(" ", 1)[0]).rstrip(" ,;:-–—(") + "…"
    if s and s[0].islower():
        s = s[0].upper() + s[1:]
    if s and not re.search(r"[.!?…)\"”]$", s):
        s += "."
    return s


def _same(a: str, b: str) -> bool:
    n = lambda x: re.sub(r"[^a-z0-9]", "", x.lower().replace("acts as", "").replace("act as", ""))
    return n(a) == n(b) or (len(n(a)) < len(n(b)) + 12 and n(a).startswith(n(b)))


NOISE_RE = re.compile(r"\bIQ\b|(?:super|hyper)-?intelligent|ultra-wise|\bASI\b|={5,}|"
                      r"^(?:spend \d+|take a (?:deep )?breath|think step|slow down|take a step back)", re.I)


def _is_noise(s: str) -> bool:
    """Persona hype or process instructions that don't describe what the prompt does."""
    return bool(NOISE_RE.search(s))


def clean_description(raw: str, body: str, title: str, *, limit: int = 200) -> str:
    """Use `raw` if it is a real description; otherwise derive one from the body."""
    candidates = []
    if raw and not re.match(r"^[>|]-?$", raw.strip()):
        candidates.append(_strip_markup(raw))
    candidates += _sentences(body)[:8]
    chosen = ""
    for c in candidates:
        c = _voice(c)
        if len(c) < 25 or _same(c, title) or META_LINE.match(c) or re.match(r"^[\W\d]+$", c):
            continue
        if re.match(r"^(?:you|I)\b", c, re.I):  # still first/second person: try the next sentence
            continue
        if _is_noise(c):
            continue
        if len(re.findall(r"\b[A-Z][A-Z ]{2,}:", c)) >= 2:  # form-like "KEY: value - KEY: value" residue
            continue
        chosen = c
        break
    if not chosen:
        chosen = f"Acts as {'an' if title[:1].lower() in 'aeiou' else 'a'} {title} and helps with related tasks."
    # a very short first sentence reads better with the next one appended
    # (but never two "Acts as…" sentences in a row)
    if len(chosen) < 70:
        opener = chosen.split()[0].lower()
        rest = [s for s in (_voice(x) for x in candidates)
                if s != chosen and not _same(s, title) and len(s) > 20 and not re.match(r"^(?:you|I)\b", s, re.I)
                and s.split()[0].lower() != opener and not _is_noise(s)
                and len(re.findall(r"\b[A-Z][A-Z ]{2,}:", s)) < 2]
        if rest and len(chosen) + len(rest[0]) < limit:
            chosen = chosen.rstrip() + ("" if chosen.endswith((".", "!", "?")) else ".") + " " + rest[0]
    # imperative opener -> third person: "Provide expert guidance…" -> "Provides expert guidance…"
    m = re.match(rf"^({IMPERATIVES})\b", chosen, re.I)
    if m:
        chosen = _third_person(m.group(1)).capitalize() + chosen[m.end():]
    # verb lists: "Creates, update, or review…" -> "Creates, updates, or reviews…"
    m = re.match(r"^(\w+s)((?:,\s*\w+)*,?\s+(?:or|and)\s+)(\w+)\b", chosen)
    if m and re.fullmatch(IMPERATIVES, m.group(3), re.I):
        middle = re.sub(r"(,\s*)(\w+)", lambda x: x.group(1) + (_third_person(x.group(2))
                        if re.fullmatch(IMPERATIVES, x.group(2), re.I) else x.group(2)), m.group(2))
        chosen = m.group(1) + middle + _third_person(m.group(3)) + chosen[m.end():]
    return _finish(chosen, limit)


IMPERATIVES = ("provide|create|generate|help|review|analy[sz]e|write|build|design|convert|extract|summari[sz]e|explain|"
               "identify|transform|develop|guide|assist|evaluate|plan|translate|optimi[sz]e|audit|debug|test|implement|"
               "manage|draft|produce|craft|turn|find|compare|validate|refactor|migrate|deploy|automate|monitor|"
               "investigate|research|teach|coach|support|answer|rewrite|improve|polish|organi[sz]e|map|scan|triage|"
               "challenge|conduct|perform|deliver|ensure|enable|orchestrate|bootstrap|interview|estimate|update|fix|"
               "maintain|configure|upgrade|document|refine|assess|detect|prioriti[sz]e|recommend")


def taste_description(title: str) -> str:
    subject = re.sub(r"\s+Best Practices$", "", title)
    return f"Opinionated, field-tested best practices for {subject} from an experienced engineer."
