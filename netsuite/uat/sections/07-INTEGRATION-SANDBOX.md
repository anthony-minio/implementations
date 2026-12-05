# Integration Sandbox

`MinIO_Integration_Sandbox_Test_Scripts_UAT.xlsx`: 94 tests across nine integration tabs. MinIO owner Anthony C on all of them. There's no Review Notes tab, so post on the test rows.

This is the strongest of the five workbooks: each tab has connectivity, configuration, positive, negative and reconciliation tests. The gaps are MinIO-specific: reseller and international tax, India and Singapore, which system pays a bill, and portal revenue. Testing has started: I7-01 and I10-01 pass, and I10-02 fails (see X-11).

India and Singapore are accounted for in a separate ERP. INT-08, INT-12, INT-16, INT-20 and INT-27 assume their transactions run through NetSuite, and will be revised when this workbook is converted.

## I7 Avalara tab

**INT-01 · I7-03 · Fix · Medium · Open**

> The item list ("subscription, support, professional services, hardware") doesn't match MinIO's items: license, support and training, with Professional Services to come. Please use the loaded items, and compare against the tax codes approved by MinIO's tax advisor.

**INT-02 · I7 (new test) · Gap · High · Open**

> Please add a reseller sale. The reseller's resale certificate should exempt the invoice, and the ship-to (the end customer) and bill-to (the reseller) can be in different states. Please confirm which address Avalara uses, and that the exemption is applied and recorded.

**INT-03 · I7 (new test) · Gap · Medium · Open**

> Please add an invoice from MinIO, Inc. to a customer outside the US, such as Poland or Singapore. Expected: no US sales tax, and the Avalara document records why. This is different from I7-06 and I7-10.

**INT-04 · I7 (new test) · Gap · Medium · Open**

> Please check that estimates and sales orders calculate tax without committing a document in Avalara, and that only the invoice commits.

**INT-05 · I7-11 · Confirm · Low · Open**

> Please agree the void policy before UAT: void (with or without reversing journals), delete or credit. Then test that one path.

**INT-06 · I7-02 · Fix · Low · Open**

> We sent SOA the production nexus list in October. Please name it as the test data for the comparison.

## I8 Ramp tab

**INT-07 · I8-02, I8-04, I8-05, I8-08 · Fix · Medium · Open**

> Please use the departments from the signed-off department update, not "R&D" or "Engineering, Sales, G&A". Please also confirm that old departments can't be selected in Ramp, and that vendor-level coding rules in Ramp don't override the department on the bill.

Note: sprint 006 traced a Ramp department coding issue to vendor-level rules.

**INT-08 · I8-01 · Gap · Medium · Open**

> Will Ramp cover MinIO Pvt. Ltd. and MinIO Singapore Pte. Ltd. as Ramp entities? If so, please test that each entity maps to its own subsidiary and currency, with a bill and a card transaction for each. If not, how does India and Singapore spend reach NetSuite?

**INT-09 · I8-03 · Gap · Medium · Open**

> Please check the new vendor against the vendor sync design:
>
> - Vendor ID and External ID SYNCED FROM RAMP, and Source System "Synced from Ramp";
> - a vendor marked Inactive in Ramp isn't synced;
> - an existing vendor is matched, not duplicated.
>
> Which tax and bank details sync to NetSuite? We'd expect bank details only where NetSuite pays the vendor (FISPAN).

**INT-10 · I8-06 · Gap · High · Open**

> Please add the reverse of I8-06: a Ramp bill paid in NetSuite (through FISPAN, or recorded by hand) must show as paid in Ramp, so it can't be paid again from Ramp Bill Pay. What happens to a bill entered through the emergency NetSuite process, which Ramp never sees?

**INT-11 · I8-09 · Confirm · Medium · Open**

> Please agree the closed-period design before UAT (a sync error, or posting to the next open period) and state one expected result. It affects A/P cut-off at month end.

## I9 FISPAN-JPMC tab

**INT-12 · I9-06, I9-07 · Confirm · Medium · Open**

> Where do the India and Singapore bills paid through FISPAN come from: Ramp, or entered in NetSuite? Where do the vendor bank details (account, IFSC, SWIFT) come from, and who maintains them?

**INT-13 · I9-08 · Fix · Medium · Open**

> Please state the approval rules being tested: who creates payments, who approves them, the limits, and whether a second approval is needed above a threshold. Please also test that the person who creates a payment can't approve it.

## I10 BofA tab

**INT-14 · I10-01, I10-02 · Fix · High · Open**

