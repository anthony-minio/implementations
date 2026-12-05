# Procure to Pay

`MinIO_Procure_to_Pay_Test_Scripts_UAT.xlsx`: 13 tests on two tabs. SOA owners Tristan / Josh, MinIO owner Richard.

MinIO's path is Ramp for purchase requests, POs, vendor bills and card purchases, and Navan for hotels and flights (and possibly rental cars and trains). NetSuite is used on its own only for an emergency vendor bill process. The workbook tests most steps in both Ramp and NetSuite, and stops at the bill. Payment, and Ramp and NetSuite agreeing on what's paid, aren't tested. The sandbox is connected to a Ramp demo instance with stock transactions.

Snippets go in column P (Comments) on the test's row, in the AC Response column on Review Notes, or in a new row on Review Notes. India and Singapore are accounted for in a separate ERP, so the comments cover MinIO, Inc. only. Each one says what the issue is and what we're asking SOA to do.

## Review Notes tab

Replies for the **AC Response** column:

| **Note** | **SOA note** | **Reply** |
|---|---|---|
| **1** | Bill payment, FISPAN and Ramp tests | Snippet below |
| **2** | 1099 vendors and reporting | Snippet below |
| **3** | Ramp card, amortization and fixed asset coding | Agree. Card is covered in I8-07. Amortization and fixed asset coding are in our R2R comments on R6-05 and R7-12 |
| **4** | PO roles and approval limits | POs are approved in Ramp, so P2-03 can be N/A. See our comment on P2-03 |
| **5** | Rename the P2-05 step | No longer needed: receipts aren't entered in NetSuite, so P2-05 can be N/A |
| **6** | IDs renumbered | Noted |
| **7** | Status mapped to Not Run | Noted |

**Reply to note 1 · Open**

> Agree, and this is the top priority. Please test each payment path: Ramp Bill Pay, FISPAN-JPMC where it's in scope (see our I9 comments), and BofA (out of scope per the Nov 10 email). Please also test that a bill paid in one system shows as paid in the other, including emergency bills entered in NetSuite, so nothing is paid twice.

**Reply to note 2 · Open**

> Agree. The vendor load set 1099 Eligible from Sage, and Ramp holds the tax classification. The test should check that 1099 status syncs from Ramp, and that the 1099 report picks up the right vendors and amounts.

**New row**

Add as note 8, after note 7.

| **#** | **Test ID / Area** | **Type** | **Observation** |
|---|---|---|---|
| **8** | P2 (new) | Gap | Snippet P2P-06 below |

**Note 8 · P2 (new) · Gap · Medium · Open** (P2P-06)

> **Issue:** Nothing tests that the same invoice can't be recorded twice. Ramp's documentation says it won't import a NetSuite bill if a bill with the same vendor and invoice number already exists in Ramp. NetSuite's Duplicate Number Warnings warns a user entering a bill on screen. As we understand it, neither stops a bill created in Ramp from syncing to NetSuite when the same invoice was already entered there as an emergency bill and paid before Ramp imported it.
>
> **Ask:** Please test both checks: the same vendor and reference number entered twice in NetSuite, and an emergency bill whose invoice already exists in Ramp (Ramp should refuse the import). For the remaining case, please say how it's caught, for example a saved search of bills with the same vendor and reference number, reviewed as part of the emergency process.

## P1 Vendors tab

**P10 · P1-01 · Fix · Medium · Open** (P2P-02)

> **Issue (expected result):** "Vendor Synced into NetSuite with correct information" doesn't say which fields to check. Nothing tests that a vendor marked Inactive in Ramp is kept out of the sync.
>
> **Ask:** Please list the fields to check after the sync: subsidiary, 1099 eligibility, terms, category, expense account and currency. Please also check that a vendor marked Inactive in Ramp isn't synced.

**P11 · P1-02 · Fix · Medium · Open** (P2P-01)

> **Issue (scenario, expected result):** MinIO creates vendors in Ramp. A vendor would only be created in NetSuite for an emergency bill. The test doesn't show what happens next in Ramp. Ramp's documentation describes two outcomes. If Ramp's vendor import from NetSuite is on, the vendor is brought into Ramp and linked. If not, creating the same vendor in Ramp later fails to sync, because NetSuite requires unique vendor names, and has to be resolved by linking the Ramp vendor to the NetSuite one. A slightly different name could create a second vendor record instead.
>
> **Ask:** Please limit this test to the emergency case and extend it: create the vendor in NetSuite, enter and pay an emergency bill, then check the vendor in Ramp. Please confirm whether vendor import will be on (Ramp requires it for bill import, see P2-08) and make the expected result match: either the vendor appears in Ramp once after the next refresh, or the sync error is resolved by linking, leaving one vendor record.

## P2 Procure to Pay tab

**P10 · P2-01 · Fix · Medium · Open** (P2P-08)

> **Issue (expected result):** "Purchase Order is synced to NetSuite" doesn't say what to check, and nothing checks that the NetSuite PO can be traced back to Ramp. Ramp's documentation says the Ramp PO number carries over as the NetSuite PO number only if Allow Override is on for PO numbers, and doesn't describe a link back to the PO in Ramp. Approval happens in Ramp, and the demo instance doesn't have MinIO's approval policy.
>
> **Ask:** Please list what the synced PO should show: the Ramp PO number as the NetSuite PO number, with vendor, subsidiary, account, department, location and amount all matching Ramp. Please show how a user gets from the NetSuite PO back to the PO in Ramp; if the sync can't carry a link, please propose one, for example a custom field. Please also check that a PO still pending approval, or rejected, in Ramp doesn't sync.

