# Order to Cash

`MinIO_Order_to_Cash_Test_Scripts_UAT.xlsx`: 15 tests on two tabs. SOA owner Danna Bandales, MinIO owner Tory Li.

The tests follow a generic sale. They don't cover how MinIO sells and earns revenue: resellers, multi-year deals billed annually, revenue starting when the license key is issued, renewals, and the invoice customers see.

## Review Notes tab

| **#** | **SOA note** | **Our reply** |
|---|---|---|
| **1** | O2-07 has no expected result | Agree |
| **2** | O2-11 has no expected result | Agree |
| **3** | Fulfillment role; N/A if no physical items | Partly agree. Snippet below |
| **4** | Amortization belongs in R2R | Agree |
| **5** | Revenue allocation (ARM) missing | Agree, top priority. Snippet below |
| **6** | Intercompany invoice and bill pairing | Agree, if MinIO bills between entities |
| **7** | Tax is tested in I7 | Agree |
| **8** | Reset O1-01 to Not Run | Agree |

**Reply to note 3**

> Please don't set these N/A yet. MinIO doesn't ship goods, but a fulfillment may be how license delivery is recorded. If that option is chosen, O2-03 and O2-04 become key tests, run by the role that issues license keys.

**Reply to note 5**

> Agree. This is the highest priority in the workbook. Please include a multi-year license and support deal billed annually, revenue starting on the license key issue date, a renewal, a co-termed upsell and a cancellation.

## O1 Customers tab

**O2C-01 · O1-01 · Fix · Medium · Open**

> Please line up O1-01 with the customer design we loaded:
>
> - subsidiary MinIO, Inc. for every customer, rather than "the subsidiary with the most transactions";
> - Status CUSTOMER-Closed Won;
> - the agreed categories and terms;
> - Subnet ID, Salesforce Account ID (18-character), Sage Customer ID, invoice email and the reseller billing fields.
>
> Please also test that a second customer with the same Subnet ID, name or email is caught.

**O2C-02 · O1-01 · Confirm · Low · Open**

> Step 3 adds extra currencies. Almost every Sage customer is USD or has no currency set. Will MinIO invoice in any other currency? If not, please drop the step. If it will, please add a foreign-currency invoice and payment test.

## O2 Order to Cash tab

**O2C-03 · O2 (new test) · Gap · High · Open**

> Please add a reseller-billed order from sales order to payment. 205 Sage customers are billed to a reseller, such as Insight. The test should show where the end customer and the reseller sit on the transaction, the invoice going to the reseller, the resale exemption in Avalara, and the reseller margin discount.

**O2C-04 · O2-01, O2-02 · Gap · High · Open**

> Please add a 3-year license and support deal billed annually in advance. It should cover the first invoice and its deferred revenue, the period-end reclass from 23100 Deferred Revenue - ST to 23200 Deferred Revenue - LT, and the year-2 invoice. Please also confirm whether the Unbilled, Billed and Paid accounts under 23200 are still needed.

**O2C-05 · O2-02 · Fix · Medium · Open**

> Please give the test data: customer, items, quantities, prices, dates and billing schedule. Start and end dates drive revenue on support lines, so they should be required, not optional. "Transaction successfully saved" should be replaced with the accounts each line should hit.

**O2C-06 · O2 (new test) · Gap · High · Open**

> Please add a test for the license delivery trigger. License keys are issued by hand, and the issue date (from Subnet, in BigQuery) should drive invoicing and the start of license revenue. Whichever option is chosen (fulfillment, a custom event, or a start date on the order line), the test should show revenue starting on the issue date.

**O2C-07 · O2-09 · Fix · Medium · Open**

> Step 4 says the A/R Account defaults to "Cash Account 10020 - BoA (operating) #5336". The A/R Account should be A/R, and the deposit goes to Undeposited Funds or the bank. Please correct it, and add:
>
> - a payment applied to several invoices;
> - an international wire short-paid by bank fees;
> - an overpayment left as an unapplied credit.

**O2C-08 · O2 (new test) · Gap · Medium · Open**

> Please add a test of the invoice PDF and email: MinIO entity and address, remit-to bank details for the right subsidiary, customer PO number, terms and due date, tax by line, and delivery to the customer or reseller invoice email.

**O2C-09 · O2-10, O2-11 · Fix · Medium · Open**

> For the credit memo, please include the tax reversal (and the return document in Avalara, I7-08) and the deferred revenue or revenue reversed. For the refund, please name the bank account and the expected entries to A/R and the bank.

**O2C-10 · O2 (new test) · Gap · High · Open**

> Please add a renewal, a mid-term upsell co-termed to the existing end date, and a downgrade or cancellation with a credit. Each should check billing and, once ARM is in place, revenue.

**O2C-11 · O2-12 · Fix · Low · Open**

> Please name the reports and what each is checked against. Please add A/R aging by subsidiary, customer statements, a deferred revenue roll-forward and revenue by class.

**O2C-12 · O2 (new test) · Info · Low · Open**

> Portal sales through Chargebee are tested in I13. Please cross-reference I13 here, so the O2C sign-off covers the portal channel.

**O2C-13 · O2-01, O2-06, O2-07 · Confirm · Medium · Open**

> Billing Operations, and the Billing > Billing > Setup path, look like SuiteBilling features, and SuiteBilling has been deferred to a possible phase II. Please confirm these steps work in our account without SuiteBilling. If they don't, please change them to the standard Bill Sales Orders process.

Note: the SuiteBilling decision is from sprint 006 (week of 2026-11-16).
