"""Display metadata for categories and the profession taxonomy.

Professions are derived at build time from each prompt's category plus
keywords in its title/description/tags. A prompt can set an explicit
`professions: ["Software Engineer"]` list in frontmatter to override this.
"""
from __future__ import annotations

import re

# category -> (icon, hue for accent colour, one-line blurb)
CATEGORY_META: dict[str, tuple[str, int, str]] = {
    "Software Engineering": ("💻", 230, "Code review, refactoring, debugging, architecture and tests."),
    "Research & Analysis": ("🔬", 265, "Summarize papers, extract insights, evaluate claims."),
    "Writing & Editing": ("✍️", 25, "Draft, rewrite, proofread and adjust tone."),
    "Data & Analytics": ("📊", 190, "SQL, spreadsheets, dashboards and statistics."),
    "Business & Strategy": ("🚀", 340, "Strategy, planning, meetings and decision-making."),
    "Product & Design": ("🧭", 290, "PRDs, user stories, UX and accessibility."),
    "Marketing & Sales": ("📣", 10, "Campaigns, SEO, copy, outreach and pitches."),
    "Education & Training": ("🎓", 45, "Tutoring, lesson plans, quizzes and explanations."),
    "DevOps & Cloud": ("☁️", 205, "CI/CD, Kubernetes, Terraform and cloud platforms."),
    "AI & Prompt Engineering": ("🤖", 250, "Write, improve and evaluate prompts and agents."),
    "Legal & Compliance": ("⚖️", 215, "Contracts, policies, privacy and regulation."),
    "Security": ("🛡️", 355, "Threat models, vulnerabilities and incident response."),
    "Healthcare": ("🩺", 160, "Clinical, medical and patient communication."),
    "HR & Recruiting": ("👥", 310, "Job descriptions, interviews, resumes and reviews."),
    "Finance": ("💰", 140, "Budgets, analysis, accounting and investing."),
    "Productivity": ("⚡", 55, "Notes, planning and everyday work tasks."),
    "Customer Support": ("🎧", 175, "Ticket replies, reviews and customer communication."),
}
DEFAULT_META = ("📁", 220, "")

