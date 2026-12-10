# Proposed questions

Working draft. Each question in the combined program, with its proposed title and description. Filled in as the review goes, one part at a time. Descriptions are kept to one short line.

## Ramp constraints

| | |
|---|---|
| **First three questions** | Request name, Frequency and Amount always come first, in that order. Their titles can be changed and descriptions added. |
| **Frequency** | Requesters pick a **Frequency** (default "Does not repeat"; options include Daily) and a **Start date** and **End date**. The dates are required for a recurring frequency. |
| **Amount** | Requesters enter line items (**Description**, **Quantity**, **Rate**; **Amount** is calculated) in a chosen currency. For a recurring purchase the rate is per billing period: the line shows **Amount per day** (or per period), and Ramp shows the **Recurring amount** and a **Total** for the term. Test 2026-12-09: Daily, Dec 1, 2026 to Nov 30, 2027, $20 a day gave Total $7,280.00 (364 days) and Recurring amount $20.00 / day. |
| **Line item dates** | Each line item can have its own **Start & end dates**, separate from the request's (test 2026-12-09). [TBC: how Ramp counts a line whose start and end date are the same day] |
| **Sections** | Questions can be grouped into sections, each with its own conditions. A section can be shown only for certain answers, instead of setting a condition on every question in it. |
| **Other defaults** | Vendor and the message for approvers are suggestions: they can be moved, changed or deleted. |

## Part A. Decision summary: the first three

### 1. Request name

| | |
|---|---|
| **Today** | "REQUEST DETAILS – Give this request a name" (all three programs); Ramp's default is "Provide a name for your request" |
| **Proposed title** | Name this request |
| **Proposed description** | Vendor – item – term. E.g. Figma – 10 seats – annual renewal. |
| **In Ramp (2026-12-09)** | Title: "Title". Description: "Name this request. *Please use the format 'Vendor – what you're buying'. For example: "Figma – 10 Professional seats" or "AWS re:Invent 2027 – booth sponsorship".*" |
| **Suggested edit** | Title "Request name" instead of "Title", so approvers know what the field is. |
| **Why** | Approvers decide from the queue, where the name is often all they see. A set pattern puts the vendor and the purchase in the name every time, and makes requests easy to find later. |

### 2. Frequency

| | |
|---|---|
| **Today** | "REQUEST DETAILS – Is it one-time or recurring?" (GP, PS), "REQUEST DETAILS – Is this a one-time or recurring request?" (SW) |
| **Proposed title** | Is this a one-time purchase or recurring? |
| **Proposed description** | Recurring: billing frequency and contract start and end dates. One-time: date needed. |
| **In Ramp (2026-12-09)** | Title: "Frequency". Description: "Will this be one time or one-time or recurring?" |
| **Suggested edit** | Description: "One-time or recurring? If recurring, enter the contract start and end dates." Fixes the repeated "one time or one-time" and asks for the term. |
| **Why** | Approvers want to know whether this is a single charge or an ongoing commitment, and for how long. The start and end dates give the term, which a title alone doesn't ask for. |
| **To confirm** | [TBC: the full list of Frequency options] |

### 3. Amount

