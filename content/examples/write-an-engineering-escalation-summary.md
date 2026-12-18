## Input: ticket_thread
[Mon 8 Nov, 09:12] Customer (ops manager, Calder Care Homes): Hi, the timesheet export is showing negative hours for some of our night staff. Our payroll provider rejected the file this morning. We need to submit by Wednesday 5pm or 60 staff get paid late. Really urgent please!!
[09:40] Agent (Tier 1): Sorry about this. Could you send the file and tell me which staff?
[10:05] Customer: Attached. It's anyone on the 22:00–06:00 shift at Brookfield and Elm House. Day shifts look fine. Exported from Reports > Timesheets > Export CSV, period 25 Oct–7 Nov. It worked fine last month.
[10:30] Agent (Tier 1): I've tried clearing cache and re-exporting on our side, same result. Escalating to Tier 2.
[11:15] Tier 2 (me): Reproduced in their workspace. Night shifts on or before 30 Oct export correctly (8.00). Shifts from 31 Oct onward show -16.00. Shift view in the app shows the correct 8h. Told customer we're escalating to engineering and will update by 3pm today.

## Input: customer_impact
Calder Care Homes, Business plan, £28k ARR, 4 sites, 312 staff. 60 night-shift staff affected in this pay period. Payroll file due Wed 10 Nov 17:00 GMT. Unknown if other customers are affected.

## Input: logs_or_diagnostics
Workspace ID: ws_7f3a91c2
Export job ID: exp_20271108_0915_4472
CSV rows (anonymised):
EMP-1043,2027-10-30,22:00,06:00,8.00
EMP-1043,2027-10-31,22:00,06:00,-16.00
EMP-2210,2027-11-02,22:00,06:00,-16.00
Export service log: WARN duration_calc fallback=naive_local tz=Europe/London shift_id=sh_99812
Browser: Chrome 131, Windows 11. Region: EU-West.

## Output
### Title
Timesheet export – negative hours for overnight shifts when exporting CSV

### Severity suggestion
**Sev 2**: one customer's payroll is blocked with a hard deadline (Wed 10 Nov 17:00 GMT) for 60 staff; possibly affects any customer with overnight shifts.

### Summary
The timesheet CSV export shows -16.00 hours instead of 8.00 for shifts that cross midnight, for shifts dated 31 Oct 2027 onward. The app's shift view shows the correct 8 hours. Reported by Calder Care Homes on 8 Nov; their payroll provider rejected the file.

### Steps to reproduce
1. In workspace ws_7f3a91c2, go to Reports > Timesheets > Export CSV.
2. Select period 25 Oct–7 Nov 2027 and export.
3. Find a 22:00–06:00 shift dated 31 Oct or later (e.g. EMP-1043, 31 Oct).

**Expected:** 8.00 hours. **Actual:** -16.00 hours. Shifts on or before 30 Oct export correctly. Reproduced by Tier 2 in the customer's workspace.

### Environment
- Workspace: ws_7f3a91c2, Business plan, region EU-West
- Time zone: Europe/London
- Browser: Chrome 131, Windows 11 (also reproduced by Tier 1, browser not recorded)
- Export job: exp_20271108_0915_4472, 8 Nov 2027 09:15 GMT

### Evidence
```
EMP-1043,2027-10-30,22:00,06:00,8.00
EMP-1043,2027-10-31,22:00,06:00,-16.00
EMP-2210,2027-11-02,22:00,06:00,-16.00
WARN duration_calc fallback=naive_local tz=Europe/London shift_id=sh_99812
```

### Already tried
- Tier 1 cleared cache and re-exported: same result.
- Tier 2 reproduced in the customer's workspace; shift view shows correct hours.

### Impact and workaround
- 60 night-shift staff across Brookfield and Elm House; 312 staff in total on the account (£28k ARR).
- Payroll file due Wed 10 Nov 17:00 GMT, or staff are paid late.
- Workaround offered: none yet. Possible manual workaround: customer edits the affected rows to 8.00 before submitting; needs engineering to confirm the correct values.

### Open questions / missing info
- The `fallback=naive_local` warning and the 31 Oct start (UK clocks went back that day) suggest the duration calculation now ignores the rollover past midnight (hypothesis): -16 = 06:00 − 22:00 without adding 24 hours. Can engineering confirm?
- Are other workspaces with overnight shifts affected? Can engineering query exports with negative durations since 31 Oct?
- Was there an export service deploy around 31 Oct?
- Does the PDF export or the payroll integration use the same calculation?

### Customer commitment
Told on 8 Nov at 11:15 that we're escalating to engineering. **Promised an update by 15:00 GMT today (8 Nov).**
