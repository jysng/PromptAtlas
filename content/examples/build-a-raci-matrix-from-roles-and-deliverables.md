## Input: deliverables
Website relaunch for a regional credit union (Brightwater Community Credit Union):
1. Sitemap and information architecture
2. Visual design and page templates
3. Content rewrite for 120 pages
4. Compliance review of rates, disclosures and product pages
5. CMS build and content migration
6. Accessibility testing
7. Go-live decision
8. Post-launch analytics dashboard

## Input: team_roles
- Marketing Director: owns the brand and the website budget, signs off major launches
- Digital Product Manager: runs the project day to day, owns scope and timeline
- UX Designer: IA, wireframes, visual design
- Content Lead: writes and edits copy, manages the content inventory
- Compliance Officer: must approve anything mentioning rates, fees or regulated products
- Web Developer (agency): builds templates and migrates content in the CMS
- IT Security Manager: approves hosting, plugins and anything touching member login

## Input: decision_context
Last redesign stalled because compliance saw product pages two days before launch and sent back 40 changes. Marketing Director and Digital PM both think they own the launch date. Nobody really owned accessibility last time; the agency assumed we were testing, we assumed they were. Member login is on a separate system but is linked from every page.

## Output
### 1. RACI matrix

| Deliverable | Marketing Director | Digital Product Manager | UX Designer | Content Lead | Compliance Officer | Web Developer (agency) | IT Security Manager |
|---|---|---|---|---|---|---|---|
| Sitemap and IA | I | A | R | C | | I | |
| Visual design and templates | C | A | R | I | | C | |
| Content rewrite (120 pages) | I | A | | R | C | | |
| Compliance review | I | C | | R | A | | |
| CMS build and migration | | A | C | C | | R | C |
| Accessibility testing | | A? | C | C | | R? | |
| Go-live decision | A | R | I | I | C | C | C |
| Post-launch analytics dashboard | I | A/R? | | I | | C | |

### 2. Health check

| Issue | Deliverable or role | Why it matters | Suggested fix |
|---|---|---|---|
| Two people believed they owned the launch | Go-live decision | Disputed ownership stalls decisions at the worst moment | Marketing Director is A (owns budget and signs off launches); Digital PM is R for readiness and recommends the date |
| Compliance saw content too late last time | Compliance review, content rewrite | 40 late changes stalled the last launch | Compliance is C on the content rewrite from the first draft, not only A at the end; review in batches of 20 pages |
| No clear owner for testing | Accessibility testing | Each side assumed the other was testing | Agency is R? and Digital PM is A?; write testing into the agency's statement of work. No QA or test role is listed, which is a gap |
| Missing role | Analytics dashboard | No analytics role is listed, so the PM is proposed as A/R by default | Confirm whether the agency or an internal analyst should be R |
| Heavy load | Digital Product Manager | A on 6 of 8 rows and R on 2 | Acceptable for a PM-led project, but delegate approvals for sitemap and templates to the UX Designer if reviews back up |
| Member login dependency | IT Security Manager | Login is linked from every page but security only appears on build and go-live | Keep C on the build so login links and any new plugins are reviewed before go-live |

### 3. Decision rights summary
- **Scope:** Digital Product Manager, consulting the Marketing Director on changes that affect budget or brand.
- **Budget:** Marketing Director.
- **Timeline and launch date:** Marketing Director decides go-live, on the Digital PM's readiness recommendation.
- **Regulated content:** Compliance Officer has the final say and can block publication of any page with rates, fees or product terms.
- **Quality and accessibility:** Digital Product Manager, with the agency responsible for testing.
- **Security:** IT Security Manager approves hosting, plugins and anything affecting member login.

### 4. Confirmation message
> Hi all, attached is the RACI for the website relaunch. Two changes from last time: Compliance will review content from the first draft, and the Marketing Director owns the go-live decision, with the Digital PM recommending the date. Cells marked "?" are proposals, mainly accessibility testing and the analytics dashboard. Please review your column and reply with any changes by Friday 15 January. If I don't hear back, I'll treat it as agreed and share the final version at Monday's stand-up.
