# Combined program review

Review of the combined program as built by Anthony, from the full-page capture and screenshots of 2026-12-11 (`screenshots/combined-program/`). Program name: **Submit a purchase request at MinIO**. Description: "Purchase request form for all goods, services, and software." **Who can request?** is limited to four people for testing.

## Program as built

| **Section** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **(top)** | Title | Request name | Always |
| | Frequency | Frequency | Always |
| | Purchase Request Detail | Amount (line items) | Always |
| | Pay with Virtual Card? | Virtual card selection | Always |
| **Request Information** | Expense Category | Single select, 33 options | Always |
| | Request Type | Single select: Pilot, Proof of Concept, Trial; New Purchase; Renewal; Amendment | Always. New vendor: New Purchase or Pilot only. Existing vendor: all four (updated 2026-12-11) |
| | Request Description | Paragraph | Always |
| | Business Justification | Paragraph | Amount (total) is $1,000 or more |
| | On Behalf of | Single select, 4 options, not required | Always |
| | Different Requestor | User | On Behalf of is one of the "I'm NOT the requestor" options |
| | Different Department | Department | On Behalf of is one of the "different department" options |
| **Vendor Information** | Vendor | Vendor | Always |
| | Vendor Selection Process | Paragraph | Amount (total) is $10,000 or more |
| | Vendor Interaction | Boolean | Always |
| | Vendor Details | Paragraph (contact name, email, website, address) | Vendor Interaction is Yes |
| | Vendor Negotiation | Paragraph | Vendor Interaction is Yes |
| **GTM Specifics** (section) | Pipeline Impact | Paragraph | Section: Ramp department is a Sales or Marketing department **and** Expense Category is Trade shows, Conferences & seminars, Customer & partner events, Advertising, Content & syndication or Webinars & podcasts |
| | Target Accounts | Paragraph | As the section |
| **IT Specifics** (section) | Hardware Classification | Single select: replace or new | Section: Expense Category is IT equipment & hardware, Software subscriptions or Usage-based software. Question: IT equipment & hardware |
| | Helpdesk Reviewed | Boolean | Hardware Classification is "Replace" |
| | Existing hardware in inventory | Boolean | Expense Category is IT equipment & hardware |
| | Software Classification | Single select, 5 options, limited by Request Type | Software subscriptions or Usage-based software |
| | New Feature, Function, Plugin | Paragraph | Software Classification is a new feature or a new plugin |
| | Existing Alternatives | Single select, 3 options | Software Classification is New tool or Replacement |
| | Tool Comparisson | Paragraph | Existing Alternatives is "an existing tool(s) can satisfy" |
| | Number of Users | Number | Software Classification is New tool, new feature or new plugin |
| | Single Sign-on (SSO) Supported | Single select: SSO; SSO and SCIM; No; Unknown | Software Classification is New tool or Replacement |
| **Compliance Specifics** (section) | Data Visibility and Processing | Boolean | Always |
| | Data Classification | Multi select, 6 options | Data Visibility is Yes |
| | AI Utilization | Boolean | Data Visibility is Yes |
| | AI Training | Boolean | AI Utilization is Yes |
| | Connectivity and Actions | Paragraph | Data Visibility is Yes |
| | Third Party Involvement (Other Companies) | Boolean | Data Visibility is Yes |
| | Third Party Connectivity and Actions | Paragraph | Third Party Involvement is Yes |
| | Compliance Documentation Upload | File upload, optional | Always |
| | Compliance Documentation Links | Paragraph, optional | Always |
| **Purchase Information** | Purchase Method | Single select: Contract signing; Online click-through agreement; No contract required (updated 2026-12-11) | Always |
| | Payment Terms | Number, required | Always |
| | Purchase Documentation Upload | File upload | Always. Required when Purchase Method is Contract signing (2026-12-11) |
| | Purchase Documentation Links | Paragraph | Always. Required when Purchase Method is Online click-through agreement (2026-12-11) |
| | Message for Approvers | Text, optional | Always |
| **Remaining Questions from Other Programs** | [TBC: contents not in the capture; the section was collapsed] | | |

Program settings seen in the capture: approval policy "Modular PR Flow" (11 steps) starting with manager approval; **Use the same approval workflow for change orders** on; **Track contracts and receive renewal reminders** on; **Invoice matching** 3-way match; **Purchase order virtual cards** can be issued per request; **Allow requestors to input savings in the request form** off; change order form and **AI instructions** not shown expanded.

