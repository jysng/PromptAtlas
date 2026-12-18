## Input: pr_description
TT-482: Add CSV export of time entries for a team

Adds GET /teams/:teamId/time-entries/export?from=YYYY-MM-DD&to=YYYY-MM-DD which returns a CSV of all time entries for the team in the date range. Team admins asked for this so they can do payroll in a spreadsheet. Added a test.

## Input: team_checklist
1. Every new endpoint checks authorisation with requireTeamRole(), not just authentication.
2. SQL only through the knex query builder or parameterised raw queries; never string concatenation.
3. New behaviour has tests, including at least one failure case.
4. Money stays in integer cents until display.
5. Use the request logger (req.log), never console.log.
6. User-facing features ship behind a feature flag.

## Input: diff
diff --git a/src/routes/timeEntries.ts b/src/routes/timeEntries.ts
@@ -88,6 +88,32 @@ router.get('/teams/:teamId/time-entries', requireTeamRole('member'), list);
+router.get('/teams/:teamId/time-entries/export', requireAuth, async (req, res) => {
+  const { teamId } = req.params;
+  const { from, to } = req.query;
+  console.log('export', teamId, from, to);
+  const rows = await db.raw(
+    `SELECT u.name, p.name AS project, e.started_at, e.minutes, e.rate_cents
+     FROM time_entries e
+     JOIN users u ON u.id = e.user_id
+     JOIN projects p ON p.id = e.project_id
+     WHERE e.team_id = ? AND e.started_at BETWEEN '${from}' AND '${to}'`,
+    [teamId]
+  );
+  const header = 'name,project,date,hours,amount\n';
+  const body = rows.rows.map((r) =>
+    [r.name, r.project, r.started_at.toISOString().slice(0, 10),
+     (r.minutes / 60).toFixed(2),
+     ((r.minutes / 60) * (r.rate_cents / 100)).toFixed(2)].join(',')
+  ).join('\n');
+  res.setHeader('Content-Type', 'text/csv');
+  res.send(header + body);
+});
diff --git a/src/billing/rates.ts b/src/billing/rates.ts
@@ -12,7 +12,7 @@ export function amountCents(minutes: number, rateCents: number): number {
-  return Math.round((minutes * rateCents) / 60);
+  return Math.floor((minutes * rateCents) / 60);
 }
diff --git a/test/routes/timeEntries.test.ts b/test/routes/timeEntries.test.ts
@@ -140,0 +141,14 @@
+it('exports time entries as csv', async () => {
+  const res = await request(app)
+    .get(`/teams/${team.id}/time-entries/export?from=2026-11-01&to=2026-11-30`)
+    .set(authHeader(admin));
+  expect(res.status).toBe(200);
+  expect(res.text).toContain('name,project,date,hours,amount');
+});

## Output
### 1. Verdict
**Request changes.** The endpoint lets any logged-in user export any team's pay data and builds SQL from query-string input; both need fixing before merge.

### 2. Does it do what it says?
- Yes, it returns a CSV of the team's entries for the date range, as described.
- **Not mentioned:** `rates.ts` changes billing rounding from `Math.round` to `Math.floor`. That affects every invoice, not just the export, and should be its own PR with its own ticket.
- `BETWEEN` on a timestamp with a bare date excludes most of the `to` day: an entry at 2026-11-30 09:00 is after `'2026-11-30'` (midnight), so it is left out of a November export.

### 3. Review comments

| Severity | File:line | Comment | Checklist item |
|---|---|---|---|
| Blocker | timeEntries.ts:88 | `requireAuth` only checks login, so a member of team A can call this with team B's ID and download B's names and pay rates. Please use `requireTeamRole('admin')` like the other team routes. | 1 |
| Blocker | timeEntries.ts:97 | `from` and `to` are interpolated into the SQL string, so a crafted `from` value can change the query. Bind them: `WHERE e.team_id = ? AND e.started_at >= ? AND e.started_at < ?` with `[teamId, from, nextDay(to)]`, and validate both as `YYYY-MM-DD` first, returning 400 otherwise. | 2 |
| Blocker | rates.ts:13 | Switching to `Math.floor` silently lowers invoice amounts by up to a cent per entry and isn't in the description. Please revert here and raise it separately with billing. | General |
| Should fix | timeEntries.ts:97 | `BETWEEN '${from}' AND '${to}'` drops entries after midnight on the `to` date. Using `< to + 1 day` (above) fixes it; please add a test with an entry at 23:30 on the last day. | General |
| Should fix | timeEntries.ts:104 | The amount is computed in floating point dollars. Use the existing `amountCents(r.minutes, r.rate_cents)` and format at the end: `(amountCents(...) / 100).toFixed(2)`. This also keeps the export matching invoices. | 4 |
| Should fix | timeEntries.ts:102 | Names or project names containing commas, quotes or newlines (for example "Smith, Jo") will break columns. Please quote fields, or use the CSV writer we already depend on if there is one. Values starting with `=`, `+`, `-` or `@` should be prefixed with `'` so spreadsheets don't run them as formulas. | General |
| Should fix | timeEntries.test.ts:141 | Only the happy path is tested. Please add: a member of another team gets 403, an invalid `from` gets 400, and the last-day entry is included. | 3 |
| Should fix | timeEntries.ts:91 | Swap `console.log` for `req.log.info({ teamId, from, to }, 'time entry export')`. | 5 |
| Should fix | timeEntries.ts:88 | This is user-facing, so it needs a flag, for example `if (!flags.enabled('time-export', teamId)) return res.sendStatus(404);`. | 6 |
| Nit | timeEntries.ts:106 | Adding `Content-Disposition: attachment; filename="time-entries-<from>-<to>.csv"` will make browsers download it with a useful name. | General |

### 4. Checklist coverage

| # | Item | Result |
|---|---|---|
| 1 | Authorisation with `requireTeamRole()` | Fail |
| 2 | Parameterised SQL only | Fail |
| 3 | Tests including a failure case | Fail |
| 4 | Money in integer cents until display | Fail |
| 5 | `req.log`, not `console.log` | Fail |
| 6 | Feature flag for user-facing features | Fail |

### 5. Questions for the author
1. Should team members be able to export their own entries, or is this admin-only? That decides the role in `requireTeamRole`.
2. Verify: how large can a team's month get? `db.raw` loads every row into memory. If a busy team can reach tens of thousands of rows, consider streaming the response.
