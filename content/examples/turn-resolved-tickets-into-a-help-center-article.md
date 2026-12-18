## Input: resolved_tickets
#4471. Customer: "New bookings stopped showing in my phone calendar since last week. The old ones are still there." Agent: "Your calendar connection was paused after you changed your email password. Go to Settings > Integrations > Calendar sync and click Reconnect, then sign in again." Customer: "That worked, thanks!"
#4489. Customer: "Bookings not syncing to calendar anymore??" Agent: "Settings > Integrations > Calendar sync shows 'Connection paused'. Please click Reconnect." Customer: "Fixed."
#4502. Customer (Hazel, Hazel's Hair Studio): "my staff can't see their appointments in their calendars" Agent: "In Calendar sync, the 'Send bookings to' dropdown is set to 'Personal'. Change it to the shared 'Salon' calendar and click Save. New bookings will appear within 5 minutes; older ones won't move automatically." Customer: "Ah, I see them now."
#4517. Customer: "Bookings show in Bookwell but not my calendar, I changed my password recently if that matters" Agent: "Yes, that pauses the connection. Click Reconnect under Settings > Integrations > Calendar sync." Resolved.
#4530. Customer: "Only some bookings appear in my calendar." Agent: "Your 'Send bookings to' is set to a calendar only you can see. Pick the right one and click Save. Older bookings need to be re-sent: open each booking and click Resend to calendar." Customer: "Done, all good."

## Input: product_name
Bookwell (online booking for salons and barbers)

## Input: audience_skill_level
Salon owners and front-desk staff; comfortable with phones, not technical

## Output
### 1. Pattern summary (internal)
- **Symptom:** bookings show in Bookwell but not in the customer's calendar.
- **Cause A: connection paused after a password change** (3 tickets: #4471, #4489, #4517). Fixed by Settings > Integrations > Calendar sync > Reconnect.
- **Cause B: wrong calendar selected in "Send bookings to"** (2 tickets: #4502, #4530). Fixed by choosing the right calendar and clicking Save; older bookings need Resend to calendar.

### 2. Help center article
**Why aren't my Bookwell bookings showing in my calendar?**

This is for anyone whose new bookings appear in Bookwell but not in their phone or computer calendar.

**Before you start:** you'll need the password for the email account your calendar uses.

**First, check your connection**
1. In Bookwell, go to **Settings**.
2. Tap **Integrations**.
3. Tap **Calendar sync**.
4. If you see **Connection paused**, go to "Fix a paused connection". If not, go to "Choose the right calendar".

**Fix a paused connection**

This usually happens after you change your email password.
1. On the Calendar sync page, tap **Reconnect**.
2. Sign in with your email and new password.
3. Make a test booking and check that it shows in your calendar.

**Choose the right calendar**

If your staff can't see bookings, or only some bookings show up, they may be going to the wrong calendar.
1. On the Calendar sync page, find **Send bookings to**.
2. Pick the calendar everyone uses, for example your shared salon calendar.
3. Tap **Save**.
4. New bookings will show in that calendar within 5 minutes.
5. Older bookings won't move by themselves. To send one, open the booking and tap **Resend to calendar**.

**Still not working?**
- Check you're looking at the same calendar you picked in **Send bookings to**.
- Wait 5 minutes after saving, then refresh your calendar app.

If bookings still don't show, contact support. Tell us which calendar you picked, when it stopped working, and the time of one booking that's missing.

**Search keywords:** bookings not in calendar, calendar not syncing, connection paused, appointments missing, staff can't see bookings, reconnect calendar

### 3. Agent macro
Hi [customer name],

Thanks for getting in touch. This usually has one of two simple fixes:

- If **Settings > Integrations > Calendar sync** shows **Connection paused**, tap **Reconnect** and sign in again. This often happens after a password change.
- If bookings are going to the wrong calendar, choose the right one under **Send bookings to** and tap **Save**. Older bookings can be sent with **Resend to calendar**.

Here's a step-by-step guide: [article link]

If it's still not working, just reply and we'll take a look.

### 4. Product feedback
Both causes could be prevented: email the account owner when the calendar connection pauses, and offer to resend existing bookings when "Send bookings to" is changed.
