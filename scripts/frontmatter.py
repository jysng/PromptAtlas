"""Tiny, dependency-free frontmatter parser for prompt files.

Supported frontmatter subset (one key per line):
    key: "quoted string"      -> str
    key: bare string          -> str
    key: ["a", "b"]           -> list (JSON array syntax)
    key: []                   -> empty list
Lines starting with '#' are comments.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = ROOT / "content" / "prompts"
VAR_RE = re.compile(r"\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class FrontmatterError(ValueError):
    pass


@dataclass
class Prompt:
    path: Path
    slug: str
    meta: dict
    body: str
    used_vars: list[str] = field(default_factory=list)

    @property
    def title(self) -> str:
        return self.meta.get("title", self.slug)

    @property
    def category(self) -> str:
        return self.meta.get("category", "Uncategorized")

    @property
    def models(self) -> list[str]:
        return self.meta.get("models", [])

    @property
    def tags(self) -> list[str]:
        return self.meta.get("tags", [])

    @property
    def variables(self) -> list[str]:
        return self.meta.get("variables", [])

    @property
    def description(self) -> str:
        return self.meta.get("description", "")


def parse_value(raw: str, where: str):
    raw = raw.strip()
    if raw.startswith("[") or raw.startswith('"'):
        try:
            return json.loads(raw)
        except json.JSONDecodeError as e:
            raise FrontmatterError(f"{where}: invalid value {raw!r} ({e.msg}); use double quotes") from e
    return raw


def parse_file(path: Path) -> Prompt:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise FrontmatterError(f"{path.name}: file must start with '---' frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise FrontmatterError(f"{path.name}: unterminated frontmatter")
    header, body = text[4:end], text[end + 4:]
    body = body.split("\n", 1)[1] if "\n" in body else ""
    meta: dict = {}
    for n, line in enumerate(header.split("\n"), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise FrontmatterError(f"{path.name}:{n}: expected 'key: value'")
        key, raw = line.split(":", 1)
        key = key.strip()
        if key in meta:
            raise FrontmatterError(f"{path.name}:{n}: duplicate key '{key}'")
        meta[key] = parse_value(raw, f"{path.name}:{n}")
    body = body.strip("\n")
    used = list(dict.fromkeys(VAR_RE.findall(body)))
    return Prompt(path=path, slug=path.stem, meta=meta, body=body, used_vars=used)


def load_all() -> list[Prompt]:
    return [parse_file(p) for p in sorted(PROMPTS_DIR.rglob("*.md"))]


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "x"


# --- workflows -----------------------------------------------------------------
# A workflow is a chain of prompts for one job, e.g. "Run a Hiring Loop". Format (content/workflows/*.md):
#
#   ---
#   title / description / category / models / tags / variables  (same rules as prompts)
#   profession: "HR & Recruiter"       one of taxonomy.PROFESSIONS
#   time_saved: "2–3 hours"            honest estimate for the whole workflow
#   ---
#   ## Step title
#   One or two sentences on what this step produces and what to check.
#   ~~~prompt
#   The prompt. Shared inputs as {{variables}}; {{previous_output}} = the AI's answer from the step before.
#   ~~~
#
# Tilde fences let prompts contain ``` code blocks.
WORKFLOWS_DIR = ROOT / "content" / "workflows"
STEP_RE = re.compile(r"^##\s+(.+?)\s*\n(.*?)^~~~prompt[ \t]*\n(.*?)^~~~[ \t]*$", re.M | re.S)
PREV = "previous_output"


@dataclass
class Step:
    title: str
    intro: str
    body: str

    @property
    def used_vars(self) -> list[str]:
        return list(dict.fromkeys(VAR_RE.findall(self.body)))


@dataclass
class Workflow(Prompt):
    steps: list[Step] = field(default_factory=list)

    @property
    def profession(self) -> str:
        return self.meta.get("profession", "")


def parse_workflow(path: Path) -> Workflow:
    p = parse_file(path)
    steps = [Step(t.strip(), i.strip(), b.strip("\n")) for t, i, b in STEP_RE.findall(p.body)]
    used = list(dict.fromkeys(v for s in steps for v in s.used_vars if v != PREV))
    return Workflow(path=p.path, slug=p.slug, meta=p.meta, body=p.body, used_vars=used, steps=steps)


def load_workflows() -> list[Workflow]:
    return [parse_workflow(p) for p in sorted(WORKFLOWS_DIR.glob("*.md"))] if WORKFLOWS_DIR.exists() else []


# --- example outputs ---------------------------------------------------------------
# content/examples/<slug>.md holds an illustrative run of the prompt or workflow with that slug:
#
#   ## Input: variable_name      (one section per variable, in any order)
#   value text…
#
#   ## Output                    (last section; may contain its own Markdown headings)
#   the AI's answer, in Markdown…
EXAMPLES_DIR = ROOT / "content" / "examples"
EX_INPUT_RE = re.compile(r"^##\s+Input:\s*([a-zA-Z_][a-zA-Z0-9_]*)[ \t]*$", re.M)
EX_OUTPUT_RE = re.compile(r"^##\s+Output[ \t]*$", re.M)


@dataclass
class Example:
    path: Path
    slug: str
    inputs: dict[str, str]
    output: str


def parse_example(path: Path) -> Example:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    out = EX_OUTPUT_RE.search(text)
    if not out:
        raise FrontmatterError(f"{path.name}: missing '## Output' section")
    head, output = text[:out.start()], text[out.end():].strip("\n")
    parts = EX_INPUT_RE.split(head)
    if parts[0].strip():
        raise FrontmatterError(f"{path.name}: text before the first '## Input:' section")
    inputs: dict[str, str] = {}
    for name, value in zip(parts[1::2], parts[2::2]):
        if name in inputs:
            raise FrontmatterError(f"{path.name}: duplicate '## Input: {name}'")
        inputs[name] = value.strip("\n").rstrip()
    return Example(path=path, slug=path.stem, inputs=inputs, output=output.rstrip())


def load_examples() -> dict[str, Example]:
    if not EXAMPLES_DIR.exists():
        return {}
    return {p.stem: parse_example(p) for p in sorted(EXAMPLES_DIR.glob("*.md")) if p.name != "README.md"}