| | |
|---|---|
| **Today** | "SPEND – What is the spend amount?" (GP, PS), "SPEND DETAILS – What is the expected spend amount?" (SW); Ramp's default is "How much?" |
| **Proposed title** | What will this cost? |
| **Proposed description** | One line per item from the vendor's quote. Recurring: enter the price per billing period; Ramp totals the term. |
| **In Ramp (2026-12-09)** | Title: "Purchase Request Detail". Description: "What items and how much will this cost?" then "*Add a line for each item, use the vendor's quote (if you have one). Provide the following: Description (item name), Quantity (how many), Rate (how much $$)*" as a bulleted list. |
| **Suggested edit** | Rate bullet: "Rate (price per unit; per billing period if recurring)". Without it, someone may enter a year's cost as a monthly rate. |
| **Why** | Approvers see the recurring amount and the total for the term without doing the maths. |
| **To confirm** | [TBC: one-time fees on a recurring request. Every line's rate is multiplied by the number of periods, so a setup fee entered as a line would be counted every period. Check the line item menu for a one-time option; otherwise one-time fees need their own request or a note] [TBC: end date counting. The test counted 364 days for Dec 1 to Nov 30; check a monthly or annual request counts 12 months or 1 year as expected] |

## Part A. Decision summary: request category

### 4. Request category

Drafted 2026-12-09 from Anthony's list and cross-referenced to the NetSuite chart of accounts (`COA-EXPENSE-ACCOUNTS.md`). Only categories that would get a PO. Single select. Names follow one pattern: short plural nouns, sentence case, "&" to join two, close to the account name; sorted A to Z with Other last.

| **Category** | **Covers** | **Expense account** | **Note** |
|---|---|---|---|
| **Cloud hosting & data center** | Cloud, hosting, data centre | 63400 Hosting; 63500 Data Center Fees |  |
| **Consulting & professional services** | Consultants, implementation | 62600 Consultants | Was "Contractor or consultant" |
| **Contingent workforce** | Contractors working as staff | 62700 Staff Augmentation (62710 to 62750) | Added. FS-141 routes these POs to Erik Berg |
| **Customer & partner events** | Venues and catering for customer or partner events | 65730 Customer & Partner Events & Meetings | From "Customer-facing sales meeting / dinner", for events under contract rather than a meal on a card |
| **Employee benefits** | Benefits providers | 61310 Employee Benefits - General; 61330 Medical Benefits | Added. FS-141 routes benefits POs to Tamara. [TBC: are benefits bought by PO] |
| **Facilities & office** | Rent, utilities, maintenance, supplies, furniture | 66010 to 66040, 66090, 66100; 15120 Furniture & Fixtures above the threshold | Added. Company phone and internet lines go to 66030 Utilities |
| **Insurance, licenses & permits** | Business insurance, licences, permits | 67100 Insurance Expense; 67200 License & Permits | Added. [TBC: by PO] |
| **IT equipment & hardware** | Laptops, peripherals, servers, lab hardware | 63300 Technology & Equipment (Hardware); 15110 Equipment above the capitalization threshold | Merges "Laptop & IT equipment" and "Servers & Hardware". [TBC: capitalization threshold] |
| **Legal services** | Outside counsel | 62100 Prof Fees - Legal (Outside Counsel) | Added |
| **Marketing & advertising** | Ads, agencies and PR, content, websites, webinars | 64010 Advertising - General; 64090 Agency Fees & PR; 64060 Content & Syndication; 64020 Company Websites; 64050 Webinars & Podcasts | Added |
| **Memberships & research** | Industry memberships, analyst research | 68020 Dues & Subscriptions | Added. [TBC: by PO] |
| **Promotional items & swag** | Giveaways, branded items | 64100 Promotional Goods (Swag) | Was "Swag & giveaways" |
| **Recruiting** | Recruiting agencies and fees | 61430 External Recruiting | Added. FS-141 routes these POs to Erik Berg |
| **Shipping & logistics** | Freight, courier contracts | 66080 Postage & Delivery | Was "Shipping & postage" |
| **Software & subscriptions** | New software, renewals, added seats | 63100 Software License & Platform Fees; 63200 Software Usage Fees | [TBC: marketing software to 64030 Marketing Technology, perhaps by department] |
| **Tax & accounting services** | Tax advisers, auditors, accountants | 62200 Prof Fees - Tax; 62300 Prof Fees - Accounting | Added |
| **Team events & offsites** | Venues and catering for internal events | 65710 Team Events | Merges "Team event or offsite" and "Internal meeting / team event" |
| **Trade shows & conferences** | Booths, sponsorships, conference fees | 64040 Trade Shows; 64080 Seminars & Conferences | Merges "Event & conference", "Marketing event / sponsorship", "Conference / trade show" |
| **Training & development** | Courses, vendor-led training | 61410 Training & Professional Development | Was "Training / enablement" |
| **Other** | Anything else; explain | 68060 Misc. Expense | Always last |

### Proposed names, one per account

Draft 2026-12-09. One name per expense account, so the category can set the account. Sorted A to Z, Other last. **Group** is for a two-level layout: requesters pick a group, then a follow-up shows that group's categories. Purchases Finance capitalizes have their own name ending "over $5,000 per item", set to the fixed asset account (Anthony, 2026-12-09). [TBC: confirm $5,000 per item is the capitalization threshold] **Original** is the category from Anthony's list or the GP request type list it replaces.

| **Proposed name** | **Group** | **Expense account** | **Original** |
|---|---|---|---|
| **Accounting & audit** | Professional services | 62300 Prof Fees - Accounting | None (new) |
| **Advertising** | Marketing | 64010 Advertising - General | None (new) |
| **Agency & PR** | Marketing | 64090 Agency Fees & PR | None (new) |
| **Building operating costs (CAM)** | Facilities | 66020 CAM & Operating Expense Recoveries | None (new) [TBC: as for Rent] |
| **Cloud infrastructure** | Technology | 63400 Hosting | Cloud platform or hosting |
| **Conferences & seminars** | Marketing | 64080 Seminars & Conferences | Event & conference; Conference / trade show; Marketing event / sponsorship |
| **Consulting** | Professional services | 62600 Consultants | Contractor or consultant |
| **Content & syndication** | Marketing | 64060 Content & Syndication | None (new) |
| **Contingent workforce** | People | 62700 Staff Augmentation (Finance splits 62710 to 62750) | Contractor or consultant |
| **Customer & partner events** | Events | 65730 Customer & Partner Events & Meetings | Customer-facing sales meeting / dinner; Customer or partner meal (contracted events only) |
| **Data center & colocation** | Technology | 63500 Data Center Fees | Cloud platform or hosting |
| **Employee benefits** | People | 61310 Employee Benefits - General | None (new) [TBC: by PO] |
| **Furniture & fixtures over $5,000 per item** | Facilities | 15120 Furniture & Fixtures (fixed asset) | None (new) |
| **Insurance** | Business operations | 67100 Insurance Expense | None (new) [TBC: by PO] |
| **IT equipment & hardware** | Technology | 63300 Technology & Equipment (Hardware) | Laptop & IT equipment; Servers & Hardware |
| **IT equipment & hardware over $5,000 per item** | Technology | 15110 Equipment (fixed asset) | Laptop & IT equipment; Servers & Hardware |
| **Legal services** | Professional services | 62100 Prof Fees - Legal (Outside Counsel) | None (new) |
| **Licenses & permits** | Business operations | 67200 License & Permits | None (new) [TBC: by PO] |
| **Maintenance & repairs** | Facilities | 66040 Office Maintenance & Repairs | None (new) |
| **Medical benefits** | People | 61330 Medical Benefits | None (new) [TBC: by PO] |
| **Memberships & research** | Business operations | 68020 Dues & Subscriptions | None (new) [TBC: by PO] |
| **Office supplies & furniture** | Facilities | 66090 Office Supplies - Misc | None (new) |
| **Promotional items & swag** | Marketing | 64100 Promotional Goods (Swag) | Swag & giveaways |
| **Recruiting** | People | 61430 External Recruiting | None (new) |
| **Rent** | Facilities | 66010 Rent | None (new) [TBC: rent paid by PO, or under the lease] |
| **Shipping & logistics** | Business operations | 66080 Postage & Delivery | Shipping & postage |
| **Software subscriptions** | Technology | 63100 Software License & Platform Fees | Software & subscriptions |
| **Tax services** | Professional services | 62200 Prof Fees - Tax | None (new) |
| **Team events & offsites** | Events | 65710 Team Events | Team event or offsite; Internal meeting / team event |
| **Trade shows** | Marketing | 64040 Trade Shows | Event & conference; Conference / trade show; Marketing event / sponsorship |
| **Training & development** | People | 61410 Training & Professional Development | Training / enablement |
| **Usage-based software** | Technology | 63200 Software Usage Fees | Software & subscriptions |
| **Utilities & telecom** | Facilities | 66030 Utilities | Phone & internet (company lines) |
| **Webinars & podcasts** | Marketing | 64050 Webinars & Podcasts | None (new) |
| **Website** | Marketing | 64020 Company Websites | None (new) |
| **Other** | None | 68060 Misc. Expense | Other |

Removed: paid by card or reimbursed, not by PO.

| **Category** | **Expense account** |
|---|---|
| **Meals while traveling** | 65700 Meals & Entertainment |
| **Taxi, rideshare, train, parking & mileage** | 65300 Local Transportation |
| **Daily travel allowance (per diem)** | 65400 Per Diem |
| **Customer or partner meal** | 65730 Customer & Partner Events & Meetings |
| **Team meal** | 65720 Team Meetings |
| **Phone & internet** | 66060 Cell Phone Reimbursement (reimbursed); company lines go to Facilities & office |

Expense accounts with no category, and why.

| **Account** | **Reason** |
|---|---|
| **61100 to 61330, 61500 to 61900** | Payroll, taxes, commissions, stock compensation: not purchased |
| **61420 Relocation Expense** | Usually reimbursed [TBC: relocation vendors by PO] |
| **64030 Marketing Technology** | Covered by Software & subscriptions, see its note |
| **64070 Partner Incentive Programs** | Referral partners, out of scope |
| **65100 Airfare, 65200 Hotels & Lodging, 65600 Travel - Other** | Travel, booked through Navan |
| **66050 Remote Work Reimbursement, 66070 Office Meals** | Reimbursed or card |
| **51000 Direct Product Costs, 52100 Rebates and Royalties, 52200 Marketplace Fees** | Cost of revenue [TBC: any bought by PO] |
| **68010, 68030 to 68050, 69000 to 69999** | Bank charges, bad debt, fines, donations, depreciation, allocations: not purchased [TBC: donations] |

## Part A. Decision summary: business justification

### 6. Business justification

Agreed with Anthony 2026-12-09: one question replaces four.

| | |
|---|---|
| **Replaces** | D4.2 business purpose / need (GP7, PS8, SW8, SW9); D4.3 primary expected outcome (GP10); D4.4 expected business impact (GP11, PS10, SW10); D4.5 success measures (PS11) |
| **Anthony's draft** | "Provide a business justification for this request." Bullets: explain what happens if this request is approved (business impact); what happens if this request is NOT approved; how specifically will success be measured? |
| **Proposed title** | Business justification |
| **Proposed description** | Cover: why it's needed, the impact if approved, the impact if not, and how you'll measure success. |
| **Type** | Paragraph, required, everyone |
| **Why** | Approvers get the case in one place. "If not approved" shows the cost of saying no, which none of today's questions ask. |
| **In Ramp (2026-12-10)** | Title: "Business Justification". Description: "Provide a business justification for this request." then bullets: "*What happens if this request is approved (business impact)*", "*What happens if this request is NOT approved*", "*How specifically will success be measured?*". Paragraph, always required, shown with 1 condition [TBC: what the condition is; this question is meant for everyone] |
| **Knock-on** | D4.3 (GP10) is the condition for the ROI and pipeline question (D6.2, GP13). With D4.3 gone, that question needs a new condition, such as a marketing or event category, if it is kept. SW9's "number of users" moves to the software questions (D10.1). |

## Part A. Decision summary: revenue impact

Agreed with Anthony 2026-12-10: four questions today (D6.1 to D6.4) become two, shown only for revenue-generating categories. Wording written for people new to sales and marketing: plain questions, an example, no jargon.

| **Today** | **Recommendation** | **Why** |
|---|---|---|
| **D6.1 Pipeline impact (GP12)** | Merge into question 7 | Asks for the same pipeline $ as D6.2. Its description ("with this partner", "deal registrations") comes from the referral partner program |
| **D6.2 Expected ROI / pipeline impact (GP13)** | Merge into question 7 | Its fallback, "how success will be evaluated", is now in Business justification |
| **D6.3 Target accounts (GP14, PS9)** | Keep as question 8 | The only one that asks for something specific and checkable: named accounts |
| **D6.4 GTM alignment (GP15)** | Drop | Covered by Business justification ("why it's needed"); invites a generic answer |

### 7. New business expected

| | |
|---|---|
| **Today** | GP12: "BUSINESS IMPACT – What pipeline impact is expected (net-new, expansion, or renewal)?" with "(Include current active pipeline with this partner, expected incremental pipeline $, and expected number of deal registrations or influenced deals." GP13: "BUSINESS IMPACT –EXPECTED ROI / PIPELINE IMPACT – What is the anticipated financial retu..." with "For revenue-generating activities, include projected pipeline value, expected opportunities, conversion assumptions, and historical or comparable performance. If financial ROI cannot be quantified, describe the expected measurable business value and how success will be evaluated." |
| **Proposed title** | How much new business do you expect this to create? |
| **Proposed description** | Your best estimate, in dollars, of the sales opportunities this will lead to. Say whether they come from new customers, existing customers buying more, or renewals, and how a similar event or campaign did last time, if you know. Example: "About $250K from around 15 booth meetings, mostly new customers. Last year's event led to $180K." |
| **Type** | Paragraph, required |
| **Shown for** | Trade shows, Conferences & seminars, Customer & partner events, Advertising, Content & syndication, Webinars & podcasts |

### 8. Customers or companies targeted

| | |
|---|---|
| **Today** | GP14: "CUSTOMERS / TARGET ACCOUNTS – Which priority customers or target accounts are expect..." PS9: "CUSTOMERS / TARGET ACCOUNTS – Which priority customers, partners, or target accounts w..." No descriptions. |
| **Proposed title** | Which customers or companies is this aimed at? |
| **Proposed description** | Name the companies you expect to meet or reach, and whether each is a customer, prospect or partner. Example: "Acme (customer), Globex (prospect)". If you don't know yet, write "Not known yet". |
| **Type** | Paragraph, required |
| **Shown for** | Trade shows, Conferences & seminars, Customer & partner events |

## Part E. Security and compliance

Recommendation 2026-12-10, for Anthony's decision. Twelve questions today (D9.1 to D9.12) become eight, most of them shown only when the vendor will touch MinIO data or systems. Plain language, fixed choices where possible.

| **Today** | **Recommendation** | **Why** |
|---|---|---|
| **D9.2 Sensitive data access (PS20, SW24)** and **D9.4 Integrates with MinIO systems (PS21, SW26)** | Combine into S1, a yes/no gate | Both ask "will the vendor touch our data or systems?" and both feed approval conditions. [TBC: whether the two approval conditions route to the same people] |
| **D9.12 Access, process, store or integrate (SW34)** | Cut | Repeats D9.2 and D9.4 in one question and drives nothing |
| **D9.1 Type of data (SW23)**, **D9.3 Describe access or data (PS19, SW25)**, **D9.5 Which systems (PS22, SW27)** | Combine into S2, a checklist | A list of choices is easier for a new requester than a blank box, and Security can route and report on it |
| **D9.6 Type of access, integration or connection (PS25, SW30)** | Keep as S3, one describe box | One place for the detail the checklist can't hold |
| **D9.7 and D9.8 Subcontractors (PS23, SW28; PS24, SW29)** | Keep as S4 and S5, reworded | Plain wording; adds "Not sure" |
| **D9.9 SOC 2 (PS26, SW31)** | Keep as S6, reworded | Used in approval conditions. Explains what SOC 2 is; adds "Not sure"; drops SW's description "If Yes → triggers Legal ... review", which reads backwards |
| **D9.10 Upload SOC 2 (PS27, SW32)** | Keep as S7 | |
| **D9.11 If no, explain why (PS28, SW33)** | Reword as S8 | Asks for what the vendor can provide instead, not why it has nothing |

| **#** | **Proposed title** | **Proposed description** | **Type** | **Shown when** |
|---|---|---|---|---|
| **S1** | Will this vendor or tool see, store or connect to any MinIO data or systems? | For example: customer or employee information, internal documents, source code, or a login to a MinIO system. | Yes / No / Not sure, required. Used in approvals | Security section shown |
| **S2** | What will it have access to? | Tick all that apply. | Multiple choice: Customer data; Employee or personal data; Financial data; Source code; Internal documents; A MinIO system or account (for example Okta, Google Workspace, Salesforce, GitHub); Other | S1 is Yes or Not sure |
| **S3** | How will it connect, and what will it do with the data? | For example: "Reads Salesforce opportunities through an API to build reports." | Paragraph, required | S1 is Yes or Not sure |
| **S4** | Will the vendor use other companies to deliver this? | Subcontractors or other service providers who would do part of the work or handle our data. | Yes / No / Not sure, required | Security section shown |
| **S5** | Which companies, and what will they do? | | Paragraph, required | S4 is Yes |
| **S6** | Does the vendor have a SOC 2 Type II report? | An independent audit of the vendor's security. Vendors usually share it on request or through a trust page. | Yes / No / Not sure, required. Used in approvals | S1 is Yes or Not sure |
| **S7** | Upload the SOC 2 Type II report | | File upload, required | S6 is Yes |
| **S8** | What security proof can the vendor give instead? | For example: ISO 27001 certificate, a completed security questionnaire, or a penetration test summary. | Paragraph, required | S6 is No or Not sure |

[TBC: which request categories show the security section; for example Technology and Professional services categories, and any new vendor]

[TBC: changes to approval conditions. D9.2, D9.4 and D9.9 are used in approval conditions today; the rules must be updated to use S1 and S6]

Optional addition for Security to decide: "Will the vendor use our data to train AI models?" (Yes / No / Not sure), shown when S1 is Yes. Today's D9.1 example list includes "prompts", so AI tools are already in scope.
