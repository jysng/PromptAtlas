## Input: team_updates
Week ending 11 Dec:
- Ewa (data): migration dry run #2 done, 98.6% of 412k customer records migrated clean, 5,800 failed on address formatting. Script fix in progress, wants dry run #3 next Wed.
- Marco (integration): payment gateway connection working in test. Still waiting on the gateway provider's production certificate, requested 25 Nov, they said "1–2 weeks". Chased again Thu.
- Lina (training): training materials 70% done. Trainer for the Glasgow site off sick, may need to move Glasgow sessions.
- Dev (PM): spent £312k of £450k budget to date. Contractor extension for Ewa (2 extra weeks, ~£14k) not approved yet.
- UAT start was 7 Dec in the plan, actually started 9 Dec, 3 of 4 business teams testing, finance team not started ("year-end close").

## Input: project_baseline
CRM replacement project. Milestones: data migration complete 18 Dec; UAT 7 Dec–8 Jan; staff training 4–15 Jan; go-live 25 Jan 2027. Budget £450,000.

## Input: audience
Steering committee (CFO, COO, Head of Sales). They care about the go-live date, budget, and anything that needs their decision.

## Output
### 1. Overall status: Amber
Go-live on 25 January is still achievable, but data migration, finance user testing and the payment gateway certificate are each forecast to slip or are unconfirmed.

### 2. Summary
- **Progress:** 98.6% of 412,000 customer records migrated cleanly in the second dry run; 3 of 4 business teams are testing.
- **Problem:** finance hasn't started user testing because of year-end close, and the payment gateway's production certificate was requested 16 days ago, beyond the provider's "1–2 weeks".
- **Ask:** approve a 2-week data contractor extension (about £14,000) and agree finance testing dates.

### 3. Milestones

| Milestone | Baseline date | Forecast date | Status | Comment |
|---|---|---|---|---|
| Data migration complete | 18 Dec | Unknown until dry run 3 on 16 Dec | Amber | 5,800 records failed on address format; fix in progress |
| User acceptance testing | 7 Dec–8 Jan | 9 Dec–8 Jan | Amber | Started 2 days late; finance not yet testing |
| Staff training | 4–15 Jan | 4–15 Jan | Amber | Glasgow trainer off sick; sessions may move |
| Go-live | 25 Jan | 25 Jan | Amber | Depends on the three items above and the gateway certificate |

### 4. Done this week
- Second migration dry run completed: 406,200 of 412,000 records clean.
- Payment gateway connection working in the test environment.
- User testing under way with 3 of 4 business teams.
- Training materials 70% complete.

### Planned next week
- Third migration dry run on 16 December with the address fix.
- Escalate the gateway certificate with the provider's account manager.
- Confirm Glasgow training cover or new dates.
- Agree a finance testing window.

### 5. Risks and issues

| Item | Impact | Action | Owner role | Due |
|---|---|---|---|---|
| Gateway production certificate overdue (requested 25 Nov) | Without it, customers can't pay at go-live | Escalate to provider's account manager | Integration lead | 15 Dec |
| Finance not testing (year-end close) | Untested finance processes at go-live | Agree a reduced test window with the CFO | Project manager | 16 Dec |
| Data contractor extension not approved | Migration fix may stall after contract ends | Steering committee decision | Project manager | 16 Dec |
| Glasgow trainer off sick | Glasgow staff may be untrained at go-live | Find a cover trainer or reschedule | Training lead | 18 Dec |

### 6. Decisions or help needed
1. **CFO:** approve the 2-week data contractor extension (about £14,000; spend would rise from £312,000 to about £326,000 of £450,000), by 16 December.
2. **CFO:** release finance users for testing in the first week of January, or accept go-live with limited finance testing, by 16 December.

### 7. Unclear from updates
- When does the data contractor's current contract end?
- Has the gateway provider given any new date since Thursday's chase?
- How many Glasgow staff are affected, and is there a second trainer?
- Does the £312,000 spent include committed but unbilled costs?
