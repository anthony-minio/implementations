# Record to Report

`MinIO_Record_to_Report_Test_Scripts_UAT.xlsx`: 66 tests on seven tabs. SOA owner Danna Bandales, MinIO owner Anthony C.

This workbook has the most template content from other clients. Fixed assets have 45 of the 66 tests, while MinIO's monthly close across three subsidiaries has one generic test. The fiscal year finding is the one that is hard to undo after go-live.

## Review Notes tab

| **#** | **SOA note** | **Our reply** |
|---|---|---|
| **1** | Rewrite intercompany with MinIO entities | Agree. Snippet below |
| **2** | BAS doesn't apply | Agree, mark it N/A |
| **3** | Tax reporting periods with Avalara | Depends on India and Singapore tax. Snippet below |
| **4** | FF PRM role | Agree |
| **5** | Compound asset has no expected result | Agree. Snippet below |
| **6** | Multi-Book depends on the change order | Agree |
| **7** | Lease accounting in scope? | MinIO accounting to answer. Snippet below |
| **8** | Fixed asset roll-forward search | Agree |
| **9** | JE approval, year-end period, IC accounts, monthly TB | Agree, all needed before UAT |
| **10** | Amortisation spelling | Agree, along with the other template wording |

**Reply to note 1**

> Agree. Please use MinIO, Inc., MinIO Pvt. Ltd. and MinIO Singapore Pte. Ltd. We have three subsidiaries on record, so please confirm the Saudi Arabia entity. Please keep invoice and bill pairing only if MinIO bills between entities.

**Reply to note 3**

> If India or Singapore GST is filed from NetSuite, tax periods are needed. If it's handled outside NetSuite, please mark R3-03 N/A. See our comment on R3.

**Reply to note 5**

> Agree. R7-24 is the same test, so please remove one. Likely N/A unless MinIO uses compound assets.

**Reply to note 7**

> MinIO accounting will confirm whether there are leases under ASC 842, and whether they'll be tracked in NetSuite. Until then, please treat R7-34 to R7-38 as pending.

## R1 Setup & Config tab

**R2R-02 · R1-01, R1-02 · Fix · Medium · Open**

> Please name the approved source for each check:
>
> - three subsidiaries with base currencies USD, INR and SGD;
> - departments per the signed-off department update;
> - classes License, Support, Training and Professional Services;
> - the final chart of accounts;
> - whether an elimination subsidiary is needed.

Also post X-08 (foreign currency) here.

## R2 Intercompany tab

Covered by the reply to Review Note 1.

## R3 Period Close tab

**R2R-01 · R3-02, R3-03 · Fix · High · Open**

Check before posting: confirm the fiscal year with Finance.

> Both tests use "standard for Australia", with the year starting in July. MinIO's fiscal year starts February 1. Please change First Fiscal Month to February, and confirm the sandbox's accounting periods follow the same calendar before any UAT transactions are entered.

**R2R-03 · R3 (new test) · Gap · High · Open**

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

**R2R-04 · R3-01 · Fix · Medium · Open**

> Please replace "Create Debtors Tax Invoice" with the MinIO invoice form. Please also state, by role, who may post to a closed period and who is blocked.

**R2R-17 · R3-03 (and new tests) · Confirm · Medium · Open**

> Will India GST and TDS and Singapore GST be handled in NetSuite or by the local accountants? If in NetSuite, please add tests. If outside, please mark R3-03 N/A.

**R2R-18 · R3-04, R3-06 · Fix · Medium · Open**

> Please list the reports to verify, each checked against figures from the test transactions:
>
> - trial balance, consolidated and by subsidiary;
> - P&L by department;
> - balance sheet;
> - deferred revenue roll-forward;
> - intercompany balances;
> - PDF and Excel exports of each.

## R4 Budgets tab

**R2R-16 · R4-01 to R4-03 · Confirm · Medium · Open**

> Will MinIO keep budgets in NetSuite? If so, please include department and class in the import and test budget versus actual by department. If not, please mark R4 N/A or reduce it.

## R5 Bank & Cards tab

**R2R-05 · R5-01, R5-02 · Fix · Medium · Open**

> R5-01 says bank feeds must be tested in production, but I10 tests the BofA feed in the sandbox. Please agree which applies, and merge R5-01 and R5-02 into one test per bank (BofA, JPMC). Please use a real statement period and ending balance instead of "5000", and US date format.

**R2R-06 · R5-03 · Confirm · Medium · Open**

> We expect the card reconciliation to be the Ramp card liability account against the Ramp statement (see I8-11). Please name the account. The note about bill payments made by credit card doesn't fit how Ramp spend arrives.

## R6 Journals & Amort tab

**R2R-07 · R6-04 · Fix · High · Open**

> This test contradicts itself. The template is named "12 month SL Amortisation" with period 12, but the step says it amortizes over 2 months, and the expected result looks for "2 month SL Amortisation". Please make it 12 months throughout.

**R2R-08 · R6-01 · Fix · Medium · Open**

> Please replace "Cash at Bank" with a MinIO account. Please also add the JE approval workflow (approver and limit) and a JE CSV import. Please drop the deferred journal unless MinIO will use it, and keep the reversing journal.

**R2R-09 · R6-03 to R6-05 · Gap · Medium · Open**

> The scope lists Ramp amortization templates, but no step uses Ramp. Please test a prepaid bill coded in Ramp with an amortization template, through to the schedule and the monthly amortization journal in NetSuite.

**R2R-10 · R6-02 · Confirm · Low · Open**

> Does MinIO allocate costs by statistical account? "9952 Headcount" comes from the template. If MinIO doesn't, please mark R6-02 N/A. If it does, where does headcount come from: Rippling?

## R7 Fixed Assets tab

**R2R-11 · R7 (whole tab) · Confirm · High · Open**

> 45 fixed asset tests is more than MinIO's asset register needs. We suggest a core set: setup, an asset from a Ramp bill through proposal, depreciation, write-off, the roll-forward and register reports, and the mid-life import. Please mark these N/A unless MinIO confirms they're needed:
>
> - inventory item (R7-09);
> - compound assets (R7-08, R7-24);
> - revaluation (R7-30), since US GAAP allows impairment write-downs only;
> - leases (R7-34 to R7-38);
> - Multi-Book (R7-44, R7-45);
> - alternate methods (R7-07, R7-29), unless tax depreciation is kept in NetSuite.

**R2R-12 · R7-41 to R7-43 · Gap · High · Open**

> The mid-life import is the fixed asset test that matters most at cutover, but R7-42 and R7-43 only export searches. Please make the expected result a tie-out to the Sage register: cost, accumulated depreciation, net book value and remaining life by asset, totals by asset type and subsidiary agreeing with the opening TB, and the first depreciation run matching Sage.

**R2R-13 · R7-12 to R7-15 · Fix · Low · Open**

> MinIO buys through Ramp. Please replace the NetSuite PO, receipt, bill and payment with a Ramp bill coded to the fixed asset account that produces an asset proposal in NetSuite.

**R2R-14 · R7-08, R7-24 · Fix · Low · Open**

> R7-08 and R7-24 are the same test (Build Compound Asset). Please remove one.

**R2R-15 · R7-28 · Gap · Medium · Open**

> Please state the expected depreciation for a test asset (cost, life, method, start date), plus the journal's accounts and period. Please also test an asset in India or Singapore, in local currency.
