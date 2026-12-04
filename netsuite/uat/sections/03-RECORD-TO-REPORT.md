# Record to Report

`MinIO_Record_to_Report_Test_Scripts_UAT.xlsx`: 66 tests on seven tabs. SOA owner Danna Bandales, MinIO owner Anthony C.

This workbook has the most template content from other clients. Fixed assets have 45 of the 66 tests, while MinIO's monthly close across three subsidiaries has one generic test. The fiscal year finding is the one that is hard to undo after go-live.

Each snippet below names the cell to paste it into:

- **Column P (Comments)** on a test tab, for a point about that test. Rows start at 10, in test order: R1-01 is row 10, R1-02 row 11, and so on.
- **Column H on Review Notes**, for our reply to one of SOA's notes. Add the heading **MinIO response** in H3 first.
- **A new row on Review Notes**, for a new test or a point about a whole tab. Fill in B (Test ID / Area), C (Type) and D (Observation) as given.

## Review Notes tab

Add **MinIO response** in H3, then:

| **Cell** | **SOA note** | **Our reply** |
|---|---|---|
| **H4** | 1. Rewrite intercompany with MinIO entities | Snippet below |
| **H5** | 2. BAS doesn't apply | Agree. Please mark R3-05 N/A |
| **H6** | 3. Tax reporting periods with Avalara | Snippet below |
| **H7** | 4. FF PRM role | Agree |
| **H8** | 5. Compound asset has no expected result | Snippet below |
| **H9** | 6. Multi-Book depends on the change order | Agree |
| **H10** | 7. Lease accounting in scope? | Snippet below |
| **H11** | 8. Fixed asset roll-forward search | Agree |
| **H12** | 9. JE approval, year-end period, IC accounts, monthly TB | Agree. All four are needed before UAT |
| **H13** | 10. Amortisation spelling | Agree |

**H4 · Reply to note 1**

> Agree. Please use MinIO, Inc., MinIO Pvt. Ltd. and MinIO Singapore Pte. Ltd. Saudi Arabia is planned but not set up yet, so UAT covers the three current subsidiaries. Please keep invoice and bill pairing only if MinIO bills between entities.

**H6 · Reply to note 3**

> Tax periods are needed only if India or Singapore GST is filed from NetSuite. See our comment on R3-03.

**H8 · Reply to note 5**

> Agree. R7-24 is the same test, so please remove one. Likely N/A unless MinIO uses compound assets.

**H10 · Reply to note 7**

> MinIO accounting will confirm whether there are leases under ASC 842, and whether they'll be tracked in NetSuite. Until then, please treat R7-34 to R7-38 as pending.

**New rows (A14 onward)**

| **Row** | **B (Test ID / Area)** | **C (Type)** | **D (Observation)** |
|---|---|---|---|
| **14** | R3 (new) | Gap | Snippet R2R-03 below |
| **15** | R4 | Confirm | Snippet R2R-16 below |
| **16** | R7 | Confirm | Snippet R2R-11 below |

**D14 · R3 (new) · Gap · High · Open** (R2R-03)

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

**D15 · R4 · Confirm · Medium · Open** (R2R-16)

> Will MinIO keep budgets in NetSuite? If so, please include department and class in the import and test budget versus actual by department. If not, please mark R4 N/A or reduce it.

**D16 · R7 · Confirm · High · Open** (R2R-11)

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

> Please list the expected values to check against: MinIO, Inc. (USD), MinIO Pvt. Ltd. (INR) and MinIO Singapore Pte. Ltd. (SGD); departments per the signed-off department update; and classes License, Support, Training and Professional Services. Is an elimination subsidiary needed? Will MinIO use Locations? If not, please drop the Locations check.

**P11 · R1-02 · Fix · Medium · Open** (R2R-02)

> Please check against the final chart of accounts, and confirm the accounting periods follow MinIO's fiscal year, which starts February 1 (see R3-02). Please also name the intercompany accounts, customers and vendors expected, rather than "if applicable".

Check before posting: confirm the fiscal year with Finance.

**P12 · R1-03 · Gap · Medium · Open** (X-08)

> Please name the currencies that update automatically, and add the period-end side for INR and SGD: revaluation of open foreign-currency balances, consolidated exchange rates and the cumulative translation adjustment.

## R2 Intercompany tab

Nothing to paste here. R2-01 is covered by the reply to Review Note 1 (H4).

## R3 Period Close tab

**P10 · R3-01 · Fix · Medium · Open** (R2R-04)

