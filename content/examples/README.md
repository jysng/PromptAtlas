# Example outputs

Each file here shows an illustrative run of one prompt or workflow. The site shows it on that
prompt's page as **📄 Example output**, and the **Try with these inputs** button fills the form
with the example's inputs.

## File format

The file name is the prompt's or workflow's slug: `content/examples/<slug>.md`, where the slug
matches `content/prompts/<slug>.md` or `content/workflows/<slug>.md`.

```
## Input: variable_name
The value for {{variable_name}}. Can span several lines.

## Input: other_variable
…

## Output
The AI's answer, in Markdown. Must be the last section. It may use its own headings (###),
lists, **bold**, tables, `code`, code fences and > quotes.
```

Rules, checked by `python3 scripts/validate.py`:

- One `## Input:` section for **every** variable in the prompt's `variables` list, and no others.
  A prompt with no variables has no Input sections, only `## Output`.
- No text before the first section. No `{{placeholders}}` left in inputs or output.
- The output is 300–7,000 characters.
- For a **workflow**, the inputs are the workflow's shared `variables` (never
  `previous_output`), and the output is the result of the **final step**. Start it with one
  italic line saying what the earlier steps decided, if that shapes the result.

## Quality bar

An example is the first thing people use to judge a prompt, so it must look like a real,
excellent answer to this exact prompt.

- **Realistic inputs.** Specific, believable, a little messy: a real-sounding draft email,
  actual log lines, a concrete product with numbers. Invent fictional companies and people; never
  use real company names, real people, or anything that looks like real customer, patient or
  employee data. Avoid "Acme" and "John Doe".
- **Follow the prompt exactly.** Use every section, format, length limit and rule it asks for,
  in its order. If it says "under 120 words" or "a table with columns X | Y", do exactly that.
- **Strong, specific output.** Write the answer a top expert would give: concrete, with
  numbers, names from the inputs, and clear recommendations. No filler, no "As an AI…".
- **Internally consistent.** Any numbers, word counts, character counts or percentages you state
  must be correct (count them). Don't contradict the prompt's own rules.
- **Right length.** Long enough to show the shape of a full answer; trim repetitive parts rather
  than padding. Most outputs land between 1,200 and 4,000 characters.
- **Plain, clear English** in the house style: sentence case headings, no emoji in
  the output unless the prompt asks for them.

See `cold-email-rewrite.md` (prompt) and `launch-a-feature-from-idea-to-release-notes.md`
(workflow) for reference examples.
