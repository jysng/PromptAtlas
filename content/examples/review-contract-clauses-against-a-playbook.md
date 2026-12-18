## Input: contract_text
MASTER SUBSCRIPTION AGREEMENT — Quillstone Software, Inc. ("Provider")
3.2 Fees are invoiced annually in advance and due within 15 days of invoice. Provider may increase fees on renewal by up to 12%.
5.1 Customer grants Provider a perpetual, irrevocable license to use Customer Data in aggregated or de-identified form to improve the Services.
7.1 EXCEPT FOR CUSTOMER'S PAYMENT OBLIGATIONS, EACH PARTY'S TOTAL LIABILITY SHALL NOT EXCEED THE FEES PAID IN THE THREE (3) MONTHS PRECEDING THE CLAIM.
8.1 Provider will defend Customer against third-party claims that the Services infringe a U.S. patent.
9.1 This Agreement renews automatically for successive 12-month terms unless either party gives notice of non-renewal at least 90 days before the end of the then-current term.
9.3 Customer may terminate for Provider's material breach not cured within 60 days of notice.
11.2 Provider may assign this Agreement without consent. Customer may not assign without Provider's prior written consent.
12.1 Governed by the laws of the State of Nevada.
13.4 Customer agrees that Provider may list Customer's name and logo as a customer in marketing materials.

## Input: negotiation_playbook
Liability cap: standard 12 months' fees; fallback 6 months; walk away below 6 months. Carve-outs required for data breach and confidentiality (super-cap 2x fees acceptable).
Indemnity: vendor IP indemnity covering all IP (patent, copyright, trade secret) worldwide. Fallback: patent and copyright in US, EU and UK.
Data use: no vendor use of our data except to provide the service. Fallback: aggregated, de-identified usage statistics only, with no third-party sharing.
Payment terms: net 45; fallback net 30.
Price increases on renewal: capped at 5%; fallback CPI + 2%.
Auto-renewal: OK if notice period is 30 days or less; fallback 60 days.
Termination: cure period 30 days.
Assignment: mutual; either party may assign in a merger without consent.
Governing law: Delaware or New York.
Data protection: DPA required where personal data is processed, including security standards and breach notification within 72 hours.

## Input: our_role_and_deal_context
We are the customer, Brightwater Outdoor Co. (retailer), buying Quillstone's inventory forecasting SaaS. 3-year expected relationship, ~$96,000/year. Service will process store-level sales data and loyalty program member IDs (pseudonymous) for demand forecasting.

## Output
First-pass review for internal use. Not legal advice; high-risk items require review by qualified counsel.

### Risk summary
**High: 3 · Medium: 6 · Low: 1** (the third High is the missing DPA)
1. Liability cap of 3 months' fees (~$24,000) is below the 6-month walk-away point, with no data breach carve-out.
2. Perpetual, irrevocable data license (5.1) goes beyond the playbook fallback.
3. No data protection terms or DPA, although loyalty member IDs will be processed.

### Clause review table

| # | Topic | Contract section and quoted text | Playbook position | Deviation | Risk | Suggested fallback or redline |
|---|---|---|---|---|---|---|
| 1 | Liability cap | 7.1 "fees paid in the three (3) months preceding the claim" | 12 months; walk away below 6; breach and confidentiality carve-outs | 3 months, no carve-outs | High | "…shall not exceed the fees paid or payable in the twelve (12) months preceding the claim, except that for breaches of Section [Confidentiality] or [Data Protection], the cap shall be two times (2x) such fees." |
| 2 | Data use | 5.1 "perpetual, irrevocable license to use Customer Data in aggregated or de-identified form to improve the Services" | Service delivery only; fallback aggregated usage statistics, no sharing | Perpetual license to Customer Data itself, not just usage stats; sharing not restricted | High | "Provider may use aggregated, de-identified usage statistics solely to improve the Services and shall not disclose such data to any third party or attempt re-identification." |
| 3 | IP indemnity | 8.1 "infringe a U.S. patent" | All IP worldwide; fallback patent and copyright in US, EU, UK | Patent only, US only | Medium | "…infringe or misappropriate any patent, copyright or trade secret in the United States, European Union or United Kingdom." |
| 4 | Payment terms | 3.2 "due within 15 days of invoice" | Net 45; fallback net 30 | 15 days | Medium | "due within forty-five (45) days of receipt of a valid invoice" |
| 5 | Renewal price increase | 3.2 "increase fees on renewal by up to 12%" | Cap 5%; fallback CPI + 2% | 12% | Medium | "by no more than five percent (5%) over the prior term's fees" |
| 6 | Auto-renewal | 9.1 "at least 90 days before the end of the then-current term" | 30 days or less; fallback 60 | 90 days | Medium | Replace "90" with "thirty (30)" |
| 7 | Termination | 9.3 "not cured within 60 days of notice" | 30-day cure | 60 days | Low | Replace "60" with "thirty (30)" |
| 8 | Assignment | 11.2 "Provider may assign this Agreement without consent. Customer may not assign…" | Mutual; merger exception for both | One-sided | Medium | "Neither party may assign without the other's consent, except to a successor in a merger, acquisition or sale of substantially all assets." |
| 9 | Governing law | 12.1 "laws of the State of Nevada" | Delaware or New York | Nevada | Medium | "governed by the laws of the State of New York" |

### Missing clauses
- **Data protection / DPA:** not found. The service will process loyalty member IDs, which may be personal data under applicable law (interpretation). The playbook requires a DPA with security standards and 72-hour breach notification. **High.**

### Unusual terms
- **13.4 Publicity:** "Provider may list Customer's name and logo as a customer in marketing materials." Not in the playbook. Suggest: "…only with Customer's prior written consent."
- **7.1 payment exception:** "EXCEPT FOR CUSTOMER'S PAYMENT OBLIGATIONS" means our payment liability is uncapped while the vendor's is capped. Usually acceptable, but note the asymmetry.

### Counsel review required
1. **Liability cap (7.1):** Is 3 months a walk-away, or can we accept 6 months with the breach super-cap given ~$96,000/year in fees?
2. **Data license (5.1):** Do "aggregated or de-identified" loyalty data and perpetual rights create re-identification or onward-transfer risk for our customer data?
3. **Missing DPA:** Do the member IDs require a DPA under the privacy laws that apply to our loyalty program? Local law may change this analysis.
4. **Nevada law (12.1):** Does Nevada law affect how the cap or indemnity will be enforced compared with New York (interpretation)?