> Please replace "Create Debtors Tax Invoice" with the MinIO invoice form. Please also state, by role, who may post to a closed period and who is blocked.

**P11 · R3-02 · Fix · High · Open** (R2R-01)

Check before posting: confirm the fiscal year with Finance.

> This uses "standard for Australia", with the year starting in July. MinIO's fiscal year starts February 1. Please change First Fiscal Month to February, and confirm the sandbox's accounting periods follow the same calendar before any UAT transactions are entered.

**P12 · R3-03 · Confirm · Medium · Open** (R2R-01, R2R-17)

> As in R3-02, MinIO's fiscal year starts February 1, not July. Tax periods are needed only if India or Singapore GST is filed from NetSuite. Will India GST and TDS and Singapore GST be handled in NetSuite or by the local accountants? If outside NetSuite, please mark this test N/A.

**P13 · R3-04 · Fix · Medium · Open** (R2R-18)

> Please list the reports to verify, each checked against the test transactions: trial balance (consolidated and by subsidiary), P&L by department, balance sheet, deferred revenue roll-forward and intercompany balances.

**P15 · R3-06 · Fix · Low · Open** (R2R-18)

> Please test PDF and Excel export of the reports listed in R3-04.

## R4 Budgets tab

Nothing to paste here. Covered by the new Review Notes row (D15).

## R5 Bank & Cards tab

**P10 · R5-01 · Fix · Medium · Open** (R2R-05)

> This says bank feeds must be tested in production, but I10 is testing the BofA feed in the sandbox. Please agree which applies. R5-01 and R5-02 largely repeat each other, so please merge them into one test per bank (BofA and JPMC).

**P11 · R5-02 · Fix · Medium · Open** (R2R-05)

> Please use a real statement period and its ending balance instead of 5000, and US date format rather than DD/MM/YYYY. See R5-01 about merging the two tests.

**P12 · R5-03 · Confirm · Medium · Open** (R2R-06)

> We expect this to be the Ramp card liability account, reconciled to the Ramp statement (see I8-11). Please name the account. The note about bill payments made by credit card doesn't fit how Ramp spend arrives.

## R6 Journals & Amort tab

**P10 · R6-01 · Fix · Medium · Open** (R2R-08)

> Please replace "Cash at Bank" with a MinIO account, and add the JE approval workflow (approver and limit) and a JE CSV import. Please drop the deferred journal unless MinIO will use it, and keep the reversing journal.

**P11 · R6-02 · Confirm · Low · Open** (R2R-10)

> Does MinIO allocate costs by statistical account? "9952 Headcount" comes from the template. If MinIO doesn't, please mark this N/A. If it does, where does headcount come from: Rippling?

**P12 · R6-03 · Gap · Medium · Open** (R2R-09)

> Please check the template list against MinIO's prepaid scenarios from the prepaids discussion, including the templates selected in Ramp.

**P13 · R6-04 · Fix · High · Open** (R2R-07)

> This test contradicts itself. The template is named "12 month SL Amortisation" with period 12, but the step says it amortizes over 2 months, and the expected result looks for "2 month SL Amortisation". Please make it 12 months throughout.

**P14 · R6-05 · Gap · Medium · Open** (R2R-09)

> Please run this on a prepaid bill coded in Ramp with an amortization template, so the test covers Ramp through to the NetSuite schedule and the monthly journal.

## R7 Fixed Assets tab

The tab-wide point is on Review Notes (D16). Points on single tests:

**P21 · R7-12 · Fix · Low · Open** (R2R-13)

> Applies to R7-12 to R7-15. MinIO buys through Ramp. Please replace the NetSuite PO, receipt, bill and payment with a Ramp bill coded to the fixed asset account that produces an asset proposal in NetSuite.

**P33 · R7-24 · Fix · Low · Open** (R2R-14)

> Same test as R7-08 (Build Compound Asset). Please remove one.

**P37 · R7-28 · Gap · Medium · Open** (R2R-15)

> Please give the test asset's cost, life, method and start date, and the accounts and period the depreciation journal should post to. Please also test an asset in India or Singapore, in local currency.

**P50 · R7-41 · Gap · Medium · Open** (R2R-12)

> The mid-life import is how the asset register will come in at cutover. Please import a test file of part-depreciated assets, and check that cost, accumulated depreciation, net book value and remaining life match the file, and that the next depreciation run continues from there.

**P51 and P52 · R7-42, R7-43 · Fix · Low · Open** (R2R-12)

> This only exports a saved search, so there's nothing to pass or fail. Please fold it into the import check in R7-41, or say what the export is compared to.