**P11 · P2-02 · Fix · Medium · Open** (P2P-04)

> **Issue (scenario):** POs come from Ramp. Entering a PO directly in NetSuite isn't part of MinIO's process.
>
> **Ask:** Please mark this test N/A.

**P12 · P2-03 · Fix · Medium · Open** (P2P-04)

> **Issue (scenario):** POs are approved in Ramp, so a NetSuite PO approval won't be used.
>
> **Ask:** Please mark this test N/A, and cover approval in P2-01.

**P13 · P2-04 · Confirm · Low · Open** (P2P-04)

> **Issue (scenario):** Most of MinIO's spend is software and services, and we haven't confirmed whether receipts will be recorded in Ramp. Ramp's documentation says a bill matched to a PO that's still pending receipt in NetSuite fails to sync unless NetSuite's Bill in Advance of Receipt preference is on.
>
> **Ask:** We'll confirm whether receipts will be used. If they are, please say what the synced receipt should show in NetSuite. If not, please mark this test N/A and confirm Bill in Advance of Receipt is on, so PO-matched bills (P2-06) can sync.

**P14 · P2-05 · Fix · Medium · Open** (P2P-04)

> **Issue (scenario):** Receipts aren't entered in NetSuite in MinIO's process.
>
> **Ask:** Please mark this test N/A.

**P15 · P2-06 · Fix · Medium · Open** (X-06)

> **Issue (expected result):** "Vendor bill is synced to NetSuite" doesn't say what to check, and nothing checks that the NetSuite bill can be traced back to Ramp. Ramp's documentation doesn't describe a link back to the Ramp bill, or the invoice file, on the NetSuite bill.
>
> **Ask:** Please list what the synced bill should show: posted against the NetSuite PO, with vendor, subsidiary, invoice number, dates, account, department, location and amount matching Ramp, and the PO's status changing to billed. Please show how a user gets from the NetSuite bill back to the bill and invoice in Ramp; if the sync can't carry a link, please propose one.

**P16 · P2-07 · Fix · Medium · Open** (X-06, P2P-09)

> **Issue (expected result):** "Vendor bill is synced to NetSuite" doesn't say what to check, and nothing checks that the NetSuite bill can be traced back to Ramp. Ramp's documentation doesn't describe a link back to the Ramp bill, or the invoice file, on the NetSuite bill. The scenario name has a typo ("Standaralone").
>
> **Ask:** Please list what the synced bill should show: vendor, subsidiary, invoice number, dates, account, department, location and amount, all matching Ramp. Please show how a user gets from the NetSuite bill back to the bill and invoice in Ramp; if the sync can't carry a link, please propose one. Please also correct the typo.

**P17 · P2-08 · Fix · High · Open** (P2P-05)

> **Issue (scenario, test steps):** NetSuite-only bills are meant only for the emergency process, but the test reads as a normal way to enter bills. Step 3 uses Ramp navigation (Bill Pay > Bills > For Approval) in a NetSuite test. Ramp's documentation says that once bill import is turned on, Ramp imports open NetSuite bills (daily, on sign-in or on refresh) and marks them Paid when they're paid in NetSuite. It won't import a bill that's already paid. An emergency bill paid before Ramp imports it could be paid again from Ramp, or entered in Ramp and synced back as a second bill.
>
> **Ask:** Please make this the emergency vendor bill test: who may use the process and when, the NetSuite approval steps and limits, and that the person who entered the bill can't approve it. Please confirm whether Ramp's bill import will be turned on, and test the sequence: enter the bill in NetSuite, refresh the import in Ramp, pay it in NetSuite, and check that Ramp shows it as Paid. Imported bills skip Ramp's approval policy unless "Require approvals for imported bills" is set, so please say which applies.

**P18 · P2-09 · Fix · Medium · Open** (X-06, P2P-09)

> **Issue (expected result):** "Vendor Credit is synced to NetSuite" doesn't say what to check, or whether the credit is applied. Step 3 has a typo ("NetSutie").
>
> **Ask:** Please check that the credit syncs with the vendor, account, department and amount matching Ramp, and that it's applied to the bill chosen in Ramp, reducing its balance in NetSuite. Please also correct the typo.

**P19 · P2-10 · Fix · Medium · Open** (P2P-04)

> **Issue (scenario):** Vendor credits come from Ramp. Creating a credit directly in NetSuite isn't part of MinIO's process.
>
> **Ask:** Please mark this test N/A.

**P20 · P2-11 · Fix · Low · Open** (P2P-09)

> **Issue (test steps, expected result):** Step 2 includes Inventory/Items reports, which MinIO doesn't use. "Report format is as expected" doesn't say which reports or what's expected. Step 3 prints POs and item receipts from NetSuite, which come from Ramp.
>
> **Ask:** Please list the reports: A/P aging by subsidiary, vendor balances, open POs and the 1099 report, each checked against the test transactions. Please print only documents MinIO will produce from NetSuite.
