## Input: stakeholder_question
From Dana (VP Product) on Slack: "Is the new onboarding checklist working? Can you pull some numbers before the roadmap review? I want to know if we should invest more in it."

## Input: business_context
Plotbook is a project planning tool for small agencies (free trial for 14 days, then paid per seat). The onboarding checklist (5 steps: create project, invite teammate, add tasks, connect calendar, set a due date) launched to all new workspaces on 15 February 2027. No A/B test was run. Product is deciding whether to staff a second onboarding iteration next quarter.

## Input: available_data
- `events` (Snowflake): one row per product event; workspace_id, user_id, event_name, created_at. Checklist events: `checklist_step_completed` (with step_name), `checklist_dismissed`.
- `workspaces`: workspace_id, created_at, signup_source, team_size_bucket.
- `subscriptions`: workspace_id, trial_started_at, converted_at (NULL if not converted), plan.
- Amplitude dashboards for activation (defined as 3+ tasks created and 1+ teammate invited within 7 days).
- Known gap: `connect calendar` events were not logged until 22 February.

## Input: deadline
Roadmap review on Friday 12 March 2027 (analysis due Thursday 11 March)

## Output
### 1. Decision at stake
This analysis will help Dana decide whether to staff a second onboarding checklist iteration next quarter.

### 2. Sharpened question
For workspaces created 15 Feb–28 Feb 2027, compared with those created 18 Jan–31 Jan 2027, did 7-day activation and 14-day trial conversion change, and do workspaces that complete more checklist steps activate and convert at higher rates?

### 3. Hypotheses
1. 7-day activation is higher after launch. Supported if the rise exceeds normal week-to-week variation.
2. Trial conversion is higher after launch. Supported if 14-day conversion rises; rejected if flat while activation rises.
3. "Invite teammate" is the step most linked to conversion. Supported if converters complete it far more often than other steps.
4. Most users who dismiss the checklist do so before step 2. Supported if over half of `checklist_dismissed` events come before the second completed step.
5. Any change is explained by signup mix. Rejected if the change holds within each signup_source.

### 4. Metric definitions
| Metric | Definition | Grain | Source table | Known caveats |
|---|---|---|---|---|
| 7-day activation | Workspaces with 3+ tasks and 1+ invite within 7 days / workspaces created | Workspace | `events`, `workspaces` | Matches Amplitude definition; reconcile once |
| 14-day trial conversion | Workspaces with converted_at within 14 days of trial_started_at / trials started | Workspace | `subscriptions` | Late Feb cohorts only just complete 14 days by 11 Mar |
| Checklist completion depth | Count of distinct steps completed (0–5) | Workspace | `events` | Calendar step missing before 22 Feb |
| Dismissal rate | Workspaces with `checklist_dismissed` / workspaces created | Workspace | `events` | – |

### 5. Method
1. Compare activation and conversion for pre (18–31 Jan) and post (15–28 Feb) cohorts. Output: table with rates and counts.
2. Repeat by signup_source and team_size_bucket to check mix. Output: table.
3. Plot weekly activation for the 8 weeks before launch to show normal variation. Output: line chart.
4. Funnel of checklist steps, excluding calendar for 15–21 Feb cohorts. Output: funnel chart.
5. Conversion by completion depth (0–1, 2–3, 4–5 steps). Output: table, labelled as correlation, not effect.
6. Where users dismiss the checklist. Output: single number plus bar chart by step.

### 6. Out of scope
- A causal estimate of the checklist's impact: no control group exists.
- Revenue or seat expansion beyond the trial.
- Qualitative feedback on the checklist design.

### 7. Risks to the answer
- **No control group**: any pre/post change could be seasonality or marketing. Mitigation: show the 8-week trend and check by signup source.
- **Self-selection**: motivated users complete more steps and convert anyway. Mitigation: present depth analysis as correlation only.
- **Calendar logging gap**: exclude that step for cohorts before 22 Feb (assumption: the gap affects no other events).
- **Short window**: the 28 Feb cohort's trial ends 14 Mar, after the deadline. Mitigation: use 15–25 Feb for conversion.

### 8. Clarifying questions
1. Is "invest more" judged on activation or on paid conversion?
2. Were there marketing campaigns or pricing changes in late January or February?
3. Is a two-week post-launch window enough, or should we wait for more data?
4. Should we propose an A/B test (holdout) for the next iteration?

### 9. Confirmation message
Hi Dana, here's my plan for the checklist question before the roadmap review. I'll compare workspaces created two weeks before vs. after the 15 Feb launch on 7-day activation and trial conversion, check it holds across signup sources, and show which checklist steps go with conversion and where people drop off. Caveat: with no control group, this shows correlation, not proof the checklist caused it. Two quick questions: should "invest more" be judged on activation or paid conversion? And were there any campaigns or pricing changes in late Jan or Feb? I'll share results Thursday 11 March.
