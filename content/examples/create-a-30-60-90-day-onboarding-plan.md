## Input: role_and_team
Senior Data Engineer, Analytics Platform team (5 engineers, reports to the Data Platform Manager) at Coastway Travel, an online holiday booking company

## Input: start_date_and_setup
Starts Monday 11 January 2027. Hybrid: office Tuesdays and Thursdays (Bristol), remote other days. Needs laptop, SSO, GitHub, the data warehouse, the orchestration tool, on-call rota tool and read access to the bookings database.

## Input: first_quarter_priorities
1. Take ownership of the nightly bookings pipeline, which fails about twice a month and delays the morning revenue report.
2. Migrate 12 legacy SQL jobs to the orchestration tool before the old scheduler is switched off on 31 March.
3. Join the on-call rota by week 8.

## Output
### 1. Before day one checklist

| Task | Owner | Due |
|---|---|---|
| Send a pre-start note: welcome, first-week plan, and questions about preferred name, pronouns and any accommodations or equipment needs | Manager | 4 Jan |
| Order the laptop; create SSO, GitHub and email accounts | IT | 6 Jan |
| Request warehouse, orchestration tool and read-only bookings database access | Manager | 6 Jan |
| Assign a buddy from the team and introduce them by email | Manager | 6 Jan |
| Book first-week calendar invites (see below) | Manager | 7 Jan |
| Prepare the Bristol office pass and desk for Tuesday | HR | 8 Jan |
| Share the pipeline runbook and the list of 12 legacy jobs in [company wiki] | Buddy | 8 Jan |

### 2. Week one schedule

| Day | Focus | Meetings | Outcome by end of day |
|---|---|---|---|
| Mon (remote) | Set-up and welcome | Video welcome with manager (45 min); buddy call (30 min); IT check | Laptop and all accounts working |
| Tue (office) | Team and architecture | Team standup; architecture walkthrough with buddy (90 min); team lunch | Can sketch the data flow from bookings to the revenue report |
| Wed (remote) | Bookings pipeline | Pairing with buddy on the pipeline code and last 3 failure tickets | Runs the pipeline locally or in dev |
| Thu (office) | Stakeholders | Meet the Head of Revenue Analytics; sit in on the morning revenue report review | Knows who uses the report, and what a delay costs them |
| Fri (remote) | First contribution | Picks a small fix (docs or a test); week-one 1:1 with manager | First pull request opened |

### 3. 30-60-90 plan
**Days 1–30: learn**

| Goal | Activities | Success measure | Check-in question |
|---|---|---|---|
| Understand the bookings pipeline | Pair on 2 incident reviews; read 6 months of failure tickets | Writes a one-page failure analysis with the top 3 causes | What surprised you about why it fails? |
| Map the legacy jobs | Inventory all 12 jobs: owner, schedule, dependencies | Migration plan with order and estimates, agreed with manager | Which jobs worry you most? |
| Build relationships | Meet everyone in the key relationships list | Has met all 8 roles | Who should you be talking to that you aren't? |

**Days 31–60: contribute**

| Goal | Activities | Success measure | Check-in question |
|---|---|---|---|
| Reduce pipeline failures | Ship fixes for the top 2 causes | Fixes merged to production; no repeat of those failure types in 30 days | What's still fragile? |
| Start the migration | Migrate the first 4 jobs | 4 of 12 jobs running in the orchestration tool with alerts | Is the 31 March date realistic? |
| Prepare for on-call | Shadow 2 on-call shifts; update the runbook | Joins the rota in week 8 | What would make on-call less stressful? |

**Days 61–90: own**

| Goal | Activities | Success measure | Check-in question |
|---|---|---|---|
| Own the bookings pipeline | Becomes the named owner; sets up a failure alert | Morning report on time for 20 consecutive working days | What would you change with more time? |
| Finish the migration | Migrate the remaining 8 jobs; decommission plan for the old scheduler | 12 of 12 migrated by 24 March, one week before switch-off | What did we learn for the next migration? |
| Share knowledge | Run a team session on the pipeline | Session held; runbook reviewed by 2 teammates | What should a new joiner learn first? |

### 4. Key relationships
- **Buddy (team engineer):** day-to-day questions. Ask: "What do you wish you'd known in your first month?"
- **Data Platform Manager:** priorities and support. Ask: "How will you know I'm doing well at 90 days?"
- **Head of Revenue Analytics:** main customer of the report. Ask: "What happens on mornings the report is late?"
- **Bookings database owner (backend engineer):** source-data changes. Ask: "How do I hear about schema changes before they land?"
- **Previous pipeline maintainer:** history. Ask: "What have you tried that didn't work?"
- **Infrastructure on-call lead:** on-call norms. Ask: "What does a good handover look like?"
- **Finance reporting analyst:** downstream user. Ask: "Which numbers do you check first?"
- **Owner of the legacy scheduler:** switch-off plan. Ask: "Which jobs have hidden dependencies?"

### 5. Check-in cadence
- **Weekly 1:1 (30 min):**
  - progress on the current phase goals
  - blockers and access issues
  - one thing that's going well
  - one thing that's confusing
  - workload in the hybrid pattern
- **Formal reviews**
  - **Day 30:** *Manager:* is the failure analysis accurate and complete? *New hire:* is anything missing from my set-up or context?
  - **Day 60:** *Manager:* is the migration on track for 31 March? *New hire:* do I have the authority I need to make changes?
  - **Day 90:** *Manager:* is this person ready to own the pipeline fully? *New hire:* what should my next quarter focus on?

### 6. Early warning signs
- **Access still missing after week 1.** Escalate to IT the same day, and pair with the buddy meanwhile.
- **No pull request merged by day 21.** Check whether the scope is too big, and break the work into smaller changes.
- **Rarely speaks in standup or office days.** Ask in the 1:1 what would help, and set up smaller pairing sessions.
- **Migration estimate slips by more than 2 weeks at day 60.** Agree what to cut or where to get help, and tell the scheduler owner early.
