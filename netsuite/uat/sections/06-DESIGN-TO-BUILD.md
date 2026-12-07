# Design to Build

`MinIO_Design_to_Build_Test_Scripts_UAT.xlsx`: 7 tests on one tab. SOA owner Danna Bandales, MinIO owner Tory Li.

The tests build generic items. They don't check the 11 items we loaded, or the settings MinIO's revenue depends on: the deferred revenue account, class, revenue recognition rules and the license fulfillment setting.

## Review Notes tab

| **#** | **SOA note** | **Our reply** |
|---|---|---|
| **1** | Add a kit item test | Agree. Snippet below |
| **2** | Avalara tax code check | Agree. Snippet below |
| **3** | MD02 should be P1-02 | Agree |
| **4** | Revenue settings, add once design is final | Agree with the gap, not with waiting. Snippet below |
| **5** | Fixed asset items are in R7 | Agree |

**Reply to note 1**

> Agree. The kit (license and support, with fair values) should exist before UAT and be the item used in the O2C revenue tests.

**Reply to note 2**

> Agree. The approved tax code for each item group (License, Support, Training, later Professional Services) should come from MinIO's tax advisor. Software and maintenance are taxed differently from state to state.

**Reply to note 4**

> Agree it's a gap, but it shouldn't wait. The 11 loaded items have no revenue recognition rule yet and need one before they're used on transactions. Please have rules set up, and loaded with an update import keyed on External ID, before UAT.

## D1 Item Master tab

**D2B-01 · D1-01, D1-02, D1-03, D1-05 · Fix · Medium · Open**

> Please replace the placeholders with MinIO's values:
>
> - Subsidiary: MinIO, Inc. with Include Children.
> - Class: License, Support or Training.
> - Income account: 41100, 41200 or 42200.
> - Deferred Revenue account: 23100 Deferred Revenue - ST.
>
> D1-01 should also check Class and Deferred Revenue Account, which every MinIO item for sale carries.

**D2B-02 · D1-01 · Confirm · High · Open**

> Step 3 unchecks Can Be Fulfilled/Received. For license items this is still open: if license key issuance drives revenue through a fulfillment, the box must be checked. Please leave it out of the test until the license delivery trigger is decided. Please also confirm whether it can be changed after the item has been used on transactions.

**D2B-03 · D1 (new test) · Gap · High · Open**

> Please add a test on the 11 items we loaded: spot-check class, income account, deferred revenue account and subsidiary against the load file. Then run the update import that adds revenue recognition and forecast rules, keyed on External ID.

**D2B-04 · D1-03 · Gap · Medium · Open**

> The discount MinIO needs is the reseller margin shown as a discount, still TBD on the Items tab. Please base D1-03 on it and name the account it posts to. Once ARM is in place, please test a discount on a license and support order, because it changes how revenue is allocated.

**D2B-05 · D1-05, D1-06 · Confirm · Low · Open**

> MinIO buys through Ramp, coded to GL accounts. Will items for purchase be used, apart from the fixed asset item in R7-10? If not, please mark D1-05 and D1-06 N/A rather than set up purchase items and the Multiple Vendors feature.

**D2B-06 · D1 (new test) · Gap · Medium · Open**

> Please add a check of Show Display Name with Item Codes (Setup > Company > General Preferences). If it's turned on, later CSV imports that reference items need the display name too, or they fail with Invalid Parent Reference Key. We'd like it decided before the sales order and invoice loads.

**D2B-07 · D1 (new test) · Gap · Low · Open**

> Portal sales are recognized immediately. If portal invoices reach NetSuite line by line, they need a portal item with Direct Revenue Posting and no deferred revenue account. Please add that test once the portal design is decided (see I13).

**D2B-08 · D1-02 · Confirm · Low · Open**

> We loaded all 11 items, including Support and Training, as Non-inventory Item for Sale. Will MinIO use Service items, for example for Professional Services SKUs? If not, please mark D1-02 N/A.