## Logic

The combined program uses four kinds of logic, which the original programs did not: section conditions, answer limits ("Set available answers"), amount thresholds, and conditional requirement ("Require this question if"). Rules as built, 2026-12-11.

### Section conditions

| **Section** | **Shown when** |
|---|---|
| **GTM Specifics** | Ramp department is any of 2500 Sales - Partners, 2100 Sales - Leadership, 2300 Sales - Commercial, 2400 Sales - Field Architects, 2200 Sales - Global Enterprise, 2700 Sales - Ops (Revenue Ops), 3600 Marketing - Design, 3800 Marketing - Partner, 3100 Marketing - Leadership, 3300 Marketing - Demand Generation, 3700 Marketing - Product Marketing, 3500 Marketing - Website & Operations, 3200 Marketing - Corporate Communications, 3400 Marketing - Strategic Events & Field Mktg **and** Expense Category is any of Trade shows, Conferences & seminars, Customer & partner events, Advertising, Content & syndication, Webinars & podcasts |
| **IT Specifics** | Expense Category is any of IT equipment & hardware, Software subscriptions, Usage-based software |
| **Request Information, Vendor Information, Compliance Specifics, Purchase Information** | Always |

### Answer limits

Rules are checked top to bottom; the first match applies.

| **Question** | **If** | **Allowed answers** |
|---|---|---|
| **Request Type** | Vendor is New vendor | New Purchase; Pilot, Proof of Concept, Trial |
| | Vendor is Existing vendor | Renewal; Amendment; New Purchase; Pilot, Proof of Concept, Trial (updated 2026-12-11) |
| **Software Classification** | Request Type is Renewal | Add a new feature(s) or function(s) from the same vendor as existing tool; Renew existing tool, no features or functionality added |
| | Request Type is Amendment | Add a new feature(s) or function(s) from the same vendor as existing tool |
| | Request Type is Pilot, Proof of Concept, Trial or New Purchase | New tool; Replacement for existing tool; Add a new feature(s) or function(s) from the same vendor as existing tool; Add a new plugin(s) for an existing tool from a different vendor |

### Amount thresholds

| **Question** | **Shown when** |
|---|---|
| **Business Justification** | Amount (total) is greater than or equal to 1,000 USD |
| **Vendor Selection Process** | Amount (total) is greater than or equal to 10,000 USD |

### Conditional requirement

| **Question** | **Required when** |
|---|---|
| **Purchase Documentation Upload** | Purchase Method is Contract signing |
| **Purchase Documentation Links** | Purchase Method is Online click-through agreement |

### Question conditions

| **Question** | **Shown when** |
|---|---|
| **Different Requestor** | On Behalf of is "I'm NOT the requestor, it's someone else in my department" or "I'm NOT the requestor, it's someone else in a different department" |
| **Different Department** | On Behalf of is "I'm the requestor - different department will be charged" or "I'm NOT the requestor, it's someone else in a different department" |
| **Vendor Details** | Vendor Interaction is Yes |
| **Vendor Negotiation** | Vendor Interaction is Yes |
| **Hardware Classification** | Expense Category is IT equipment & hardware |
| **Helpdesk Reviewed** | Hardware Classification is "Replace existing laptop(s) or other hardware" |
| **Existing hardware in inventory** | Expense Category is IT equipment & hardware |
| **Software Classification** | Expense Category is Software subscriptions or Usage-based software |
| **New Feature, Function, Plugin** | Software Classification is "Add a new feature(s) or function(s) from the same vendor as existing tool" or "Add a new plugin(s) for an existing tool from a different vendor" |
| **Existing Alternatives** | Software Classification is New tool or Replacement for existing tool |
| **Tool Comparisson** | Existing Alternatives is "Yes, I've checked with IT, an existing tool(s) can satisfy or can be configured to satisfy this request" |
| **Number of Users** | Software Classification is New tool, a new feature or function, or a new plugin |
| **Single Sign-on (SSO) Supported** | Software Classification is New tool or Replacement for existing tool |
| **Data Classification, AI Utilization, Connectivity and Actions, Third Party Involvement** | Data Visibility and Processing is Yes |
| **AI Training** | AI Utilization is Yes |
| **Third Party Connectivity and Actions** | Third Party Involvement is Yes |

Descriptions tell requesters who are unsure to answer "Yes" on Data Visibility and Processing, AI Utilization and Third Party Involvement, so the follow-up questions still appear when the requester doesn't know.

