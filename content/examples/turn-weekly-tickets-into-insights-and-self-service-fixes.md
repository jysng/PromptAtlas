## Input: ticket_export
Help desk export, 15–21 Mar 2027, 286 tickets. Fields: ID, date, tags, subject, excerpt, priority, CSAT, handle time. Median handle time 9 min.
Tag counts: bank-feed 61, email 52, invoices 71, vat 39, account 34, other 29
Sample excerpts:
#20114 | bank-feed | "Brightwater feed disconnected again" | "Third time this month I've had to reconnect my bank. Why does it keep dropping?"
#20131 | email | "Client never got invoice" | "My client says nothing arrived. Found it in their spam folder."
#20152 | vat | "VAT number rejected" | "It says my VAT number is invalid but it's exactly what's on my certificate: GB 123 4567 89"
#20178 | invoices | "Logo" | "How do I put my logo on invoices?"
#20190 | invoices | "Recurring invoice sent early" | "My monthly invoice went out on the 28th instead of the 31st."
(Full export: 286 rows; bank-feed tickets mention Brightwater Bank in 49 of 61.)

## Input: previous_week_summary
8–14 Mar: 251 tickets. Bank feed disconnects 22, invoice emails not received 41, VAT number rejected 6, logo how-to 33, recurring invoice date 19. Median first response 1h 40m, CSAT 91%.

## Input: product_name
Gearloop (invoicing and bookkeeping app for UK freelancers)

## Output
*Earlier steps clustered the 286 tickets into drivers: bank feed disconnects (58), invoice emails not received (47), VAT number rejected (39), logo how-to (31) and recurring invoice dates (24). The help article went to the logo how-to, the biggest driver that customers can fully fix themselves.*

### Product feedback brief: week of 15–21 March

**1. Top 3 product-fixable drivers**

**Bank feed keeps disconnecting**
- Problem: customers have to reconnect their bank feed again and again, so transactions stop importing.
- Volume: 58 tickets this week, up from 22. 49 of the 61 bank-feed tagged tickets mention Brightwater Bank.
- Quote: "Third time this month I've had to reconnect my bank. Why does it keep dropping?"
- Support cost: 58 × 9 min = 522 min (8.7 hours).

**Clients don't receive invoice emails**
- Problem: invoices sent from Gearloop land in clients' spam, so freelancers get paid late.
- Volume: 47 tickets, up from 41.
- Quote: "My client says nothing arrived. Found it in their spam folder."
- Support cost: 47 × 9 min = 423 min (7.1 hours).

**Valid VAT numbers rejected**
- Problem: the VAT field rejects numbers typed with spaces, exactly as printed on the certificate.
- Volume: 39 tickets, up from 6.
- Quote: "It says my VAT number is invalid but it's exactly what's on my certificate."
- Support cost: 39 × 9 min = 351 min (5.9 hours).

**2. Suggested fixes**
- Bank feed: check whether Brightwater connections are expiring early and warn customers before a feed drops (suggestion); add a one-tap reconnect banner (suggestion).
- Invoice emails: review sending domain authentication for invoice emails (suggestion); show "sent" and "opened" status so freelancers know to follow up (suggestion).
- VAT field: strip spaces and accept the "GB" prefix before validating (suggestion).

**3. What support is already doing**
We published an article and macro for the logo how-to (31 tickets). For these three drivers, support can only work around the problem: reconnect feeds, suggest clients check spam, and tell customers to remove spaces. None of that stops the next ticket.

**4. Ask**
Prioritise the VAT field fix for the next release: it's likely the smallest change, and volume jumped from 6 to 39 in a week. Please also assign an owner to investigate the Brightwater disconnects by Friday 2 April.
