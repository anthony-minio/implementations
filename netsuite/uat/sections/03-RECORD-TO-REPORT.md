# Record to Report

`MinIO_Record_to_Report_Test_Scripts_UAT.xlsx`: 66 tests on seven tabs. SOA owner Danna Bandales, MinIO owner Anthony C.

This workbook has the most template content from other clients. Fixed assets have 45 of the 66 tests, while MinIO's monthly close across three subsidiaries has one generic test. The fiscal year finding is the one that is hard to undo after go-live.

Snippets go in column P (Comments) on the test's row, or in a new row on Review Notes. Each one starts with the part of the test it's about.

## Review Notes tab

Replies posted in the **AC Response** column:

| **Note** | **Reply posted** | **Status** |
|---|---|---|
| **1** | Rewrite intercompany with MinIO entities: use the three current subsidiaries (Saudi Arabia is planned, not set up) | [TBC: not in the screenshot] |
| **2** | Agree, mark it N/A | Posted |
| **3** | Depends on India and Singapore tax (reply text below the table) | Posted |
| **4** | Agree | Posted |
| **5** | Agree. R7-24 is the same test; likely N/A, as SOA has the assets list | Posted |
| **6** | Agree | Posted |
| **7** | See Asset List already provided | Posted |
| **8** | Agree | Posted |
| **9** | Agree, all needed before UAT | Posted |
| **10** | Agree, along with the other template wording | Posted |

**New rows**

Add as notes 11 to 13, after note 10. The reply text you placed below the table may need to move down a few rows.

| **#** | **Test ID / Area** | **Type** | **Observation** |
|---|---|---|---|
| **11** | R3 (new) | Gap | Snippet R2R-03 below |
| **12** | R4 | Confirm | Snippet R2R-16 below |
| **13** | R7 | Confirm | Snippet R2R-11 below |

**Note 11 · R3 (new) · Gap · High · Open** (R2R-03)

> Please add a mock month-end close of one period across all three subsidiaries, covering:
>
> - amortization and depreciation;
> - the 23100 to 23200 deferred revenue reclass;
> - FX revaluation;
> - intercompany elimination, consolidated exchange rates and the CTA;
> - the Avalara tax reconciliation;
> - bank and Ramp card reconciliations;
> - locking A/R and A/P, and closing the period.
>
> The expected result is a consolidated TB, P&L and balance sheet for us to review.

**Note 12 · R4 · Confirm · Medium · Open** (R2R-16)

> Will MinIO keep budgets in NetSuite? If so, please include department and class in the import and test budget versus actual by department. If not, please mark R4 N/A or reduce it.

**Note 13 · R7 · Confirm · High · Open** (R2R-11)

> 45 fixed asset tests is more than MinIO's asset register needs. We suggest a core set: setup, an asset from a Ramp bill through proposal, depreciation, write-off, the roll-forward and register reports, and the mid-life import with a test file. Please mark these N/A unless MinIO confirms they're needed:
>
> - inventory item (R7-09);
> - compound assets (R7-08, R7-24);
> - revaluation (R7-30), since US GAAP allows impairment write-downs only;
> - leases (R7-34 to R7-38);
> - Multi-Book (R7-44, R7-45);
> - alternate methods (R7-07, R7-29), unless tax depreciation is kept in NetSuite.

## R1 Setup & Config tab

**P10 · R1-01 · Fix · Medium · Open** (R2R-02)

> Expected result: "configured correctly" gives the tester nothing to check against. Please list the expected values: subsidiaries MinIO, Inc. (USD), MinIO Pvt. Ltd. (INR) and MinIO Singapore Pte. Ltd. (SGD); departments per the signed-off department update; locations Fremont Data Center, Redwood Shores Office, India Office and Singapore Office; classes License, Support, Training and Professional Services. Please also say whether an elimination subsidiary is needed, rather than "if applicable".

**P11 · R1-02 · Fix · Medium · Open** (R2R-02)

> Expected result: please check against the final chart of accounts, and confirm the accounting periods follow MinIO's fiscal year, which starts February 1 (see R3-02). Steps 3 to 5 say "if applicable". MinIO is OneWorld with three subsidiaries, so please name the intercompany accounts, customers and vendors expected.

Check before posting: confirm the fiscal year with Finance.

**P12 · R1-03 · Gap · Medium · Open** (X-08)

> Test steps: please add the period-end side for INR and SGD: revaluation of open foreign-currency balances, consolidated exchange rates and the cumulative translation adjustment. Expected result: please name the currencies that should update automatically.

## R2 Intercompany tab

Nothing to paste here. R2-01 is covered by the reply to Review Note 1.

## R3 Period Close tab

**P10 · R3-01 · Fix · Medium · Open** (R2R-04)

