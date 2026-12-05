# Procure to Pay

`MinIO_Procure_to_Pay_Test_Scripts_UAT.xlsx`: 13 tests on two tabs. SOA owners Tristan / Josh, MinIO owner Richard.

MinIO's path is Ramp for purchase requests, POs, vendor bills and card purchases, and Navan for hotels and flights (and possibly rental cars and trains). NetSuite is used on its own only for an emergency vendor bill process. The workbook tests most steps in both Ramp and NetSuite, and stops at the bill. Payment, and Ramp and NetSuite agreeing on what's paid, aren't tested. The sandbox is connected to a Ramp demo instance with stock transactions.

Snippets go in column P (Comments) on the test's row, in the AC Response column on Review Notes, or in a new row on Review Notes. Each one says what the issue is and what we're asking SOA to do.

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

> Agree, and this is the top priority. Please test each payment path: Ramp Bill Pay for US vendors, FISPAN-JPMC for India and Singapore, and BofA (out of scope per the Nov 10 email). Please also test that a bill paid in one system shows as paid in the other, including emergency bills entered in NetSuite, so nothing is paid twice.

**Reply to note 2 · Open**

> Agree. The vendor load set 1099 Eligible from Sage, and Ramp holds the tax classification. The test should check that 1099 status syncs from Ramp, and that the 1099 report picks up the right vendors and amounts.

**New rows**

Add as notes 8 to 10, after note 7.

| **#** | **Test ID / Area** | **Type** | **Observation** |
|---|---|---|---|
| **8** | P1 (new) | Gap | Snippet P2P-03 below |
| **9** | P2 (new) | Gap | Snippet P2P-06 below |
| **10** | P2 (new) | Gap | Snippet P2P-07 below |

**Note 8 · P1 (new) · Gap · Medium · Open** (P2P-03)

> **Issue:** Every vendor in the vendor load is under MinIO, Inc., but FISPAN pays India and Singapore vendors from those subsidiaries (I9-06, I9-07). No test shows how a vendor for MinIO Pvt. Ltd. or MinIO Singapore Pte. Ltd. is set up.
>
> **Ask:** Please add a vendor test for each of the two subsidiaries, showing where the vendor is created (a Ramp entity or NetSuite) and that it has the right subsidiary and currency.

**Note 9 · P2 (new) · Gap · Medium · Open** (P2P-06)

> **Issue:** Nothing tests that a bill can't be entered twice. With an emergency bill process in NetSuite alongside Ramp, the same invoice could come in both ways.
>
> **Ask:** Please add two tests: the same vendor and reference number entered twice in NetSuite (duplicate number warning), and an emergency bill entered in NetSuite that later also comes through Ramp.

**Note 10 · P2 (new) · Gap · Medium · Open** (P2P-07)

> **Issue:** Every P2P test runs in MinIO, Inc. MinIO Pvt. Ltd. (INR) and MinIO Singapore Pte. Ltd. (SGD) also buy, and nothing tests their bills or foreign currency.
>
> **Ask:** Please add a bill, a vendor credit and a payment in each of the two subsidiaries, including a bill paid at a different exchange rate, so the realized gain or loss can be checked.

## P1 Vendors tab

**P10 · P1-01 · Fix · Medium · Open** (P2P-02)

> **Issue (expected result):** "Vendor Synced into NetSuite with correct information" doesn't say which fields to check. Nothing tests that inactive or existing vendors are handled correctly.
>
> **Ask:** Please list the fields to check after the sync: subsidiary, 1099 eligibility, terms, category, expense account and currency. Please also add two checks: a vendor marked Inactive in Ramp isn't synced, and a vendor that already exists in NetSuite is matched rather than created again.

**P11 · P1-02 · Fix · High · Open** (P2P-01)

> **Issue (scenario):** Vendors are created in Ramp and sync to NetSuite. A vendor created directly in NetSuite can't be approved or paid in Ramp, and would be duplicated if it's later added there.
>
> **Ask:** Please mark this test N/A, unless the emergency vendor bill process needs a vendor that isn't in Ramp yet. If it does, please test that case, including how the vendor is then added to Ramp without a duplicate.

## P2 Procure to Pay tab

**P10 · P2-01 · Fix · Medium · Open** (P2P-08)

> **Issue (expected result):** "Purchase Order is synced to NetSuite" doesn't say what to check. Approval happens in Ramp, and the demo instance doesn't have MinIO's approval policy.
>
> **Ask:** Please list what the synced PO should show: vendor, subsidiary, account, department, location and amount, all matching Ramp. Please also check that a PO still pending approval, or rejected, in Ramp doesn't sync.

**P11 · P2-02 · Fix · Medium · Open** (P2P-04)

> **Issue (scenario):** POs come from Ramp. Entering a PO directly in NetSuite isn't part of MinIO's process.
>
> **Ask:** Please mark this test N/A.

**P12 · P2-03 · Fix · Medium · Open** (P2P-04)

> **Issue (scenario):** POs are approved in Ramp, so a NetSuite PO approval won't be used.
>
> **Ask:** Please mark this test N/A, and cover approval in P2-01.

**P13 · P2-04 · Confirm · Low · Open** (P2P-04)

> **Issue (scenario):** Most of MinIO's spend is software and services, and we haven't confirmed whether receipts will be recorded in Ramp.
>
> **Ask:** We'll confirm whether receipts will be used. If they are, please say what the synced receipt should show in NetSuite. If not, please mark this test N/A.

**P14 · P2-05 · Fix · Medium · Open** (P2P-04)

> **Issue (scenario):** Receipts aren't entered in NetSuite in MinIO's process.
>
> **Ask:** Please mark this test N/A.

**P15 · P2-06 · Fix · Medium · Open** (X-06)

> **Issue (expected result):** "Vendor bill is synced to NetSuite" doesn't say what to check.
>
> **Ask:** Please list what the synced bill should show: linked to the PO, with vendor, subsidiary, invoice number, dates, account, department, location and amount matching Ramp. The PO's status should change to billed.

**P16 · P2-07 · Fix · Medium · Open** (X-06, P2P-09)

> **Issue (expected result):** "Vendor bill is synced to NetSuite" doesn't say what to check. The scenario name has a typo ("Standaralone").
>
> **Ask:** Please list what the synced bill should show: vendor, subsidiary, invoice number, dates, account, department, location, amount and the invoice attachment, all matching Ramp. Please also correct the typo.

**P17 · P2-08 · Fix · High · Open** (P2P-05)

> **Issue (scenario, test steps):** NetSuite-only bills are meant only for the emergency process, but the test reads as a normal way to enter bills. Step 3 uses Ramp navigation (Bill Pay > Bills > For Approval) in a NetSuite test. Nothing shows the bill reaching Ramp, so it could be paid twice.
>
> **Ask:** Please make this the emergency vendor bill test: who may use the process and when, the NetSuite approval steps and limits, and that the person who entered the bill can't approve it. Please also show how the bill and its payment are reflected in Ramp.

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