## Coverage: the 49 distinct questions

| **Distinct question** | **In the combined program** | **Status** |
|---|---|---|
| **D1.1 to D1.3** Name, frequency, amount | Title, Frequency, Purchase Request Detail | Covered |
| **D2.1, D2.2** GP request type (event types, Other) | Expense Category | Replaced |
| **D2.3** SW request type (lifecycle) | Request Type | Covered, now for all requests |
| **D3.1** Vendor | Vendor | Covered |
| **D3.2, D3.3** Negotiations | Vendor Interaction, Vendor Negotiation | Covered |
| **D3.4, D3.5** New vendor contact and address | Vendor Details (free text) | Partly. See recommendation 3 |
| **D4.1** Goods or services | Request Description | Covered |
| **D4.2 to D4.5** Purpose, outcome, impact, success | Business Justification | Covered (from $1,000) |
| **D5.1** Replacing an existing tool | Software Classification | Covered |
| **D5.2** Alternatives considered | Vendor Selection Process | Covered (from $10,000), now for all categories |
| **D5.3, D5.4** Existing tool check, why new | Existing Alternatives, Tool Comparisson | Covered |
| **D6.1, D6.2** Pipeline, ROI | Pipeline Impact | Covered |
| **D6.3** Target accounts | Target Accounts | Covered |
| **D6.4** GTM alignment | None | Dropped, as agreed |
| **D7.1** Timeline / deadline | None | **Not covered.** See recommendation 1 |
| **D7.2** Requester | On Behalf of, Different Requestor | Replaced |
| **D7.3** Department | Ramp department of the requester; Different Department | Covered |
| **D8.1** Purchase method | Purchase Method | Covered |
| **D8.2 to D8.4** Contract upload, links, links continued | Purchase Documentation Upload, Purchase Documentation Links | Covered |
| **D8.5** Payment terms | Payment Terms (Number) | Covered, but no longer the Ramp payment terms field. See recommendation 4 |
| **D9.1 to D9.6, D9.12** Data, access, integration | Data Visibility and Processing, Data Classification, Connectivity and Actions | Covered |
| **D9.7, D9.8** Subcontractors | Third Party Involvement, Third Party Connectivity and Actions | Covered |
| **D9.9** SOC 2 yes or no | None | **Not covered as a question.** See recommendation 2 |
| **D9.10, D9.11** SOC 2 upload, or why not | Compliance Documentation Upload, Compliance Documentation Links | Covered, optional |
| **D10.1** Number of users | Number of Users | Covered |
| **D10.2, D10.3** SSO | Single Sign-on (SSO) Supported, now with SCIM | Covered |
| **DO.1** Vendor relationship | Vendor Negotiation description ("tone / relationship status") | Covered |
| **DO.2** Message for approvers | Message for Approvers | Covered |

New in the combined program: Pay with Virtual Card?, Expense Category, On Behalf of, Different Requestor, Different Department, Hardware Classification, Helpdesk Reviewed, Existing hardware in inventory, New Feature, Function, Plugin, AI Utilization, AI Training.

## Remaining questions

From the original programs, only these are not yet in the combined program. [TBC: compare with the "Remaining Questions from Other Programs" section, which was collapsed in the capture]

| **Question** | **From** | **Recommendation** |
|---|---|---|
| **Timeline: is there a target date or deadline?** | GP18, PS12, SW15 | Don't add a question. Use Frequency: its description can say "One-time: set the start date to the date you need it by" |
| **Does the vendor have a SOC 2 Type II report?** | PS26, SW31 | Decide whether approvals still need it. It fed approval conditions; the combined program asks for documents instead |
| **New vendor contact and address as Ramp fields** | GP26, GP27, PS30, PS31, SW38, SW39 | Collect through vendor onboarding instead. See recommendation 3 |

## Observations

