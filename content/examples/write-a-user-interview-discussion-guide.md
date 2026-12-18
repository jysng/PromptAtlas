## Input: research_objectives
1. Understand how small landlords currently track rent payments and chase late ones, so we can decide whether a late-rent reminder feature belongs in v2.
2. Find out what goes wrong at tenant move-out (deposits, inspections) and how much time it takes.
3. Learn which tools they already pay for, to inform whether we integrate or replace.

## Input: participant_profile
Independent landlords in the UK with 2-10 rental units, managing themselves (no letting agent), at least one tenancy change in the last 12 months

## Input: session_length
45 minutes

## Input: product_context
Keyhold, an early-stage mobile app for self-managing landlords. v1 lets landlords store tenancy documents and log maintenance requests. No payments features yet.

## Output
### 1. Objectives map

| Objective | Question block(s) that cover it | What a useful answer looks like |
|---|---|---|
| 1. Rent tracking and late payments | Block A | A step-by-step account of the last late payment: how they noticed, what they did, how long it took |
| 2. Move-out problems | Block B | A specific recent move-out with the steps, the people involved, disputes and hours spent |
| 3. Tools already paid for | Block C, artefact walkthrough | Named tools, costs, what each is used for, and what they work around |

### 2. Screener

| Criterion | Type | Screener question |
|---|---|---|
| Owns 2-10 rental units in the UK | Must have | "How many rental units do you currently own in the UK?" |
| Manages lets personally | Must have | "Who handles day-to-day tenant contact for your properties?" (exclude if a letting agent) |
| A tenancy ended or started in the last 12 months | Must have | "When did a tenant last move in or out of one of your properties?" |
| Has had at least one late rent payment | Must have | "In the past year, has rent ever arrived after the due date?" |
| Works in property software or lettings | Must not have | "Do you or anyone in your household work for a letting agency or property software company?" |
| Current Keyhold user | Must not have | "Which apps, if any, do you use to manage your rentals?" (exclude Keyhold) |

### 3. Guide (45 minutes)

**Intro and consent (3 min)**
> "Thanks for joining. I'm [name], and I'm researching how landlords manage their properties day to day. There are no right or wrong answers, and I didn't design anything we'll talk about, so please be candid. The session takes about 45 minutes. With your permission, I'd like to record it so I can focus on listening; only our research team will see it, and you can stop at any time. Is it OK to start recording?"

**Warm-up (4 min)**
1. Tell me about your properties: how many, where, and how long you've been letting them.
2. Walk me through a typical month of being a landlord.

**Block A: Rent and late payments (12 min)** (Objective 1)
1. Tell me about the last time rent arrived late. How did you first notice?
   - Probes: What did you do next? How long until it was resolved?
2. Walk me through how you check each month that everyone has paid.
   - Probes: Where do you look? What happens if you forget?
3. (if time) How did you decide how and when to contact the tenant?
   - Probes: What did you say? How did the tenant respond?
- *Listen for:* manual checking (bank app, spreadsheet), awkwardness in chasing, how many days pass before they act.

**Block B: Move-out (12 min)** (Objective 2)
1. Tell me about the most recent time a tenant moved out, from the notice to the deposit being returned.
   - Probes: What took longest? Who else was involved?
2. Describe the end-of-tenancy inspection. What did you record, and how?
   - Probes: Where are those records now? Did you need them later?
3. What happened with the deposit?
   - Probes: Was anything disputed? How was it settled?
- *Listen for:* missing photos or check-in reports, deposit scheme friction, total hours spent.

**Block C: Current tools (6 min)** (Objective 3)
1. Which tools or services do you pay for to run your lets?
   - Probes: What does each one cost? When did you last consider cancelling one?
2. Tell me about a time a tool let you down.
   - Probes: What did you do instead? Is that workaround still in place?
- *Listen for:* tools they rely on vs tolerate; whether payment tracking already lives in their bank or an accounting tool.

**Artefact walkthrough (5 min)** (Objective 3)
- "Could you share your screen and show me how you'd check this month's rent?" Note every app and step.

**Wrap-up (3 min)**
1. What's the most frustrating part of being a landlord that we haven't covered?
2. Is there anything I should have asked?
- Thank them and explain the incentive.

*Timings: 3 + 4 + 12 + 12 + 6 + 5 + 3 = 45 minutes.*

### 4. Questions to avoid

| Avoid | Why | Ask instead |
|---|---|---|
| "Would you use an app that reminds tenants when rent is late?" | Hypothetical; invites polite yes | "Tell me about the last time you had to remind a tenant about rent." |
| "Isn't chasing late rent really stressful?" | Leading | "How did you feel the last time you chased a payment?" |
| "Do you use spreadsheets or an app to track rent and deposits?" | Yes/no and double-barrelled | "Walk me through how you keep track of rent each month." |

### 5. Debrief template

| Participant | Key quotes | Behaviours observed | Pain points | Surprises | Objective(s) informed |
|---|---|---|---|---|---|
| P1 | | | | | |
| P2 | | | | | |

**Questions for the team:** Do we plan to handle money movement, or only reminders? Is Keyhold's v1 maintenance log relevant to move-out inspections? Answers will change what we probe in Block B.
