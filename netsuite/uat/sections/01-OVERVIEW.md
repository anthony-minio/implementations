# Overview

| | |
|---|---|
| **Scripts** | SOA's five UAT workbooks, received 2026-11-24. The masters are on SOA's SharePoint; copies are in `netsuite/uat/soa-scripts/` |
| **UAT** | 2026-12-08 to 2026-12-10 and the week of 2026-12-14 |
| **Tests** | 195 |
| **Test data** | UAT uses test data. No opening balances or open transactions have been migrated |
| **Our findings** | 94 open and 1 dropped, plus replies to SOA's 30 Review Notes |

## How to use this page

- Each shaded box is a snippet to paste into SharePoint. Its **Copy** button copies it as plain text.
- The line above each snippet names the tab and test to post it on. Post it as a comment on that test's row, or as a new row on that workbook's Review Notes tab. Our types match SOA's Type column: Gap, Fix, Confirm, Info.
- Replies to SOA's own Review Notes go as a comment on that note's row.
- Finding IDs (X-01, D2B-01 and so on) are for our walkthrough. They don't need to be pasted.
- Every finding starts as Open. As we go, it becomes Posted, Changed or Dropped, and the page is rebuilt.

## Walkthrough order

| **Part** | **Tests** | **Our findings** |
|---|---|---|
| **[Overall response](#overall-response)** | 195 | Cover note and 15 |
| **[Record to Report](#record-to-report)** | 66 | 18 |
| **[Design to Build](#design-to-build)** | 7 | 8 |
| **[Order to Cash](#order-to-cash)** | 15 | 13 |
| **[Procure to Pay](#procure-to-pay)** | 13 | 9 |
| **[Integration Sandbox](#integration-sandbox)** | 94 | 31 |

The order follows the UAT meetings: Record to Report is the first round. [TBC: order of the remaining meetings]

## Check before posting

1. **X-11, recorded results:** I7-01 was entered by "Tony", and the BofA rows dated 2026-11-11 have "Yes" as Executed By. These may have been entered on our side.
2. **R2R-01, fiscal year:** the February 1 start comes from the BizApps sprint reports. Confirm it's the calendar Finance uses.
3. **INT-29, Okta session length:** the 8 to 12 hour request is still pending.
4. **X-12, owners:** confirm the MinIO owner for each area. SOA spells "Tory Li", and our vendor notes spell "Tori".
