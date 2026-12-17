# PromptAtlas: Prompt Library

A static, $0-hosting prompt library for GitHub Pages. Prompts are Markdown files;
a zero-dependency Python script turns them into a fast static site with
client-side search, browsing by **category** and **profession**, per-prompt pages,
and an interactive `{{variable}}` runner that can copy the result or open it in Claude or ChatGPT.

## Layout

```
content/prompts/*.md        one prompt per file (frontmatter + body)
content/workflows/*.md      multi-step workflows, one per file
scripts/build.py            builds ./dist (HTML, search-index.json, sitemap)
scripts/taxonomy.py         category icons/colours, profession rules, featured prompts
scripts/validate.py         CI quality gate (fields, slugs, {{variables}})
scripts/import_sources.py   imports openly licensed upstream collections
scripts/issue_to_prompt.py  issue form -> prompt file (used by CI)
static/app.js               every page: preview drawer, copy, saved/recent, theme, shortcuts
static/search.js            homepage search, type-ahead, filter chips, sort, empty state
static/home.js              homepage role picker + Saved / Recently used / Picks for you
static/daily.js             Prompt of the day
static/workflow.js          step-by-step workflow runner (/w/<slug>/)
static/community.js         Supabase: usage stats, trending, "was this helpful?", reports, feedback
static/submit.js            /submit/ community prompt form; requests.js: /requests/ board
static/admin.js             /admin/ moderation (magic-link sign-in, admins only)
supabase/migrations/        database tables, security rules and stats functions
scripts/import_submissions.py  approved submissions -> prompt files (nightly GitHub Action)
static/runner.js            full prompt page variable form; filter.js: listing-page filter
.github/workflows/          deploy to Pages; approved issue -> PR
.github/ISSUE_TEMPLATE/     "Submit a prompt" form
```

The build also writes `dist/p/<slug>/prompt.json` for each prompt, which the preview drawer and
card copy buttons fetch. Asset URLs carry a `?v=<content hash>` so browsers pick up new builds.
Saved prompts, history, role and theme are kept in the visitor's `localStorage` only.

Keyboard shortcuts: `/` search · `j`/`k` move between cards · `Enter` preview · `c` copy ·
`s` save · `Esc` close · `?` show shortcuts.

## Categories and professions

Each prompt has one `category`. For imported prompts, `scripts/import_sources.py`
chooses it by scoring keywords (`CATEGORY_KEYWORDS`): a specific keyword such as
"kubernetes" counts 3, a generic one such as "data" counts 1, and a match in the
title counts ×4, in the description ×2 and in the body ×1. When the rules get it
wrong, pin the category in `content/overrides.json` under `categories`, keyed by
the prompt's slug. Professions (Software Engineer, Product Manager,
HR & Recruiter, …) are assigned at build time from the category plus keywords
in the title, description and tags. The rules are in `scripts/taxonomy.py`.
To pin them for a prompt, add `professions: ["Data Analyst", "Product Manager"]`
to its frontmatter. Professions with fewer than 5 prompts still get a page but
are left off the homepage. The homepage "Most-used tasks" list is `FEATURED`
in `taxonomy.py`.

## Prompt format

```markdown
---
title: "SQL Query Explainer & Optimizer"
description: "Explain a SQL query and suggest optimizations."
category: "Data"
models: ["Claude Sonnet 5.5", "GPT-4o"]
tags: ["sql", "performance"]
variables: ["sql_dialect", "query"]
verified_date: "2026-12"
---
You are a senior database engineer specializing in {{sql_dialect}}...
{{query}}
```

Values are either bare text, a `"double-quoted string"`, or a JSON-style
`["list", "of", "strings"]`. The filename (kebab-case) is the URL slug.

Optional fields: `professions` (exact names from `scripts/taxonomy.py`, overrides automatic
matching), `time_saved` (honest estimate such as `"45 min"` or `"1–2 hours"`, shown on cards),
and the attribution fields `source`, `source_url`, `license`, `author` for imported prompts.

## Workflow format

Workflows (`content/workflows/*.md`, served at `/w/<slug>/`) chain 3–7 prompts for one
end-to-end job. Visitors fill in the shared inputs once, then run each step in order, pasting
the AI's answer from one step into the next.

```markdown
---
title: "Launch a Feature From Idea to Release Notes"
description: "Takes a feature idea through problem framing, a spec, a checklist and release notes."
category: "Product & Design"
profession: "Product Manager"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["launch", "spec"]
variables: ["feature_idea", "product_context"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Frame the problem
One or two sentences on what this step produces and what to check.
~~~prompt
Prompt text using {{feature_idea}} and {{product_context}}.
~~~

## Write the scoped spec
Intro line.
~~~prompt
Using the framing below… {{previous_output}}
~~~
```

`{{previous_output}}` is the answer from the step before; don't list it in `variables`, and
step 1 can't use it. Tilde fences let prompts contain ``` code blocks.
`python3 scripts/validate.py` checks workflows too.

## Title and description style

`scripts/validate.py` enforces one house style, and CI fails if it's broken:

