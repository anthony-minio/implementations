# Overview

| | |
|---|---|
| **Scripts** | SOA's five UAT workbooks, received 2026-11-24. The masters are on SOA's SharePoint; copies are in `netsuite/uat/soa-scripts/` |
| **UAT** | 2026-12-08 to 2026-12-10 and the week of 2026-12-14 |
| **Tests** | 195 |
| **Test data** | UAT uses test data. No opening balances or open transactions have been migrated |
| **India and Singapore** | MinIO Pvt. Ltd. and MinIO Singapore Pte. Ltd. are accounted for by a separate team in a separate ERP |
| **Ramp** | The NetSuite sandbox is connected to a Ramp demo instance with stock transactions. Ramp doesn't provide sandboxes copied from production |
| **Our comments** | One per test cell or new Review Notes row, plus replies to SOA's own Review Notes |

## How to use this page

- Each shaded box is a snippet to paste into SharePoint. Its **Copy** button copies it as plain text.
- The line above each snippet names the cell to paste it into:
  - **Column P (Comments)** on a test tab, for a point about one test.
  - **AC Response column on Review Notes**, for our reply to one of SOA's notes.
  - **A new row on Review Notes**, for a new test or a point about a whole tab, with B (Test ID / Area), C (Type) and D (Observation) as given. Our types match SOA's Type column: Gap, Fix, Confirm, Info.
- Each snippet has two parts. **Issue** says what's wrong, and which part of the test is affected (scenario, test steps, test data or expected result). **Ask** says what we want SOA to do.
- Workbooks are converted to this format, with cell references, before their meetings. The Walkthrough order table shows which are done.
- Finding IDs (X-01, D2B-01 and so on) are for our walkthrough. They don't need to be pasted.
- Every finding starts as Open. As we go, it becomes Posted, Changed or Dropped, and the page is rebuilt.

## Walkthrough order

| **Part** | **Tests** | **Status** |
|---|---|---|
| **[Overall response](#overall-response)** | 195 | Issue and Ask format |
| **[Record to Report](#record-to-report)** | 66 | Issue and Ask, with cells. First meeting |
| **[Procure to Pay](#procure-to-pay)** | 13 | Issue and Ask, with cells. Second meeting |
| **[Order to Cash](#order-to-cash)** | 15 | Issue and Ask, with cells. Third meeting |
| **[Design to Build](#design-to-build)** | 7 | Issue and Ask, with cells. Fourth meeting |
| **[Integration Sandbox](#integration-sandbox)** | 94 | Not yet converted |

The order follows the UAT meetings. [TBC: order of the remaining meetings]

## Check before posting

1. **X-11, recorded results:** I7-01 was entered by "Tony", and the BofA rows dated 2026-11-11 have "Yes" as Executed By. These may have been entered on our side.
2. **R2R-01, fiscal year:** the February 1 start comes from the BizApps sprint reports. Confirm it's the calendar Finance uses.
3. **INT-29, Okta session length:** the 8 to 12 hour request is still pending.
4. **X-12, owners:** confirm the MinIO owner for each area. SOA spells "Tory Li", and our vendor notes spell "Tori".