> Test steps: please replace "Create Debtors Tax Invoice" (step 3) with the MinIO invoice form. Expected result: please state, by role, who may post to a closed period and who is blocked.

**P11 · R3-02 · Fix · High · Open** (R2R-01)

Check before posting: confirm the fiscal year with Finance.

> Test data: step 2 uses "standard for Australia", with the year starting in July. MinIO's fiscal year starts February 1. Please change First Fiscal Month to February, and confirm the sandbox's accounting periods follow the same calendar before any UAT transactions are entered.

**P12 · R3-03 · Confirm · Medium · Open** (R2R-01, R2R-17)

> Test data: as in R3-02, MinIO's fiscal year starts February 1, not July. Scenario: tax periods are needed only if India or Singapore GST is filed from NetSuite. Will India GST and TDS and Singapore GST be handled in NetSuite or by the local accountants? If outside NetSuite, please mark this test N/A.

**P13 · R3-04 · Fix · Medium · Open** (R2R-18)

> Test steps and expected result: please list the reports to verify, each checked against the test transactions: trial balance (consolidated and by subsidiary), P&L by department, balance sheet, deferred revenue roll-forward and intercompany balances.

**P15 · R3-06 · Fix · Low · Open** (R2R-18)

> Test steps: please test PDF and Excel export of the reports listed in R3-04.

## R4 Budgets tab

Nothing to paste here. Covered by Review Notes note 12.

## R5 Bank & Cards tab

**P10 · R5-01 · Fix · Medium · Open** (R2R-05)

> Scenario: this says bank feeds must be tested in production, but I10 is testing the BofA feed in the sandbox. Please agree which applies. R5-01 and R5-02 largely repeat each other, so please merge them into one test per bank (BofA and JPMC).

**P11 · R5-02 · Fix · Medium · Open** (R2R-05)

> Test data: please use a real statement period and its ending balance instead of 5000, and US date format rather than DD/MM/YYYY. See R5-01 about merging the two tests.

**P12 · R5-03 · Confirm · Medium · Open** (R2R-06)

> Test steps: we expect this to be the Ramp card liability account, reconciled to the Ramp statement (see I8-11). Please name the account. The note about bill payments made by credit card doesn't fit how Ramp spend arrives.

## R6 Journals & Amort tab

**P10 · R6-01 · Fix · Medium · Open** (R2R-08)

> Test data: please replace "Cash at Bank" with a MinIO account. Test steps: please add the JE approval workflow (approver and limit) and a JE CSV import, and drop the deferred journal (step 3) unless MinIO will use it.

**P11 · R6-02 · Confirm · Low · Open** (R2R-10)

> Scenario: does MinIO allocate costs by statistical account? "9952 Headcount" comes from the template. If MinIO doesn't, please mark this N/A. If it does, where does headcount come from: Rippling?

**P12 · R6-03 · Gap · Medium · Open** (R2R-09)

> Expected result: please check the template list against MinIO's prepaid scenarios from the prepaids discussion, including the templates selected in Ramp.

**P13 · R6-04 · Fix · High · Open** (R2R-07)

> Test steps and expected result: this test contradicts itself. The template is named "12 month SL Amortisation" with period 12, but the step says it amortizes over 2 months, and the expected result looks for "2 month SL Amortisation". Please make it 12 months throughout.

**P14 · R6-05 · Gap · Medium · Open** (R2R-09)

> Test steps: please run this on a prepaid bill coded in Ramp with an amortization template, so the test covers Ramp through to the NetSuite schedule and the monthly journal.

## R7 Fixed Assets tab

The tab-wide point is Review Notes note 13. Points on single tests:

**P21 · R7-12 · Fix · Low · Open** (R2R-13)

> Test steps (R7-12 to R7-15): MinIO buys through Ramp. Please replace the NetSuite PO, receipt, bill and payment with a Ramp bill coded to the fixed asset account that produces an asset proposal in NetSuite.

**P33 · R7-24 · Fix · Low · Open** (R2R-14)

> Scenario: same test as R7-08 (Build Compound Asset). Please remove one.

**P37 · R7-28 · Gap · Medium · Open** (R2R-15)

> Test data and expected result: please give the test asset's cost, life, method and start date, and the accounts and period the depreciation journal should post to. Please also test an asset in India or Singapore, in local currency.

**P50 · R7-41 · Gap · Medium · Open** (R2R-12)

> Test steps and expected result: the mid-life import is how the asset register will come in at cutover. Please import a test file of part-depreciated assets, and check that cost, accumulated depreciation, net book value and remaining life match the file, and that the next depreciation run continues from there.

**P51 and P52 · R7-42, R7-43 · Fix · Low · Open** (R2R-12)

> Expected result: this only exports a saved search, so there's nothing to pass or fail. Please fold it into the import check in R7-41, or say what the export is compared to.
