# Overall response

## Cover note to SOA

Send by email or Teams when we start posting comments, or paste on the Summary tab of the Integration workbook.

> Thanks for the UAT scripts. We've reviewed all five workbooks and are adding comments on the specific tests in SharePoint. The main points:
>
> 1. Revenue recognition on a MinIO deal isn't tested anywhere: license at a point in time, support over time, multi-year deals, short- and long-term deferred revenue, and the license delivery trigger. We see this as a go-live requirement.
> 2. Several tests wait on design that isn't final: ARM, revenue recognition rules, the approval workflows, Multi-Book and portal revenue. Please send a readiness list with dates, and say which tests stay Blocked if a dependency isn't ready by Dec 8.
> 3. No test validates the migrated data: opening trial balance, open A/R and A/P, deferred revenue and the fixed asset register, tied to Sage.
> 4. Please run the tests with MinIO's go-live roles, not Administrator or template roles, and add segregation of duties checks.
> 5. Some steps come from other clients' templates: an Australian fiscal year and BAS report, UK and warehouse roles, inventory items. Please check each workbook against MinIO's design.
> 6. Please make the expected results specific: accounts and amounts from MinIO's chart of accounts.
> 7. Please cover all three subsidiaries, including FX revaluation. Please also confirm the Saudi Arabia entity listed in the R2R notes, as we have three subsidiaries on record.
> 8. Please confirm which steps happen in Ramp and which in NetSuite for vendors, bills and payments.

## Points across all workbooks

Post each one on the workbook named, or keep it in the cover note.

**X-01 · All workbooks, Summary tab · Confirm · High · Open**

> Several tests depend on design that isn't final: ARM and revenue allocation, revenue recognition rules, the license delivery trigger, the vendor, PO and JE approval workflows, the Multi-Book change order, and BofA payment scope. Please add a readiness list with an owner and date for each, and mark which tests stay Blocked if a dependency isn't ready by 2026-12-08.

**X-02 · Order to Cash, O2 tab · Gap · High · Open**

> No test checks revenue recognition on a MinIO transaction: license at a point in time, support over time, multi-year deals billed annually, the 23100 to 23200 deferred revenue split, and revenue starting on the license key issue date. We'd like this treated as a go-live requirement. When will ARM be provisioned in the sandbox?

**X-03 · All workbooks · Gap · High · Open**

> Is there a data migration validation script? If not, please add tests that tie to Sage:
>
> - opening trial balance by subsidiary;
> - open A/R by customer and open A/P by vendor;
> - deferred revenue balances and schedules;
> - fixed asset cost, accumulated depreciation and net book value;
> - record counts for customers, vendors and items against the load files.

**X-04 · All workbooks · Fix · High · Open**

> Please run every test with the role the user will have at go-live, and keep Administrator for setup only. Several tests use template roles: Controller, Financial Controller, Accountant, Inventory Manager, A/P Clerk, FF PRM, A/P Analyst - UK, Warehouse Associate. Please also add segregation of duties checks: no approving your own bill or JE, A/P and A/R roles can't post journals or reopen periods, and only authorized roles can edit vendor bank details.

**X-05 · Record to Report, P2P · Fix · Medium · Open**

> Several steps come from other clients' templates:
>
> - an Australian fiscal year (R3-02, R3-03), BAS (R3-05), Debtors Tax Invoice (R3-01), DD/MM/YYYY dates (R5-02), Cash at Bank (R6-01);
> - UK and warehouse roles (R2-01);
> - inventory items and reports (R7-09, P2-11);
> - the FF PRM role (R7-13).
>
> Please check each workbook against MinIO's design, not only the rows already flagged.

**X-06 · O2C, P2P, R2R · Fix · Medium · Open**

> Expected results such as "Transaction successfully saved" and "Correct GL entries have been created" can't fail. Please state the expected accounts and amounts, using MinIO's chart of accounts. For example, a license invoice debits A/R and credits 23100 Deferred Revenue - ST, and revenue moves to 41100 when recognized.

**X-07 · All workbooks · Gap · Medium · Open**

> Please name the subsidiary on each test. Please also run P2P, period close, FX revaluation, Navan and bank reconciliation at least once in MinIO Pvt. Ltd. and once in MinIO Singapore Pte. Ltd. R2R Review Note 1 lists a Saudi Arabia entity. We have three subsidiaries on record, so please confirm.

**X-08 · Record to Report, R1 or R3 tab · Gap · Medium · Open**

> Please add foreign currency tests: realized gain or loss on a foreign-currency payment, period-end revaluation, consolidated exchange rates, and the cumulative translation adjustment. India (INR) and Singapore (SGD) will run these every month.

**X-09 · Procure to Pay, P2 tab · Confirm · High · Open**

> P2P tests both a Ramp path and a NetSuite path for vendors, POs, receipts, bills and credits, and R7 buys assets directly in NetSuite. Please confirm which path is MinIO's process for each. Anything entered in NetSuite skips Ramp approvals, can't be paid from Ramp, and can be duplicated when it later comes through Ramp. Please test the allowed path, and test that the other is restricted or limited to named exceptions.

**X-10 · D2B, P2P, Integrations · Fix · Low · Open**

> Some cross-references still use the old IDs: OTC01 (D1-04), MD02 and PTP01 (D1-06), "P2" (P2-03), and TC02 to TC04 on the integration tabs. Please replace them with the new IDs.

**X-11 · Integration workbook · Fix · Medium · Open**

Check before posting: these rows may have been entered on our side.

> I7-01 is marked Pass with no date or evidence. I10-01 is marked Pass, but its comment says the GL accounts don't match. I10-02 is marked Fail with Defect ID "Yes", but nothing is in the Defect Log, so the Summary shows 0 open defects. Please log the BofA mapping defect (D-001), put its ID on I10-02, and complete Actual Result, Executed By and Execution Date on the rows already run.

**X-12 · Summary tabs · Confirm · Low · Open**

Check before posting: decide the owners first.

> We'll confirm the MinIO owner for each area before UAT. As listed, Anthony C owns 160 of the 195 tests: all of R2R and all the integrations. R2R needs an accounting owner to run the tests and sign them off.

**X-13 · Order to Cash, O2 tab · Gap · High · Open**

> The tests cover direct sales only. In Sage, 193 customers are Direct Sales with Reseller, 149 are portal (Chargebee), 12 are Reseller and 6 are Marketplace. Please add end-to-end tests for:
>
> - a reseller-billed order, with the invoice to the reseller and their resale exemption;
> - a marketplace sale, with the surcharge fee item;
> - a portal sale (see I13).

**X-14 · Integration workbook, Summary tab · Confirm · Low · Open**

> The integration tests start at I7. Where are I1 to I6? Please also confirm there is no Salesforce integration at go-live (O2-02 enters the opportunity, quote and contract IDs by hand), and how the license key issue date from Subnet and BigQuery reaches NetSuite.

**X-15 · D2B, O2C, P2P, R2R · Gap · Medium · Open**

> The process workbooks have almost no negative tests. Please add at least:
>
> - posting to a locked or closed period, by role;
> - a duplicate vendor bill reference;
> - approving over the limit, or your own transaction;
> - an inactive customer, vendor or item on a new transaction;
> - a credit memo or refund larger than the invoice.

**X-16 · O2C, P2P, R2R, Integrations · Confirm · Low · Open**

> Steps ask for Location on fulfillments, credit memos, refunds, POs, Ramp coding and asset disposals. Will MinIO use the Location segment? If not, please remove it from the steps.
