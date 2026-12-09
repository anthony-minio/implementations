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
