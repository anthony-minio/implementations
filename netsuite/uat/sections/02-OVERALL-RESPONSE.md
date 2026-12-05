# Overall response

## Cover note to SOA

Send by email or Teams when we start posting comments, or paste on the Summary tab of the Integration workbook.

> Thanks for the UAT scripts. We've reviewed all five workbooks and are adding comments on the specific tests in SharePoint. The main points:
>
> 1. Revenue recognition on a MinIO deal isn't tested anywhere: license at a point in time, support over time, multi-year deals, short- and long-term deferred revenue, and the license delivery trigger. We see this as a go-live requirement.
> 2. Several tests wait on design that isn't final: ARM, revenue recognition rules, the approval workflows, Multi-Book and portal revenue. Please send a readiness list with dates, and say which tests stay Blocked if a dependency isn't ready by Dec 8.
> 3. Please name the segregation of duties role each test runs under. Several tests still name Administrator or roles from other templates. Please also add negative tests that show the restrictions hold.
> 4. Some steps come from other clients' templates: an Australian fiscal year and BAS report, UK and warehouse roles, inventory items. Please check each workbook against MinIO's design.
> 5. Please make the expected results specific: the accounts each transaction should hit, from MinIO's chart of accounts.
> 6. MinIO Pvt. Ltd. and MinIO Singapore Pte. Ltd. are accounted for in a separate ERP. Please confirm how their results reach NetSuite for consolidation, and test that rather than their day-to-day transactions.
> 7. Purchase requests, POs, vendor bills and card purchases come from Ramp. Hotels and flights, and possibly rental cars and trains, come from Navan. The only NetSuite-only path is an emergency vendor bill process. Please align the P2P tests to this.

## Points across all workbooks

Post each one on the workbook named, or keep it in the cover note.

**X-01 · All workbooks, Summary tab · Confirm · High · Open**

> **Issue:** Several tests depend on design that isn't final: ARM and revenue allocation, revenue recognition rules, the license delivery trigger, the vendor, PO and JE approval workflows, the Multi-Book change order and BofA payment scope. If these aren't ready, the tests that depend on them will be Blocked at UAT.
>
> **Ask:** Please add a readiness list with an owner and date for each dependency, and mark which tests stay Blocked if a dependency isn't ready by 2026-12-08.

**X-02 · Order to Cash, O2 tab · Gap · High · Open**

> **Issue:** No test checks revenue recognition on a MinIO transaction: license at a point in time, support over time, multi-year deals billed annually, the 23100 to 23200 deferred revenue split, and revenue starting on the license key issue date. This is the highest-risk part of the implementation for MinIO.
>
> **Ask:** Please add these tests before UAT and treat them as a go-live requirement. When will ARM be provisioned in the sandbox?

**X-03 · Cutover loads · Dropped**

UAT uses test data, and SOA will share the cutover plan for opening balances and open transactions.

**X-04 · All workbooks · Fix · Medium · Open**

> **Issue:** Several tests name Administrator or template roles (Controller, Financial Controller, Accountant, Inventory Manager, A/P Clerk, FF PRM, A/P Analyst - UK, Warehouse Associate) rather than the segregation of duties roles SOA set up. No test checks that the restrictions hold.
>
> **Ask:** Please name the SoD role on each test, and add negative tests: no approving your own bill or JE, A/P and A/R roles can't post journals or reopen periods, and only authorized roles can edit vendor bank details.

**X-05 · Record to Report, P2P · Fix · Medium · Open**

> **Issue:** Several steps come from other clients' templates: an Australian fiscal year (R3-02, R3-03), BAS (R3-05), Debtors Tax Invoice (R3-01), DD/MM/YYYY dates (R5-02), Cash at Bank (R6-01), UK and warehouse roles (R2-01), inventory items and reports (R7-09, P2-11), and the FF PRM role (R7-13). Testers will be following steps that don't match MinIO's account.
>
> **Ask:** Please check each workbook against MinIO's design, not only the rows already flagged.

**X-06 · O2C, P2P, R2R · Fix · Medium · Open**

> **Issue:** Expected results such as "Transaction successfully saved" and "Correct GL entries have been created" can't fail, because they don't say what correct looks like.
>
> **Ask:** Please state the accounts each key transaction should hit, using MinIO's chart of accounts. For example, a license invoice debits A/R and credits 23100 Deferred Revenue - ST, and revenue moves to 41100 when recognized.

**X-07 · All workbooks · Confirm · Medium · Open**

