## Input: ticket_thread
[3 Mar 08:47] Studio owner (Lotus Lane Yoga): Since Monday a bunch of our members can't book classes with their class packs. The app says "You don't have enough credits" even though they have 6 or 8 classes left. Some gave up and paid the £14 drop-in price instead and now they're angry with US. We've got a full Saturday timetable and I'm turning people away at the desk.
[3 Mar 09:30] Agent: Sorry to hear this. Which members, and do new class packs work?
[3 Mar 10:02] Studio owner: Packs bought this week work fine. It's people with older packs. I've attached screenshots from three members.

## Input: customer_impact
Lotus Lane Yoga, Studio plan, 640 members, around 90 members holding class packs bought before 1 March. At least 11 members have paid drop-in fees instead. Saturday 6 March is their busiest day.

## Input: product_context
Studiocue: booking and payments software for yoga and pilates studios. Members book through the Studiocue app (iOS and Android) or the studio's booking page. Class packs were moved to a new billing system on 1 March 2027.

## Input: brand_voice
Calm, warm and plain-spoken. We own our mistakes. First names, short sentences, no exclamation marks.

## Output
*Engineering's resolution note: the pack-balance check used old pack IDs for packs bought before the 1 March billing migration, so it returned a zero balance. Fixed server-side on 4 March at 18:20 GMT; no app update needed. Members who paid a drop-in fee instead because of the error were refunded automatically on 5 March; refunds take 3–5 working days to reach their card.*

### 1. Resolution reply
Hi Imogen,

Good news: members with older class packs can book again. We fixed the problem on 4 March at 18:20, so your Saturday classes can be booked as normal.

What went wrong: when we moved class packs to a new billing system on 1 March, packs bought before that date were read as empty. That was our mistake, not anything your members did.

There's nothing you or your members need to do, and no app update is needed. Members who paid the £14 drop-in fee because of the error were refunded automatically on 5 March. It can take 3–5 working days to show on their card.

I'm sorry this landed on your front desk during a busy week. If any member still can't book with a pack, reply here and I'll look at it straight away.

Ravi, Studiocue Support

(144 words)

### 2. Macro for other affected customers
Hi [name],

Thanks for your patience with [ticket detail]. Members with class packs bought before 1 March were wrongly told they didn't have enough credits. That was caused by our billing migration, and we fixed it on 4 March at 18:20 GMT.

Members can book with their packs again; no app update is needed. Anyone who paid a drop-in fee because of the error was refunded automatically on 5 March, and it can take 3–5 working days to reach their card.

Sorry for the trouble this caused you and your members. If anyone still sees the message, just reply and we'll check it.

(103 words)

### 3. Help center snippet
**If you saw "You don't have enough credits" with a class pack (1–4 March 2027)**
1. Open the Studiocue app or your studio's booking page and book as usual. Packs bought before 1 March now work again.
2. You don't need to update the app.
3. If you paid a drop-in fee because of this error, you don't need to ask for a refund. It was sent to your card on 5 March.
4. Allow 3–5 working days for the refund to appear.
5. If you still see the message, contact your studio and they'll get in touch with us.

### 4. Internal log
- **Root cause (per engineering):** pack-balance check used legacy pack IDs for packs bought before the 1 March 2027 billing migration and returned a zero balance.
- **Fix:** server-side, deployed 4 March 2027, 18:20 GMT. No client release.
- **Refunds:** automatic drop-in refunds issued 5 March for affected members, including Lotus Lane Yoga (at least 11 members).
- **Bulk update:** all tickets tagged "class pack credits" or containing "You don't have enough credits" opened from 1 March. Send the macro and set to solved, pending reply.
- **Follow-up:** check with Lotus Lane Yoga on 8 March that Saturday bookings went through without errors.
