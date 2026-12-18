## Input: lead_segment
Facilities and maintenance managers at mid-size manufacturing plants (200–1,500 employees). Pain: unplanned equipment downtime, maintenance tracked in spreadsheets and whiteboards, technicians spending time hunting for parts and history.

## Input: entry_trigger
Downloaded the guide "The Maintenance Manager's Guide to Cutting Unplanned Downtime"

## Input: product_and_value
Wrenchbook: a mobile-first maintenance management system (CMMS). Technicians log work orders on their phones, preventive maintenance is scheduled automatically, and every asset has its full repair history and parts list one scan away. 14-day free trial, no credit card.

## Input: content_assets
- Guide: "The Maintenance Manager's Guide to Cutting Unplanned Downtime" (PDF, the entry asset)
- Template: Preventive maintenance schedule spreadsheet (XLSX)
- Webinar recording: "From whiteboard to work orders in 30 days" (40 min)
- Product tour video (3 min)
- Trial signup page

## Input: sequence_goal
Start a 14-day free trial

## Output
### Sequence map

| # | Send day | Job of this email | CTA | Exit condition |
|---|---|---|---|---|
| 1 | 0 | Deliver the guide and point to the most useful section | Open the guide | Starts trial |
| 2 | 3 | Give a practical tool they can use today | Download the PM schedule template | Starts trial |
| 3 | 7 | Show what moving off whiteboards looks like | Watch the webinar recording | Starts trial |
| 4 | 11 | Show the product in 3 minutes | Watch the product tour | Starts trial |
| 5 | 16 | Make the trial ask, removing risk | Start the 14-day trial | Starts trial or sequence ends |

---

### Email 1 (day 0)
**Subject:** Your downtime guide is here (27) · *Alt:* The guide you asked for (23)
**Preview:** Start with section 2. It's the part most managers act on first. (63)

Hi [First name],

Here's the guide you downloaded: The Maintenance Manager's Guide to Cutting Unplanned Downtime.

If you only have ten minutes, start with section 2. It covers how to find the handful of assets that cause most of your unplanned stops.

You don't need new software to use it. A spreadsheet and an honest look at last quarter's breakdowns are enough to start.

If anything in it doesn't match how your plant works, reply and tell me. I read every reply.

[Name], Customer Success, Wrenchbook

**CTA:** Open the guide → PDF guide

### Email 2 (day 3)
**Subject:** A PM schedule you can use Monday (32) · *Alt:* Stop scheduling PM from memory (30)
**Preview:** A ready-made preventive maintenance template, free to copy. (59)

Hi [First name],

Preventive maintenance often lives in someone's head or on a whiteboard. That works until that person is on vacation.

We built a simple preventive maintenance schedule template. List your assets, set the interval, and it shows what's due this week and what's overdue.

It's a spreadsheet, so you can use it today with no sign-up. Start with your ten most critical assets rather than everything at once.

[Name], Customer Success, Wrenchbook

**CTA:** Download the template → PM schedule (XLSX)

### Email 3 (day 7)
**Subject:** From whiteboard to work orders (30) · *Alt:* What 30 days off paper looks like (33)
**Preview:** A 40-minute recording on switching your team off whiteboards. (61)

Hi [First name],

The hardest part of moving off whiteboards usually isn't the software. It's getting technicians to log work on the floor.

Our webinar recording, "From whiteboard to work orders in 30 days", walks through a realistic first month: what to set up first, how to get techs on board, and what to leave until later.

It's 40 minutes. The section on technician adoption is a good place to start if time is short.

[Name], Customer Success, Wrenchbook

**CTA:** Watch the recording → Webinar

### Email 4 (day 11)
**Subject:** See a work order in 3 minutes (29) · *Alt:* What your techs would see (25)
**Preview:** Scan an asset, see its history, close the job. That's the tour. (63)

Hi [First name],

Here's what changes for a technician with Wrenchbook: they scan a machine with their phone and see its full repair history and parts list. They log the fix right there, and preventive maintenance is scheduled for them.

No more walking back to the office to check what was done last time, or which part number to order.

The product tour shows that flow from start to finish in 3 minutes.

[Name], Customer Success, Wrenchbook

**CTA:** Watch the tour → Product tour video

### Email 5 (day 16)
**Subject:** Try it with your own equipment (30) · *Alt:* 14 days, no credit card (23)
**Preview:** Add a few assets and see if your techs would use it. (52)

Hi [First name],

If you've been thinking about moving maintenance off spreadsheets, the easiest test is to try it with a few of your own assets.

The trial lasts 14 days and doesn't need a credit card. Add five machines, invite one technician, and see if they'd use it on the floor. If not, you've lost nothing, and you can keep using the template and guide.

[Name], Customer Success, Wrenchbook

**CTA:** Start your 14-day trial → Trial signup page

---

### Branching suggestions
- **Clicked email 3 or 4 but no trial:** send a short note offering [asset needed: 15-minute setup call booking page], framed as help setting up the trial.
- **Didn't open twice in a row:** pause for 14 days, then resend email 2 with the alternative subject line.
- **Downloaded the template:** follow up with [asset needed: guide on moving a PM spreadsheet into a CMMS].

### Metrics to watch (set your own baseline)
- Open rate: 35–45% for email 1, 25–35% for later emails.
- Click rate: 3–6% per email.
- Trial start rate from the full sequence: 2–4% of entrants.
