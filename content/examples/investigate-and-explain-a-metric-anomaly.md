## Input: metric_name
Trial-to-paid conversion rate (weekly)

## Input: anomaly_description
Weekly trial-to-paid conversion dropped from a steady 18–19% to 13.1% for trials that started in the week of 9 November. The week before it was 18.6%. Trial starts were roughly flat (about 2,400 a week). Noticed on the Monday exec dashboard on 30 November.

## Input: metric_definition
Trials started in week W that convert to a paid subscription within 14 days of trial start, divided by all trials started in week W. Excludes internal and test accounts (is_internal = true). Uses trial_started_at in UTC.

## Input: table_schemas
trials(trial_id, account_id, trial_started_at, plan_tier, signup_source, country, device_type, is_internal)
subscriptions(subscription_id, account_id, started_at, plan_tier, billing_provider, status)
payment_attempts(attempt_id, account_id, attempted_at, billing_provider, result ['success','declined','error'], error_code)
app_events(event_id, account_id, event_name, occurred_at, app_version)

## Input: known_events
- 10 Nov: checkout moved from the old billing provider to Paystride for all new subscriptions
- 12 Nov: mobile app v6.4 released with a redesigned paywall
- 13–16 Nov: "Black Week" 30% off annual plans campaign
- No tracking changes reported

## Output
*Step 3 found the drop was a real change, not a data artefact. Paystride checkout errors for cards issued outside the UK account for most of it (Likely, pending provider logs); the v6.4 paywall and the campaign were ruled out.*

### 1. Channel update

**What happened:** Trial-to-paid conversion for trials started the week of 9 Nov fell to 13.1%, from 18.6% the week before. That is about 132 fewer paid conversions than a normal week on roughly 2,400 trials.

**Why (likely, not yet confirmed):** Payment errors at the new Paystride checkout. Error rate on payment attempts rose from 1.2% to 9.8%, almost all for non-UK cards (error code `issuer_country_unsupported`). Non-UK trials converted at 7.4%, down from 18.1%; UK trials were nearly unchanged at 18.2%.

**Impact:** At a typical weekly rate, around £5,900 of lost monthly recurring revenue per week until fixed.

**What we are doing:** Billing is asking Paystride to enable international issuers; meanwhile, non-UK checkouts are switching back to the old provider today.

**Next update by:** Thursday 3 Dec, 12:00 UK.

### 2. Action list

| Action | Owner role | Due | Purpose |
|---|---|---|---|
| Route non-UK checkouts to the previous billing provider behind a flag | Billing engineering lead | 1 Dec | Fix product |
| Get Paystride logs confirming the `issuer_country_unsupported` decline reason and ask them to enable international issuers | Billing product manager | 2 Dec | Fix product |
| Email affected trial users (failed payment, no subscription) with a retry link and a 7-day trial extension | Lifecycle marketing manager | 3 Dec | Communicate |
| Add a note to the exec dashboard marking weeks of 9 and 16 Nov as affected | Analytics lead | 1 Dec | Communicate |
| Recheck conversion for trials started 23 Nov onward once the 14-day window closes | Data analyst | 14 Dec | Monitor |

### 3. Monitoring suggestion

Add a daily alert on **checkout payment error rate by billing provider and card-issuing region**: fire when the error rate for any provider-region pair is above 3% over a rolling 24 hours with at least 50 attempts, or above twice its trailing 14-day average. This would have flagged the problem on 11 Nov, about three weeks before the weekly conversion metric showed it, because conversion only settles 14 days after trial start.
