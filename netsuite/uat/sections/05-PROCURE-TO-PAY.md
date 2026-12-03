# Procure to Pay

`MinIO_Procure_to_Pay_Test_Scripts_UAT.xlsx`: 13 tests on two tabs. SOA owners Tristan / Josh, MinIO owner Richard.

Most steps are tested twice, once in Ramp and once in NetSuite, without saying which is MinIO's process. The workbook stops at the bill: payment, and Ramp and NetSuite agreeing on what's paid, aren't tested.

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

> Agree, this is the top priority. Please test each payment path: Ramp Bill Pay for US vendors, FISPAN-JPMC for India and Singapore, and BofA (out of scope per the Nov 10 email). Please also test that a bill paid in one system shows as paid in the other, so it can't be paid twice.

**Reply to note 2**

> Agree. The vendor load set 1099 Eligible from Sage, and Ramp holds the tax classification. The test should check that 1099 status syncs from Ramp and that the 1099 report picks up the right vendors and amounts.

## P1 Vendors tab

**P2P-01 · P1-02 · Confirm · High · Open**

> For the vendor load we agreed that vendors are created in Ramp and sync to NetSuite. A vendor created in NetSuite can't be approved or paid in Ramp, and it will be duplicated if it's later added there. When, if ever, should a vendor be created in NetSuite? Please limit P1-02 to that case, or mark it N/A and test that the NetSuite path is restricted.

**P2P-02 · P1-01 · Gap · Medium · Open**

> Please list the fields to check after the sync: subsidiary, Vendor ID and External ID (SYNCED FROM RAMP), Source System "Synced from Ramp", 1099 eligibility, terms, category, expense account and currency. Please also add two negative tests: a vendor marked Inactive in Ramp isn't synced, and an existing NetSuite vendor is matched, not duplicated.

**P2P-03 · P1 (new test) · Gap · Medium · Open**

> We loaded every vendor under MinIO, Inc. FISPAN pays India and Singapore vendors from those subsidiaries. How are India and Singapore vendors created: through a Ramp entity, or in NetSuite? Please add a vendor test for each.

## P2 Procure to Pay tab

**P2P-04 · P2-01 to P2-05 · Confirm · Medium · Open**

> Which purchases need a PO, and which need a receipt before payment? Most of MinIO's spend is software and services. If receipts won't be used, please reduce P2-02, P2-04 and P2-05 to what MinIO will run, and state the PO approval limits in P2-01 and P2-03.

**P2P-05 · P2-08 · Fix · Medium · Open**

> Step 3 uses Ramp navigation (Bill Pay > Bills > For Approval) in a NetSuite test. Please give the NetSuite approval steps and limits, and test that the person who entered the bill can't approve it.

**P2P-06 · P2 (new test) · Gap · Medium · Open**

> Please add duplicate bill tests: the same vendor and reference number entered twice in NetSuite, and a bill entered in NetSuite that later comes through Ramp.

**P2P-07 · P2 (new test) · Gap · Medium · Open**

> Please add a bill, a vendor credit and a payment in MinIO Pvt. Ltd. (INR) and MinIO Singapore Pte. Ltd. (SGD), including a bill paid at a different exchange rate, to check the realized gain or loss.

**P2P-08 · P2-01, P2-06, P2-07 · Gap · Medium · Open**

> Please make Ramp approval part of the expected result: the approver should match MinIO's approval policy for the amount and department. Ramp routes approvals by the manager hierarchy, and we have seen them go to the wrong person when managers weren't up to date.

**P2P-09 · P2-02, P2-03, P2-05, P2-07, P2-08, P2-09, P2-11 · Fix · Low · Open**

> Small corrections:
>
> - P2-03: "the PO created in P2" should say P2-02.
> - P2-05: the expected result should say Item Receipt.
> - P2-11: the Inventory/Items reports don't apply.
> - Typos: "Standaralone", "Purhcases", "NetSutie", "NetSUite".
