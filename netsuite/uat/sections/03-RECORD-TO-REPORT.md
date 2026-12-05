# Record to Report

`MinIO_Record_to_Report_Test_Scripts_UAT.xlsx`: 66 tests on seven tabs. SOA owner Danna Bandales, MinIO owner Anthony C.

This workbook has the most template content from other clients. Fixed assets have 45 of the 66 tests, while MinIO's monthly close across three subsidiaries has one generic test. The fiscal year finding is the one that is hard to undo after go-live.

Snippets go in column P (Comments) on the test's row, or in a new row on Review Notes. Each one says what the issue is and what we're asking SOA to do.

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

> **Issue:** R3 tests the mechanics of closing a period, but nothing tests MinIO's actual month-end close across three subsidiaries, including the deferred revenue reclass, FX revaluation, intercompany elimination and consolidation.
>
> **Ask:** Please add a mock month-end close of one period across all three subsidiaries, covering amortization and depreciation, the 23100 to 23200 deferred revenue reclass, FX revaluation, intercompany elimination, consolidated exchange rates and the CTA, the Avalara tax reconciliation, bank and Ramp card reconciliations, and locking and closing the period. The expected result should be a consolidated TB, P&L and balance sheet for MinIO to review.

**Note 12 · R4 · Confirm · Medium · Open** (R2R-16)

> **Issue:** The budget tests assume MinIO will keep budgets in NetSuite, which we haven't confirmed. The import also leaves out department and class.
>
> **Ask:** We'll confirm whether budgets will be kept in NetSuite. If they will, please include department and class in the import and test budget versus actual by department. If not, please mark R4 N/A.

**Note 13 · R7 · Confirm · High · Open** (R2R-11)

> **Issue:** 45 of the 66 R2R tests are fixed assets, which is more than MinIO's asset register needs (see the asset list provided). Several cover features MinIO doesn't use, and that time comes out of testing the close.
>
> **Ask:** Please cut R7 to a core set: setup, an asset from a Ramp bill through proposal, depreciation, write-off, the roll-forward and register reports, and the mid-life import with a test file. Please mark the following N/A unless MinIO confirms they're needed: inventory item (R7-09); compound assets (R7-08, R7-24); revaluation (R7-30), since US GAAP allows impairment write-downs only; leases (R7-34 to R7-38); Multi-Book (R7-44, R7-45); and alternate methods (R7-07, R7-29), unless tax depreciation is kept in NetSuite.

## R1 Setup & Config tab

**P10 · R1-01 · Fix · Medium · Open** (R2R-02)

> **Issue (expected result):** "Validate ... configured correctly" gives the tester nothing to check against, so the test can't fail. "Elimination subsidiaries (if applicable)" leaves it to the tester to decide whether one is needed.
>
> **Ask:** Please list the expected values: subsidiaries MinIO, Inc. (USD), MinIO Pvt. Ltd. (INR) and MinIO Singapore Pte. Ltd. (SGD); departments per the signed-off department update; locations Fremont Data Center, Redwood Shores Office, India Office and Singapore Office; and classes License, Support, Training and Professional Services. Please also say whether an elimination subsidiary is needed.

**P11 · R1-02 · Fix · Medium · Open** (R2R-02)

Check before posting: confirm the fiscal year with Finance.

> **Issue (expected result):** It doesn't say what the chart of accounts or the accounting periods should match. Steps 3 to 5 (intercompany setup) are marked "if applicable", but they apply: MinIO has three subsidiaries.
>
> **Ask:** Please check against the final chart of accounts, including the intercompany due-to and due-from accounts, and confirm the periods follow MinIO's fiscal year, which starts February 1 (see R3-02). For steps 3 to 5, the expected result should be one intercompany customer and one intercompany vendor for each subsidiary, each with Represents Subsidiary set.

**P12 · R1-03 · Gap · Medium · Open** (X-08)

