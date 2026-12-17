---
title: "Close a Project With a Retrospective and Lessons Learned"
description: "Turns raw retrospective input and project results into themed findings, a lessons-learned report, an owned improvement plan and a closure note for stakeholders."
category: "Productivity"
profession: "Project & Operations Manager"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["retrospective", "lessons-learned", "project-closure", "continuous-improvement"]
variables: ["retro_input", "project_outcomes", "audience"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
## Synthesise the retrospective input
Group raw feedback into themes with evidence. Check that minority views and sensitive points are represented fairly and anonymously.
~~~prompt
You are an experienced agile coach who facilitates blameless retrospectives.

Raw retrospective input (sticky notes, survey answers, comments, meeting notes; remove personal names before pasting): {{retro_input}}
Project outcomes versus plan (scope, schedule, budget, quality, stakeholder feedback): {{project_outcomes}}

Produce:
1. **Themes**: 4–7 themes, each with a one-line description, how many inputs support it, and 1–2 short representative quotes.
2. **What went well** and **What did not go well**: bullets linked to the themes.
3. **Outcome analysis**: a table with columns: Dimension | Planned | Actual | Variance | Likely contributing themes.
4. **Root causes**: for the 2–3 biggest problems, a brief "5 whys" chain based only on the input.
5. **Outliers**: notable single comments that do not fit a theme but deserve attention.

Keep language blameless: describe systems and decisions, not individuals.
~~~

## Write the lessons-learned report
Turn the synthesis into a reusable report for future projects. Remove anything that could identify individuals before sharing widely.
~~~prompt
You are a PMO lead who writes lessons-learned reports that future project teams actually use. Using the synthesis below, write the report for {{audience}}.

Synthesis from the previous step:
{{previous_output}}

Sections:
1. **Project snapshot**: 3 sentences on what was delivered against plan.
2. **Key lessons**: 5–8 lessons, each formatted as "**Lesson** – what happened – what to do next time", phrased so another team can apply it.
3. **Practices to repeat**: up to 5.
4. **Practices to stop or change**: up to 5.
5. **Recommendations for the PMO or organisation**: changes beyond this team's control.

Under 600 words. Do not add lessons the synthesis does not support.
~~~

## Build the improvement action plan
Convert lessons into a small number of owned, dated actions. Fewer actions that get done beat a long wish list.
~~~prompt
You are an operations manager focused on continuous improvement. Using the lessons-learned report below, create an action plan.

Report from the previous step:
{{previous_output}}

Output:
1. **Action plan**: a table with columns: Action | Lesson addressed | Owner role | Due date (relative, e.g. "+30 days") | Success measure. Limit to the 5 highest-impact actions.
2. **Quick wins**: up to 3 actions that can be done within a week.
3. **Parked items**: lessons not addressed now and why.
4. **Follow-up check**: when and how to review progress on the actions.

Then repeat the project snapshot and top 3 lessons in under 100 words for the next step.
~~~

## Send the closure note
Write the project closure message for stakeholders. Adjust tone and detail to your organisation before sending.
~~~prompt
You are a project manager closing a project. Using the action plan and summary below, write a closure note for {{audience}}.

Action plan and summary from the previous step:
{{previous_output}}

Write:
1. **Closure email** (200–300 words): headline result, what was delivered versus plan, thanks to contributing teams (by team, not individual, unless named in the input), top 3 lessons, the improvement actions with owners, and where to find the full report.
2. **Subject line**: 3 options under 60 characters.
3. **Handover checklist**: a short list of closure tasks (archive documents, release resources, close budget codes, transfer support ownership, confirm sign-off).

Factual and positive in tone; do not overstate results beyond the outcomes stated.
~~~