> **Issue:** MinIO Pvt. Ltd. and MinIO Singapore Pte. Ltd. are accounted for by a separate team in a separate ERP. Several integration tests (FISPAN, Navan, Rippling, Carta) assume their transactions run through NetSuite, and nothing shows how their results reach NetSuite for consolidated reporting.
>
> **Ask:** Please confirm how India and Singapore results come into NetSuite, for example a monthly trial balance import, and add a test for it, including consolidated exchange rates and the CTA. Please keep transaction tests to MinIO, Inc. unless a process is confirmed to run in NetSuite for the other two.

**X-08 · Record to Report, R1-03 · Gap · Medium · Open**

Posted on R1-03 (P12). See Record to Report.

**X-09 · Procure to Pay, P2 tab · Fix · High · Open**

> **Issue:** P2P tests both a Ramp path and a NetSuite path for vendors, POs, receipts, bills and credits. MinIO's path is Ramp for purchase requests, POs, vendor bills and card purchases, and Navan for hotels and flights (and possibly rental cars and trains). The only NetSuite-only path is an emergency process for vendor bills. Testing the other NetSuite paths spends UAT time on processes MinIO won't use.
>
> **Ask:** Please mark the NetSuite vendor, PO, PO approval, receipt and vendor credit tests N/A (P1-02, P2-02, P2-03, P2-05, P2-10), make P2-08 the emergency vendor bill test, and replace the NetSuite asset purchase in R7-12 to R7-15 with a Ramp bill.

**X-10 · D2B, P2P, Integrations · Fix · Low · Open**

> **Issue:** Some cross-references still use the old IDs, so testers can't follow the chain: OTC01 (D1-04), MD02 and PTP01 (D1-06), and TC02 to TC04 on the integration tabs.
>
> **Ask:** Please replace them with the new IDs.

**X-11 · Integration workbook · Fix · Medium · Open**

Check before posting: these rows may have been entered on our side.

> **Issue:** Some recorded results don't match the instructions. I7-01 is marked Pass with no date or evidence. I10-01 is marked Pass, but its comment says the GL accounts don't match. I10-02 is marked Fail with Defect ID "Yes" and nothing in the Defect Log, so the Summary shows 0 open defects.
>
> **Ask:** Please log the BofA mapping defect (D-001), put its ID on I10-02, and complete Actual Result, Executed By and Execution Date on the rows already run.

**X-12 · Summary tabs · Confirm · Low · Open**

Check before posting: decide the owners first.

> **Issue:** Anthony C is listed as the MinIO owner of 160 of the 195 tests, including all of R2R, which needs an accounting owner to run the tests and sign them off.
>
> **Ask:** We'll confirm the MinIO owner for each area before UAT. Please update the Summary tabs when we do.

**X-13 · Order to Cash, O2 tab · Gap · High · Open**

> **Issue:** The tests cover direct sales only. In Sage, 193 customers are Direct Sales with Reseller, 149 are portal (Chargebee), 12 are Reseller and 6 are Marketplace, so most of MinIO's sales channels aren't tested.
>
> **Ask:** Please add end-to-end tests for a reseller-billed order (invoice to the reseller, with their resale exemption), a marketplace sale (with the surcharge fee item), and a portal sale (see I13).

**X-14 · Integration workbook, Summary tab · Confirm · Low · Open**

> **Issue:** The integration tests start at I7, with no sign of I1 to I6. O2-02 enters the Salesforce opportunity, quote and contract IDs by hand. No test shows how the license key issue date reaches NetSuite.
>
> **Ask:** Please tell us where I1 to I6 are, confirm there is no Salesforce integration at go-live, and explain how the license key issue date (from Subnet, in BigQuery) reaches NetSuite.

**X-15 · D2B, O2C, P2P, R2R · Gap · Medium · Open**

> **Issue:** The process workbooks have almost no negative tests, so UAT will show that correct entries work, but not that wrong ones are stopped.
>
> **Ask:** Please add at least: posting to a locked or closed period by role, a duplicate vendor bill reference, approving over the limit or your own transaction, an inactive customer, vendor or item on a new transaction, and a credit memo or refund larger than the invoice.

**X-16 · O2C, P2P, R2R, Integrations · Fix · Low · Open**

> **Issue:** Steps that ask for a Location (fulfillments, credit memos, refunds, POs, Ramp coding, asset disposals) don't say which one, so testers will guess.
>
> **Ask:** Please name the location for each step: Fremont Data Center, Redwood Shores Office, India Office or Singapore Office.