> **Issue (test steps):** The test covers setting up exchange rates only. MinIO's INR and SGD subsidiaries also need month-end revaluation and consolidation, and nothing tests either. The expected result doesn't say which currencies should update automatically.
>
> **Ask:** Please add steps for revaluing open foreign-currency balances, consolidated exchange rates and the cumulative translation adjustment, and list the currencies that should update automatically.

## R2 Intercompany tab

Nothing to paste here. R2-01 is covered by the reply to Review Note 1.

## R3 Period Close tab

**P10 · R3-01 · Fix · Medium · Open** (R2R-04)

> **Issue (test steps, expected result):** Step 3 uses "Create Debtors Tax Invoice", a form from another client's account. The expected result, "Record not saved/popup appears", doesn't say which outcome is correct for which role.
>
> **Ask:** Please use the MinIO invoice form, and state by role who may post to a closed period and who should be blocked.

**P11 · R3-02 · Fix · High · Open** (R2R-01)

Check before posting: confirm the fiscal year with Finance.

> **Issue (test data):** Step 2 sets up the year as "standard for Australia", starting in July. MinIO's fiscal year starts February 1. Accounting periods set up wrongly are hard to correct once transactions post.
>
> **Ask:** Please change First Fiscal Month to February, and confirm the sandbox's accounting periods follow the same calendar before any UAT transactions are entered.

**P12 · R3-03 · Confirm · Medium · Open** (R2R-01, R2R-17)

> **Issue (test data, scenario):** The year is set up as Australia's, starting in July, but MinIO's starts February 1. Tax reporting periods are needed only if India or Singapore GST is filed from NetSuite, and that hasn't been confirmed.
>
> **Ask:** Please change First Fiscal Month to February. Please confirm whether India GST and TDS and Singapore GST will be handled in NetSuite. If not, please mark this test N/A.

**P13 · R3-04 · Fix · Medium · Open** (R2R-18)

> **Issue (test steps, expected result):** "Verify the output and format of the reports" doesn't say which reports to run, or what a correct result looks like.
>
> **Ask:** Please list the reports, and check each against the test transactions: trial balance (consolidated and by subsidiary), P&L by department, balance sheet, deferred revenue roll-forward and intercompany balances.

**P15 · R3-06 · Fix · Low · Open** (R2R-18)

> **Issue (test steps):** "Test the printing/PDF export buttons" doesn't name the reports or formats.
>
> **Ask:** Please test PDF and Excel export of the reports listed in R3-04.

## R4 Budgets tab

Nothing to paste here. Covered by Review Notes note 12.

## R5 Bank & Cards tab

**P10 · R5-01 · Fix · Medium · Open** (R2R-05)

> **Issue (scenario):** This says bank feeds must be tested in production, but I10 is testing the BofA feed in the sandbox. R5-01 and R5-02 also largely repeat each other.
>
> **Ask:** Please agree with us whether bank feeds are tested in the sandbox or in production, and merge R5-01 and R5-02 into one test per bank (BofA and JPMC).

**P11 · R5-02 · Fix · Medium · Open** (R2R-05)

> **Issue (test data):** The ending balance of 5000 is a made-up figure, so the reconciliation doesn't prove anything. The date format is the Australian DD/MM/YYYY.
>
> **Ask:** Please use a real statement period and its ending balance, and US date format. See R5-01 about merging the two tests.

**P12 · R5-03 · Confirm · Medium · Open** (R2R-06)

> **Issue (test steps):** The test assumes card spend arrives as bill payments made by credit card, and it doesn't name the card account. MinIO's card spend comes from Ramp. The sandbox is connected to a Ramp demo instance with stock transactions, so there's no real card statement to reconcile against.
>
> **Ask:** Please name the Ramp card liability account, and reconcile it for a test period against the demo instance's transaction report (see I8-11). The point is to show that what Ramp synced agrees with the NetSuite balance.

## R6 Journals & Amort tab

**P10 · R6-01 · Fix · Medium · Open** (R2R-08)

