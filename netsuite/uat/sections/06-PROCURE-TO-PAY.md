# Procure to Pay

`MinIO_Procure_to_Pay_Test_Scripts_UAT.xlsx`: 13 tests on two tabs. SOA owners Tristan / Josh, MinIO owner Richard.

Most steps are tested twice, once in Ramp and once in NetSuite. MinIO's path is Ramp for purchase requests, POs, vendor bills and card purchases, with NetSuite used only for an emergency vendor bill process. The workbook also stops at the bill: payment, and Ramp and NetSuite agreeing on what's paid, aren't tested.

## Review Notes tab

| **#** | **SOA note** | **Our reply** |
|---|---|---|
| **1** | Bill payment, FISPAN and Ramp tests | Agree, top priority. Snippet below |
| **2** | 1099 vendors and reporting | Agree. Snippet below |
| **3** | Ramp card, amortization and fixed asset coding | Agree. Card is covered in I8-07 |
| **4** | PO roles and approval limits | Agree |
| **5** | Rename the P2-05 step | Agree |
| **6** | IDs renumbered | Noted |
| **7** | Status mapped to Not Run | Noted |

**Reply to note 1**

> Agree, this is the top priority. Please test each payment path: Ramp Bill Pay for US vendors, FISPAN-JPMC for India and Singapore, and BofA (out of scope per the Nov 10 email). Please also test that a bill paid in one system shows as paid in the other, including emergency bills entered in NetSuite, so nothing is paid twice.

**Reply to note 2**

> Agree. The vendor load set 1099 Eligible from Sage, and Ramp holds the tax classification. The test should check that 1099 status syncs from Ramp and that the 1099 report picks up the right vendors and amounts.

## P1 Vendors tab

**P2P-01 · P1-02 · Fix · High · Open**

> Vendors are created in Ramp and sync to NetSuite. A vendor created in NetSuite can't be approved or paid in Ramp, and is duplicated if it's later added there. Please mark P1-02 N/A, unless the emergency vendor bill process needs a vendor that isn't in Ramp yet. If it does, please test that case and how the vendor is then added to Ramp without a duplicate.

**P2P-02 · P1-01 · Gap · Medium · Open**

> Please list the fields to check after the sync: subsidiary, Vendor ID and External ID (SYNCED FROM RAMP), Source System "Synced from Ramp", 1099 eligibility, terms, category, expense account and currency. Please also add two negative tests: a vendor marked Inactive in Ramp isn't synced, and an existing NetSuite vendor is matched, not duplicated.

**P2P-03 · P1 (new test) · Gap · Medium · Open**

> We loaded every vendor under MinIO, Inc. FISPAN pays India and Singapore vendors from those subsidiaries. How are India and Singapore vendors created: through a Ramp entity, or in NetSuite? Please add a vendor test for each.

## P2 Procure to Pay tab

**P2P-04 · P2-02, P2-03, P2-04, P2-05, P2-10 · Fix · Medium · Open**

> POs and vendor credits come from Ramp. Please mark the NetSuite PO, PO approval, receipt and vendor credit tests N/A (P2-02, P2-03, P2-05, P2-10), and state the Ramp PO approval limits in P2-01. Will MinIO use receipts in Ramp (P2-04)? Most of our spend is software and services.

**P2P-05 · P2-08 · Fix · High · Open**

> Please make P2-08 the emergency vendor bill test: who may use the process and when, the NetSuite approval steps and limits (step 3 uses Ramp navigation), and that the person who entered the bill can't approve it. Please also show how the bill and its payment are reflected in Ramp, so it can't be paid twice.

**P2P-06 · P2 (new test) · Gap · Medium · Open**

> Please add duplicate bill tests: the same vendor and reference number entered twice in NetSuite, and an emergency bill entered in NetSuite that later also comes through Ramp.

**P2P-07 · P2 (new test) · Gap · Medium · Open**

> Please add a bill, a vendor credit and a payment in MinIO Pvt. Ltd. (INR) and MinIO Singapore Pte. Ltd. (SGD), including a bill paid at a different exchange rate, to check the realized gain or loss.

**P2P-08 · P2-01, P2-06, P2-07 · Gap · Medium · Open**

> Please make Ramp approval part of the expected result: the approver should match MinIO's approval policy for the amount and department. Ramp routes approvals by the manager hierarchy, and we have seen them go to the wrong person when managers weren't up to date.

**P2P-09 · P2-07, P2-08, P2-09, P2-11 · Fix · Low · Open**

> Small corrections:
>
> - P2-11: the Inventory/Items reports don't apply.
> - Typos: "Standaralone" (P2-07), "NetSUite" (P2-08), "NetSutie" (P2-09).