1. **Timeline is missing.** Approvers often need to know the deadline (a renewal date, an event date). Rather than a new question, use the Frequency start date: change the Frequency description to "One-time or recurring? Recurring: billing frequency and contract dates. One-time: set the start date to the date you need it by."
2. **SOC 2 no longer drives anything.** In the old programs the SOC 2 answer was used in approval conditions. Now Compliance Documentation Upload and Links are optional and nothing checks them. Either make Compliance Documentation Upload required when Data Visibility is Yes, or route Data Visibility = Yes to Security in the approval workflow and let Security ask for documents. [TBC: decide in the approval workflow review]
3. **New vendor details: use vendor onboarding, not free text.** Vendor Details shows when Vendor Interaction is Yes, not when the vendor is new, and its answers stay as text on the request. Ramp's vendor onboarding (the next review) asks the vendor itself for contact, address, tax and bank details and writes them to the vendor record. Recommended: drop Vendor Details, or show it only for a new vendor and ask only for the vendor contact's name and email so onboarding can be sent.
4. **Payment Terms: don't ask the requester.** It is now a required Number, not Ramp's **Net payment terms** field, so the answer no longer flows to the PO. Payment terms belong to the vendor record (set at onboarding or from NetSuite) and to AP. Recommended: remove it, or switch back to the Net payment terms field and make it optional.
5. **Request Type for existing vendors.** Resolved 2026-12-11: existing vendors can now choose any of the four request types, so a new product from an existing vendor can be a New Purchase.
6. **GTM Specifics needs both a Sales or Marketing department and a GTM category.** A trade show bought by another department, or with Different Department set to a Sales or Marketing department, may skip the section. [TBC: whether "Ramp department" reads the Different Department answer or only the requester's own department]
7. **On Behalf of is optional.** If left blank, Different Requestor and Different Department never show, which is the right default. Option 1 ("I'm the requestor - my department will be charged") adds nothing; consider making the question a yes-or-no "Is this for someone else or another department?" with the two follow-ups.
8. **Helpdesk Reviewed and Existing hardware in inventory ask the requester to vouch for IT.** If IT approves hardware requests in the workflow, IT can check inventory and replacements itself. Recommended: keep one question at most, or move the check to an IT approval step.
9. **Small wording fixes.**
   - "Tool Comparisson" should read "Tool Comparison".
   - AI Training description now says "choose 'Yes'" (fixed 2026-12-11).
   - The first question is still titled "Title"; "Request name" tells approvers what it is.
   - Data Classification has no "Other" option.
   - Number of Users does not show for "Replacement for existing tool"; a replacement also has a user count.
10. **Compliance Specifics shows for every request.** Data Visibility is asked of every category, including swag, shipping and rent. Recommended: show the section only for categories that can involve data (Technology, Professional services, Contingent workforce, Marketing services) or for a new vendor.

11. **"Signed Contract" implied the contract was already signed.** Resolved 2026-12-11: the option is now "Contract signing", and Purchase Documentation Upload is required for it. Suggested follow-ups: in the upload description, say "draft contract, order form or quote" so requesters know nothing needs signing yet; Purchase Documentation Links is now required for Online click-through agreement (2026-12-11). Contracts signed before a request belong to the separate PO from Signed Contracts program, out of scope here. [TBC: who adds the signed copy after approval, the requester or Procurement]

## Ramp features that could do more of the work

| **Ramp feature** | **What it can replace or improve** |
|---|---|
| **AI instructions** (Advanced) | Prefill vendor, amount, start and end dates, purchase method and payment terms from an uploaded quote or contract. Today it is empty. Worth writing once the questions are settled |
| **Track contracts and receive renewal reminders** (program setting under **Need to track renewals?**, on; not a question type) | Ramp scans uploaded documents and creates contract records with renewal reminders. This works only for uploaded documents, not links. Contract signing: Purchase Documentation Upload is now required, for the draft contract, order form or quote; the signed copy is added after approval, and Ramp scans documents added later too. Online click-through agreement: the terms are often only a link, so ask for the link (required) and a PDF of the terms page if possible (optional); a PDF also records the terms as agreed, since online terms change. Otherwise Procurement adds the contract on the request after approval [TBC: confirm admins can add or edit the contract on a request, as the setting's help text says] |
| **Vendor onboarding forms** (separate from the request form; not a question type; next review) | Collect vendor contact, address, tax and bank details from the vendor. The request only needs the vendor contact's name and email so onboarding can be sent. [TBC: how onboarding is started for a new vendor on a request] |
| **Requester's Ramp department** | Already used: the form no longer asks the requester's department |
| **Allow requestors to input savings in the request form** (off) | A structured savings figure from negotiation, which can be reported. Could sit alongside Vendor Negotiation |
| **Approval workflow conditions** | IT, Security and Legal checks (hardware inventory, data access, SOC 2) can be approval steps routed by Expense Category and Data Visibility rather than requester self-checks |
| **Pay with Virtual Card?** | Ramp issues a virtual card on approval; no separate card request needed |

[TBC: whether a "User" question answer (Different Requestor) can be used to route approvals, for example to that person's manager]