> **Issue (test data, test steps, expected result):** "Cash at Bank" isn't a MinIO account, and JE approval, which MinIO needs, isn't tested. Step 3's note and expected result say Defer Entry delays the journal itself. As we understand it, the journal posts on its own date, and Defer Entry delays creating the reversing entry until the reversal date.
>
> **Ask:** Please use a MinIO account, and add the JE approval workflow (approver and limit) and a JE CSV import. Please correct step 3's expected result: the journal posts on its date, and the reversing entry is created on the reversal date rather than when the journal is saved.

**P11 · R6-02 · Fix · Medium · Open** (R2R-10)

> **Issue (scenario, test data):** MinIO will allocate costs by headcount, with headcount coming from Rippling. The test uses "9952 Headcount" from another client's template, marks the dynamic allocation (step 4) as optional, and doesn't show how headcount gets into NetSuite.
>
> **Ask:** Please make step 4 required and use MinIO's headcount statistical account. Please add a step that brings headcount in from Rippling by department, through the integration or a statistical journal import. The expected result should show the allocation journal splitting cost in proportion to that headcount.

**P12 · R6-03 · Gap · Medium · Open** (R2R-09)

> **Issue (expected result):** "All required scenarios" isn't defined, so the tester can't tell whether a template is missing.
>
> **Ask:** Please list the expected templates, based on MinIO's prepaid scenarios from the prepaids discussion, including the templates selected in Ramp.

**P13 · R6-04 · Fix · High · Open** (R2R-07)

> **Issue (test steps, expected result):** The test contradicts itself. The template is named "12 month SL Amortisation" with period 12, but the step says it amortizes over 2 months, and the expected result looks for "2 month SL Amortisation". A tester following it exactly will fail it.
>
> **Ask:** Please make it 12 months throughout.

**P14 · R6-05 · Gap · Medium · Open** (R2R-09)

> **Issue (test steps):** The R6 scope includes Ramp amortization templates, but no step starts in Ramp, so the Ramp-to-NetSuite path isn't tested.
>
> **Ask:** Please run this test on a prepaid bill coded in Ramp with an amortization template, through to the NetSuite schedule and the monthly journal.

## R7 Fixed Assets tab

The tab-wide point is Review Notes note 13. Points on single tests:

**P21 · R7-12 · Fix · Low · Open** (R2R-13)

> **Issue (test steps, R7-12 to R7-15):** These tests buy, receive, bill and pay for an asset in NetSuite. MinIO buys through Ramp, so this path won't be used.
>
> **Ask:** Please replace them with a Ramp bill coded to the fixed asset account that produces an asset proposal in NetSuite.

**P33 · R7-24 · Fix · Low · Open** (R2R-14)

> **Issue (scenario):** This is the same test as R7-08 (Build Compound Asset).
>
> **Ask:** Please remove one, or mark both N/A if compound assets aren't used.

**P37 · R7-28 · Gap · Medium · Open** (R2R-15)

> **Issue (test data, expected result):** "Asset successfully depreciated" doesn't say what the depreciation should be, and only a US asset is tested.
>
> **Ask:** Please give the test asset's cost, life, method and start date, and the accounts and period the journal should post to. Please also depreciate an India or Singapore asset in local currency.

**P50 · R7-41 · Gap · Medium · Open** (R2R-12)

> **Issue (expected result):** "Fixed Asset record successfully imported" doesn't check any values. The mid-life import is how the asset register will come in at cutover.
>
> **Ask:** Please import a test file of part-depreciated assets, and check that cost, accumulated depreciation, net book value and remaining life match the file, and that the next depreciation run continues from there.

**P51 and P52 · R7-42, R7-43 · Fix · Low · Open** (R2R-12)

> **Issue (expected result):** These tests only export a saved search, so there's nothing to pass or fail.
>
> **Ask:** Please fold them into the import check in R7-41, or say what the export is compared to.