# profession -> (icon, hue, blurb, categories, keywords)
PROFESSIONS: list[tuple[str, str, int, str, list[str], list[str]]] = [
    ("Software Engineer", "💻", 230, "Ship better code faster.", ["Software Engineering"],
     ["code", "developer", "refactor", "debug", "api", "unit test", "pull request"]),
    ("DevOps & SRE", "☁️", 205, "Automate, deploy and keep systems reliable.", ["DevOps & Cloud"],
     ["kubernetes", "docker", "terraform", "ci/cd", "deployment", "incident", "observability", "azure", "aws"]),
    ("Security Engineer", "🛡️", 355, "Find and fix risk before attackers do.", ["Security"],
     ["security", "threat", "vulnerab", "stride", "owasp", "malware"]),
    ("Data Analyst", "📊", 190, "Query, analyze and explain data.", ["Data & Analytics"],
     ["sql", "data", "excel", "spreadsheet", "dashboard", "statistic", "analytics"]),
    ("Product Manager", "🧭", 290, "Specs, roadmaps and user stories.", ["Product & Design"],
     ["product", "roadmap", "user story", "prd", "requirements", "feature", "agile", "scrum"]),
    ("Designer", "🎨", 320, "UX, UI, accessibility and visual design.", [],
     ["ux", "ui design", "ui/ux", "accessibility", "a11y", "figma", "user experience", "visual design", "designer"]),
    ("Marketer", "📣", 10, "Campaigns, content, SEO and brand.", ["Marketing & Sales"],
     ["marketing", "seo", "campaign", "brand", "social media", "copywrit", "advertis"]),
    ("Sales & Business Development", "🤝", 30, "Prospecting, outreach and closing.", [],
     ["sales", "prospect", "cold email", "pitch", "lead", "negotiat", "customer"]),
    ("Founder & Executive", "🚀", 340, "Strategy, decisions and communication.", ["Business & Strategy"],
     ["strategy", "startup", "executive", "business", "okr", "investor", "board"]),
    ("Researcher & Analyst", "🔬", 265, "Summarize, extract and evaluate.", ["Research & Analysis"],
     ["research", "paper", "analy", "insight", "claims", "summar"]),
    ("Writer & Content Creator", "✍️", 25, "Draft, edit and polish content.", ["Writing & Editing"],
     ["writing", "write", "essay", "article", "blog", "proofread", "edit"]),
    ("HR & Recruiter", "👥", 310, "Hire, onboard and develop people.", ["HR & Recruiting"],
     ["recruit", "interview", "resume", "hiring", "candidate", "job description", "employee"]),
    ("Legal & Compliance", "⚖️", 215, "Contracts, policy and regulation.", ["Legal & Compliance"],
     ["legal", "contract", "compliance", "gdpr", "policy", "privacy", "regulat"]),
    ("Finance & Accounting", "💰", 140, "Budgets, reporting and analysis.", ["Finance"],
     ["finance", "financial", "accounting", "budget", "invest", "tax", "valuation"]),
    ("Educator & Trainer", "🎓", 45, "Teach, tutor and build courses.", ["Education & Training"],
     ["teach", "tutor", "lesson", "course", "student", "quiz", "curriculum"]),
    ("Healthcare Professional", "🩺", 160, "Clinical notes and patient communication.", ["Healthcare"],
     ["medical", "clinical", "patient", "health", "doctor", "nurse"]),
    ("Customer Support", "🎧", 175, "Resolve tickets and delight customers.", ["Customer Support"],
     ["customer support", "customer service", "support ticket", "help desk", "complaint", "faq", "customer feedback",
      "customer experience", "troubleshoot", "user feedback", "reply to"]),
    ("AI & Prompt Engineer", "🤖", 250, "Build prompts, agents and AI workflows.", ["AI & Prompt Engineering"],
     ["prompt engineer", "improve prompt", "system prompt", "llm", "ai model", "ai agent"]),
    ("Project & Operations Manager", "🗂️", 55, "Plans, meetings and status updates.", ["Productivity"],
     ["meeting", "project plan", "status report", "action items", "stakeholder", "operations", "timeline"]),
]
PROFESSION_META = {p[0]: p for p in PROFESSIONS}

_PROF_RX = [(p[0], set(p[4]), [re.compile(r"(?<![a-z0-9])" + re.escape(k)) for k in p[5]]) for p in PROFESSIONS]

# Hand-picked prompts for the most common real-world AI tasks
# (coding, writing at work, summarizing/research, analysis — per Anthropic and OpenAI usage studies).
FEATURED = [
    "review-code", "improve-writing", "summarize-meeting", "extract-wisdom", "sql-query-explainer",
    "create-prd", "create-stride-threat-model", "cold-email-rewrite", "analyze-research-paper",
    "write-pull-request-description",
    "improve-prompt", "analyze-incident",
]

QUICK_SEARCHES = ["Code review", "Meeting notes", "SQL", "Threat model", "Cold email", "PRD", "Summarize", "Resume"]


SOURCE_TAGS = {"fabric", "copilot-agent", "prompts-chat"}


def category_meta(name: str) -> tuple[str, int, str]:
    return CATEGORY_META.get(name, DEFAULT_META)


def professions_for(category: str, title: str, description: str, tags: list[str], explicit=None) -> list[str]:
    if explicit:
        known = [x for x in explicit if x in PROFESSION_META]
        if known:
            return known
    tags = [t for t in tags if t not in SOURCE_TAGS]
    text = f"{title} {description} {' '.join(tags)}".lower()
    primary = [name for name, cats, _ in _PROF_RX if category in cats]
    scored = []
    for name, cats, rxs in _PROF_RX:
        if name in primary:
            continue
        hits = sum(1 for rx in rxs if rx.search(text))
        if hits:
            scored.append((-hits, name))
    return (primary + [n for _, n in sorted(scored)])[:3]
