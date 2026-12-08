# Design to Build

`MinIO_Design_to_Build_Test_Scripts_UAT.xlsx`: 7 tests on one tab. SOA owner Danna Bandales, MinIO owner Tory Li.

The tests build generic items. They don't check the 11 items in MinIO's item load file (five support SLA items, three training items, and the AIStor, AIStor OEM and MemKV licenses), or the item settings MinIO's revenue depends on: class, deferred revenue account, revenue recognition rules and the license fulfillment setting.

Snippets go in column P (Comments) on the test's row, in the AC Response column on Review Notes, or in a new row on Review Notes. Each one says what the issue is and what we're asking SOA to do.

## Review Notes tab

Replies for the **AC Response** column:

| **Note** | **SOA note** | **Reply** |
|---|---|---|
| **1** | Add a kit item test | Snippet below |
| **2** | Avalara tax code check | Snippet below |
| **3** | MD02 should be P1-02 | Agree, though D1-06 may be N/A (see our comment on D1-05) |
| **4** | Revenue settings, add once design is final | Snippet below |
| **5** | Fixed asset items are in R7 | Agree. If assets come in through Ramp bills coded to the fixed asset account (our R2R comment on R7-12), the R7-10 item may not be needed |

**Reply to note 1 · Open**

> Agree. As we understand it, SOA's design splits the AIStor license into license and support behind the scenes. That kit or bundle should exist before UAT and be the item used in the O2C revenue tests. Chargebee sales include no support, so they need to be sold without the split (see O2C note 14).

**Reply to note 2 · Open**

> Agree. The approved tax code for each item group (license, support, training, and later Professional Services) should come from MinIO's tax advisor, because software licenses, support and training are taxed differently from state to state.

**Reply to note 4 · Open**

> Agree it's a gap, but it shouldn't wait for UAT to start. None of the 11 items has a revenue recognition rule yet, and each needs one before it's used on a transaction: license at license key delivery and support over the term, per MinIO's revenue policy. The rules for training, the OEM license, MemKV and the platform subscription need confirming with Ming. Please set them up and load them with an update import keyed on External ID before UAT.

**New rows**

Add as notes 6 to 8, after note 5.

| **#** | **Test ID / Area** | **Type** | **Observation** |
|---|---|---|---|
| **6** | D1 (new) | Gap | Snippet D2B-03 below |
| **7** | D1 (new) | Gap | Snippet D2B-06 below |
| **8** | D1 (new) | Gap | Snippet D2B-07 below |

**Note 6 · D1 (new) · Gap · High · Open** (D2B-03)

> **Issue:** The tests only build new test items. Nothing checks MinIO's 11 items, which O2C will sell, or the update import that will add their revenue rules.
>
> **Ask:** Please confirm the 11 items are in the sandbox and check each against the item load file: class, income account, deferred revenue account and subsidiary. Please then run the update import that adds the revenue recognition and forecast rules, keyed on External ID, and check the rules on each item.

**Note 7 · D1 (new) · Gap · Medium · Open** (D2B-06)

> **Issue:** The Show Display Name with Item Codes preference (Setup > Company > General Preferences) hasn't been decided. If it's turned on, later CSV imports that reference items also need the display name, or they fail with Invalid Parent Reference Key.
>
> **Ask:** Please add a check of this preference once MinIO decides, before the sales order and invoice loads.

**Note 8 · D1 (new) · Gap · Medium · Open** (D2B-07)

> **Issue:** MinIO's revenue policy recognizes Chargebee sales in full at license key delivery, since no support is included. The AIStor license item is split into license and support, which would defer part of a Chargebee sale.
>
> **Ask:** Please add a test of the item or rule Chargebee sales will use: either a license-only item or a rule that skips the support split, so 100% is recognized at key delivery.

## D1 Item Master tab

**P10 · D1-01 · Fix · High · Open** (D2B-01, D2B-02)

> **Issue (test data, test steps):** Placeholders such as "[MinIO subsidiary]" and "[revenue account per design]" leave values to the tester. The test doesn't check Class or Deferred Revenue Account, which every MinIO item for sale carries. Step 3 unchecks Can Be Fulfilled/Received, which is still open for license items: if license key delivery is recorded as a fulfillment, it has to be checked.
>
> **Ask:** Please use MinIO's values: MinIO, Inc. with Include Children; Class License, Support or Training; income account 41100, 41200 or 42200; Deferred Revenue account 23100 Deferred Revenue - ST. Please check Class and Deferred Revenue Account in the expected result. Please leave Can Be Fulfilled/Received out until the license delivery trigger is decided, and confirm whether it can be changed after an item has been used on transactions.

**P11 · D1-02 · Confirm · Low · Open** (D2B-08)

> **Issue (scenario):** All 11 of MinIO's items for sale, including support and training, are Non-inventory Items for Sale. The test builds a Service item, which MinIO may not use.
>
> **Ask:** Please confirm whether MinIO will use Service items, for example for Professional Services SKUs. If not, please mark this test N/A.

**P12 · D1-03 · Fix · Medium · Open** (D2B-04)

> **Issue (scenario, test data):** The test builds a generic 50% discount with "[discount account per design]". The discount MinIO needs is the reseller margin shown as a discount, still TBD on SOA's Items tab, and the account isn't named.
>
> **Ask:** Please base the test on the reseller margin discount and name the account it posts to. Once ARM is in place, please also test a discount on a license and support order, since it changes how revenue is allocated between the lines.

**P13 · D1-04 · Fix · Low · Open** (reply to note 1)

> **Issue (scenario):** An item group just expands into its member lines. It isn't how MinIO's license and support split works.
>
> **Ask:** Please replace this test with the kit or bundle in Review Note 1, or mark it N/A.

**P14 · D1-05 · Fix · Low · Open** (D2B-05)

> **Issue (scenario):** SOA's Ramp steps (P2-01, P2-06, P2-07) code purchases to a NetSuite account, not an item, and POs and bills come from Ramp. Items for purchase may not be used at all.
>
> **Ask:** Please mark this test N/A, unless a Ramp flow or the fixed asset process (R7-10) needs a purchase item.

**P15 · D1-06 · Fix · Low · Open** (D2B-05)

> **Issue (scenario):** Purchase prices and preferred vendors on items, and the Multiple Vendors feature, only matter if items for purchase are used (see D1-05).
>
> **Ask:** Please mark this test N/A along with D1-05.