- **Title:** Title Case (small words like "and", "for", "with" in lowercase), correct
  acronyms and brands (AI, SQL, GitHub, .NET, iOS). Name the role or task: no
  "Act as…", emoji, Markdown, quotes or slug-style dashes/underscores. Under 80 characters.
- **Description:** plain text in third person ("Acts as…", "Reviews…", "Extracts…"),
  starting with a capital letter and ending with punctuation, 25–220 characters.
  No `{{variables}}`, HTML, Markdown or URLs, and it must say more than the title.

Imported prompts are cleaned up automatically by `scripts/normalize.py`.
`content/overrides.json` holds the hand-curated fixes that rules can't make:
- `titles`: clearer titles, keyed by the auto-generated slug
- `descriptions`: hand-written descriptions, keyed by the final slug
- `exclude`: prompts left out of the library (hobby/personal, image or video
  generation, tool-specific, or vague)

The importer applies these on every run, so they survive a refresh from upstream.

## Local development

Requires only Python 3.9+.

```bash
python3 scripts/validate.py
python3 scripts/build.py
python3 -m http.server -d dist 8000
```

## Deploying

1. Push to a GitHub repo (must be public on the Free plan).
2. **Settings → Pages → Source: GitHub Actions.**
3. Push to `main`. The workflow validates, builds with the correct base path
   (works for both `user.github.io` and `user.github.io/repo/`), and deploys.

PRs run validation and a build but do not deploy.

## Imported prompt collections

The library ships with 1,000 prompts: 4 originals plus imports from openly
licensed collections. See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) for the list.
To refresh them from upstream:

```bash
git clone --depth 1 https://github.com/danielmiessler/fabric.git /tmp/fabric
git clone --depth 1 https://github.com/github/awesome-copilot.git /tmp/awesome-copilot
curl -sL https://raw.githubusercontent.com/f/awesome-chatgpt-prompts/main/prompts.csv -o /tmp/prompts.csv
python3 scripts/import_sources.py --clean --fabric /tmp/fabric --copilot /tmp/awesome-copilot \
  --promptschat /tmp/prompts.csv --target 1000
```

`--clean` only removes files that have a `source:` field, so hand-written prompts
are kept. prompts.chat is filtered to business topics (no games, fiction or
lifestyle), English only, and balanced across categories.

## Community features (Supabase)

The site stays static; the browser talks to Supabase directly with the publishable key (public
by design). Visitors are anonymous (a random ID in their browser). Database rules only let them
**add** rows (rate-limited) and read **totals**; only admins can read or moderate raw data.

| Feature | Where |
|---|---|
| Usage stats ("Used 120 times"), 🔥 Trending this week, "Most popular" sort | home, prompt and workflow pages |
| "Was this helpful?" 👍/👎 with reasons and which AI was used | prompt and workflow pages |
| Report a problem | sidebar on prompt and workflow pages |
| Site feedback | 💬 button on every page, footer |
| Submit a prompt (live quality checks, CC0) | `/submit/` |
| Request and upvote prompts | `/requests/` |
| Moderation queue, feedback and usage dashboard | `/admin/` |

### Setup (once)

1. **Create the tables.** With the Supabase CLI:
   ```bash
   brew install supabase/tap/supabase
   supabase login
   supabase link --project-ref inrzanswnwfkbokwizfs
   supabase db push
   ```
   Or paste `supabase/migrations/20261218000000_community.sql` into Supabase → SQL Editor → Run.
2. **Allow admin sign-in redirects.** Supabase → Authentication → URL Configuration: set Site URL to
   your GitHub Pages URL and add `http://localhost:8000/admin/` and `https://<you>.github.io/<repo>/admin/`
   to Redirect URLs.
3. **Make yourself an admin.** Open `/admin/`, sign in with your email link, then in the SQL Editor run
   `insert into public.admins (user_id) select id from auth.users where email = 'you@example.com';`
4. **Publish approved prompts automatically.** In GitHub → Settings → Secrets and variables → Actions,
   add `SUPABASE_SERVICE_KEY` (Supabase → Project Settings → API Keys → secret key). The
   *Community submissions → pull request* workflow runs nightly (or on demand), writes approved
   submissions to `content/prompts/`, validates them and opens a PR. Merge it to publish.

`SUPABASE_URL` / `SUPABASE_KEY` (build env) default to this project; set either to `""` to turn the
features off. Never put the secret/service key in the website or commit it.

## Community submissions

Users open a **Submit a prompt** issue. When a maintainer adds the `approved`
label, a workflow converts it into `content/prompts/<slug>.md`, validates it,
and opens a PR. Create the `approved` and `prompt-submission` labels first, and
enable **Settings → Actions → Allow GitHub Actions to create pull requests**.

## Scaling notes

- The built-in search loads one JSON index (first 600 characters of each prompt, about 1 MB for 1,000 prompts).
  That works fine up to a few thousand prompts. Past that, swap `search.js` for
  [Pagefind](https://pagefind.app), adding `npx pagefind --site dist` after the build step.
- For logins, bookmarks or upvotes, call Supabase straight from the browser
  with the anon key and Row-Level Security. Nothing here has to change.