> I10-02 failed because the GL accounts don't match. Please log it as a defect, fix the mapping against MinIO's BofA account list and the final chart of accounts (10020 - BoA (operating) is also used in O2-09), and re-run I10-01 and I10-02.

**INT-15 · I10-09 · Info · Low · Open**

> Agree to mark I10-09 N/A, since BofA payments from NetSuite are out of scope (Nov 10 email). Please set the status to N/A with that reason in Comments.

## I11 Navan tab

**INT-16 · I11-07 · Fix · Medium · Open**

> Expenses for MinIO Pvt. Ltd. and MinIO Singapore Pte. Ltd. employees should post to their own subsidiary in INR or SGD, not convert to USD. Please add a test for each, and keep the USD test for a US employee spending abroad.

**INT-17 · I11-05 · Confirm · Medium · Open**

> Hotels and flights, and possibly rental cars and trains, come from Navan. If a booking is paid on a Ramp card, the same charge also syncs from Ramp (I8-07) and would be recorded twice. Please test that each booking posts once.

**INT-18 · I11-10 · Confirm · Low · Open**

> Please name the reimbursement method (Navan, Ramp, payroll or a NetSuite payment), so the expected result can be checked in both systems.

**INT-19 · I11-02 · Fix · Low · Open**

> Employee mapping depends on the Rippling employee sync (I12-02), so please run I12 before I11.

## I12 Rippling tab

**INT-20 · I12-07 · Gap · Medium · Open**

> Payroll by country is going through the Rippling API. Please add a payroll JE test for each country, checking that India and Singapore post to their own subsidiary in local currency. Please also cover contractors paid through Rippling and their 1099 reporting.

Note: the Rippling decision is from sprint 006.

**INT-21 · I12-03, I15-05 · Gap · High · Open**

> Please test the full leaver flow: an employee terminated in Rippling is deactivated in Okta, loses NetSuite access (including direct login), and their NetSuite employee record becomes inactive.

**INT-22 · I12-04, I12-05, I12-10 · Gap · Medium · Open**

> Please name the cash and clearing accounts the payroll JE credits, and check that payroll funding in the bank (BofA feed) matches the JE. Department mapping should use the signed-off departments.

## I13 ChargeBee tab

**INT-23 · I13-03 · Gap · High · Open**

> We loaded 149 Chargebee customers from Sage. Please add a returning customer: someone already loaded who buys again in Chargebee should be matched to the existing NetSuite customer (by Subnet ID, email or Chargebee ID, per design), not created again.

**INT-24 · I13-02, I13-04, I13-09 · Confirm · High · Open**

> Portal revenue has three answers so far:
>
> - I13-09 expects an ARM revenue plan over the service period.
> - The I13 scope note says "no rev rec".
> - Our item design has portal sales recognized immediately: a portal item with Direct Revenue Posting, or a summary journal from the payment processor.
>
> Please agree one design with MinIO accounting before UAT and rewrite these tests to match.

**INT-25 · I13-06 · Gap · Medium · Open**

> Portal payments arrive through a payment gateway, paid out in batches net of fees. Please test the payout: the payment posts to a clearing account, the payout matches the bank deposit (BofA feed), and the fees are expensed.

**INT-26 · I13-05 · Confirm · Medium · Open**

> The precondition says the tax approach (Chargebee or Avalara) is agreed, but we don't think it is yet. Please confirm the decision and owner. Either way, Avalara should record the liability once, for I7-12.

## I14 Carta tab

**INT-27 · I14-03, I14-04 · Gap · Medium · Open**

> Stock-based compensation should post by department, and by subsidiary if India or Singapore employees hold awards. Please add department and subsidiary to the JE lines checked.

**INT-28 · I14-07 · Confirm · Low · Open**

> I14-07 assumes JE approval is enabled, which depends on the JE approval workflow still to be designed (R2R Review Note 9). Please link the two.

## I15 Okta tab

**INT-29 · I15-08 · Fix · Medium · Open**

Check before posting: the 8 to 12 hour request is still pending.

> Please state the Okta session length (MinIO has asked for 8 to 12 hours) and NetSuite's own session timeout, and check that they work together, so users aren't sent back to log in partway through the day.

**INT-30 · I15-02, I15-07 · Gap · Medium · Open**

> Please test that SSO users can't get round Okta by signing in on the NetSuite login page with a password. Only the break-glass admin should be able to. For I15-07, please require NetSuite's two-factor authentication on the break-glass login, as well as logging.

**INT-31 · I15 (new test) · Confirm · Low · Open**

> How will NetSuite users and roles be created and changed at go-live: by hand, or provisioned from Okta? If by hand, please add a test of the joiner, mover and leaver steps, with approvals and logging.
