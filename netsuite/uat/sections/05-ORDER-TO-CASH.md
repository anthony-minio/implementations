# Order to Cash

`MinIO_Order_to_Cash_Test_Scripts_UAT.xlsx`: 15 tests on two tabs. SOA owner Danna Bandales, MinIO owner Tory Li.

The tests follow a generic sale. They don't cover how MinIO sells and earns revenue: resellers, multi-year and ramp deals, revenue starting when the license key is delivered, renewals and amendments, and the invoice customers see. All customers are under MinIO, Inc.; India and Singapore are accounted for in a separate ERP.

Several comments rely on MinIO's draft revenue policy (`ad-hoc/ming/revenue-policy`, last updated 2026-10-16): license revenue at license key delivery, support recognized over the term, Chargebee sales recognized in full at key delivery, and SOA billing the reseller while tracking the end customer. The license and support split was still open with Ming at that date.

Snippets go in column P (Comments) on the test's row, in the AC Response column on Review Notes, or in a new row on Review Notes. Each one says what the issue is and what we're asking SOA to do.

## Review Notes tab

Replies for the **AC Response** column:

| **Note** | **SOA note** | **Reply** |
|---|---|---|
| **1** | O2-07 has no expected result | Agree |
| **2** | O2-11 has no expected result | Agree |
| **3** | Fulfillment role; N/A if no physical items | Snippet below |
| **4** | Amortization belongs in R2R | Agree |
| **5** | Revenue allocation (ARM) missing | Snippet below |
| **6** | Intercompany invoice and bill pairing | Not needed: India and Singapore are accounted for in a separate ERP. See our R2R comment on R2-01 |
| **7** | Tax is tested in I7 | Agree |
| **8** | Reset O1-01 to Not Run | Agree |

**Reply to note 3 · Open**

> Please don't set O2-03 and O2-04 N/A yet. MinIO doesn't ship goods, but a fulfillment may be how license key delivery is recorded, and license revenue starts at key delivery. Once the license delivery trigger is decided, these become key tests, run by the role that issues license keys, or N/A.

**Reply to note 5 · Open**

Check before posting: confirm with Ming that the license and support split is settled.

> Agree, and this is the highest priority in the workbook. The revenue tests should follow MinIO's revenue policy: license recognized at license key delivery and support over the term, with the license and support split as Ming confirms it. Please cover a multi-year deal, a ramp deal, a renewal, an upsell, a cancellation and a Chargebee sale (new notes 10 to 14).

**New rows**

Add as notes 9 to 14, after note 8.

| **#** | **Test ID / Area** | **Type** | **Observation** |
|---|---|---|---|
| **9** | O2 (new) | Gap | Snippet O2C-03 below |
| **10** | O2 (new) | Gap | Snippet O2C-04 below |
| **11** | O2 (new) | Gap | Snippet O2C-06 below |
| **12** | O2 (new) | Gap | Snippet O2C-10 below |
| **13** | O2 (new) | Gap | Snippet O2C-08 below |
| **14** | O2 (new) | Gap | Snippet O2C-12 below |

**Note 9 · O2 (new) · Gap · High · Open** (O2C-03)

> **Issue:** The tests cover direct sales only. 205 Sage customers are billed to a reseller, such as Insight, and SOA's design bills the reseller while tracking the end customer. Nothing tests that flow. Marketplace sales aren't tested either.
>
> **Ask:** Please add a reseller-billed order from sales order to payment, showing the reseller as the billed customer and the end customer on the order and invoice, the invoice going to the reseller's invoice email, the reseller's resale exemption in Avalara, and the reseller margin discount. Please add a marketplace sale once MinIO confirms how marketplace sales are billed.

**Note 10 · O2 (new) · Gap · High · Open** (O2C-04)

> **Issue:** Nothing tests a multi-year deal. MinIO sells multi-year licenses with support, billed annually, and ramp deals with capacity increases in later years. The revenue policy treats a ramp deal as one license delivered at the start, so all years have to be on the first order.
>
> **Ask:** Please add a 3-year license and support deal billed annually in advance: the first invoice and its deferred revenue, the period-end reclass from 23100 Deferred Revenue - ST to 23200 Deferred Revenue - LT, and the year-2 invoice. Please add a ramp deal with all years on one order, checking the license is recognized at the start and billed by year. Please also confirm whether separate billed and unbilled deferred revenue accounts are needed.

**Note 11 · O2 (new) · Gap · High · Open** (O2C-06)

> **Issue:** License revenue starts when the license key is delivered. Keys are issued by hand, and the delivery date is recorded in Subnet. Nothing tests that NetSuite starts license revenue on that date rather than the order date.
>
> **Ask:** Please add a test for the license delivery trigger once it's decided (a fulfillment, a custom revenue event, or a start date on the order line), showing license revenue starting on the key delivery date.

**Note 12 · O2 (new) · Gap · High · Open** (O2C-10)

> **Issue:** Nothing tests renewals or mid-term changes. In Salesforce, renewals are separate opportunities and upsells are amendments that send only the added lines. SOA is weighing two ways to book an upsell in NetSuite: an add-on with a catch-up, or cancel-and-replace.
>
> **Ask:** Please add a renewal, a mid-term capacity upsell co-termed to the existing end date, a plan upgrade (Enterprise Lite to Enterprise), and a cancellation with a credit. Each should check billing and revenue, using the upsell method MinIO and SOA agree.

**Note 13 · O2 (new) · Gap · Medium · Open** (O2C-08)

> **Issue:** P2P and R2R test PDF outputs, but O2C doesn't, and the invoice is the document customers see.
>
> **Ask:** Please add a test of the invoice PDF and email: MinIO, Inc. name and address, remit-to bank details, customer PO number, terms and due date, tax by line, the end customer on reseller invoices, and delivery to the customer's or reseller's invoice email.

**Note 14 · O2 (new) · Gap · Medium · Open** (O2C-12)

> **Issue:** Portal sales through Chargebee are tested only in I13. MinIO's revenue policy recognizes them in full at license key delivery, since no support is included, which differs from every other sale.
>
> **Ask:** Please cross-reference I13 here so the O2C sign-off covers the portal channel, and make sure a Chargebee sale doesn't split out support or defer revenue.

## O1 Customers tab

**P10 · O1-01 · Fix · Medium · Open** (O2C-01, O2C-02)

> **Issue (test steps, expected result):** Step 2 says to pick the subsidiary with the most transactions, but every MinIO customer is under MinIO, Inc. The steps leave out fields from the customer load: Subnet ID, Salesforce Account ID, Sage Customer ID, invoice email and the reseller billing fields. Step 3 adds extra currencies, though almost every customer is billed in USD. "Customer is successfully Saved" doesn't check anything.
>
> **Ask:** Please use MinIO, Inc. and add those fields, with Status CUSTOMER-Closed Won and the agreed categories and terms. Please drop the extra currencies unless MinIO will invoice in another currency (we'll confirm). Please also check that a second customer with the same name or email is flagged, and say how a duplicate Subnet ID would be caught.

## O2 Order to Cash tab

**P10 · O2-01 · Fix · Low · Open** (O2C-04)

> **Issue (test data):** The test creates one schedule called "Annual (or any preferred name)", so it doesn't check the schedules MinIO will use.
>
> **Ask:** Please create and name the billing schedules MinIO needs, at least annual in advance for multi-year deals, and use them in note 10.

**P11 · O2-02 · Fix · Medium · Open** (O2C-05)

> **Issue (test data, expected result):** The steps leave key values to the tester ("select the order type", "enter the pro-rated amount"), and start and end dates are optional, though they drive support revenue. Salesforce IDs are typed by hand. "Transaction successfully Saved" doesn't check anything.
>
> **Ask:** Please give the test data (customer, items, quantities, prices, dates and billing schedule), and make start and end dates required on support lines. Please confirm whether sales orders will be entered by hand or created from Salesforce. The expected result should list the accounts each line should hit.

**P12 · O2-03 · Confirm · Medium · Open** (reply to note 3)

> **Issue (scenario):** The test uses an Inventory Manager role and a location, as if shipping goods. MinIO ships nothing physical, but a fulfillment may be how license key delivery is recorded.
>
> **Ask:** Please hold this test until the license delivery trigger is decided. If fulfillment is used, please run it with the role that issues license keys and check that license revenue starts on the fulfillment date. If not, please mark it N/A.

**P13 · O2-04 · Confirm · Medium · Open** (reply to note 3)

> **Issue (scenario):** Same as O2-03.
>
> **Ask:** Please treat this test the same way as O2-03.

**P14 · O2-05 · Fix · Medium · Open** (X-06)

> **Issue (expected result):** "Correct GL entries have been created" doesn't say what correct is.
>
> **Ask:** Please state the expected entries: A/R debited, revenue deferred to 23100 Deferred Revenue - ST (the deferred revenue account on MinIO's items), and sales tax payable per Avalara.

**P15 · O2-06 · Confirm · Medium · Open** (O2C-13)

> **Issue (scenario):** Billing Operations is a separate NetSuite feature, and Oracle's help describes it alongside billing accounts and rating runs. It doesn't say whether it works on ordinary sales orders with billing schedules. SuiteBilling has been deferred to a possible phase II. Oracle documents Bill Sales Orders as the way to invoice orders with billing schedules.
>
> **Ask:** Please confirm Billing Operations is enabled and invoices MinIO's sales orders without SuiteBilling. If not, please replace O2-06 and O2-07 with Bill Sales Orders.

**P16 · O2-07 · Fix · Medium · Open** (O2C-13)

> **Issue (scenario, expected result):** Same question as O2-06, and the expected result is still blank (Review Note 1).
>
> **Ask:** Please confirm as for O2-06, and add the expected result: invoices created on schedule, with the accounts each should hit.

**P17 · O2-08 · Confirm · Low · Open**

> **Issue (scenario):** The test creates an invoice without a sales order, but doesn't say when MinIO would do that.
>
> **Ask:** Please name the case MinIO will use standalone invoices for, for example a one-off fee, and give its test data and expected accounts. If every sale goes through a sales order, please mark this test N/A.

**P18 · O2-09 · Fix · Medium · Open** (O2C-07)

> **Issue (test steps):** Step 4 says the A/R Account defaults to "Cash Account 10020 - BoA (operating) #5336". The A/R Account should be A/R; the deposit goes to Undeposited Funds or the bank. Only a single full payment is tested.
>
> **Ask:** Please correct step 4, and add a payment applied to several invoices, an international wire short-paid by bank fees, and an overpayment left as an unapplied credit.

**P19 · O2-10 · Fix · Medium · Open** (O2C-09)

> **Issue (expected result):** "Transaction successfully Saved" doesn't check the tax or revenue effect of the credit. The steps ask for a location without saying which.
>
> **Ask:** Please check that the credit reverses the tax (with a return document in Avalara, I7-08) and the deferred revenue or revenue for the credited line, and name the location to use.

**P20 · O2-11 · Fix · Medium · Open** (O2C-09)

> **Issue (test steps, expected result):** The refund doesn't name the bank account it's paid from, and the expected result is blank (Review Note 2).
>
> **Ask:** Please name the bank account, and add the expected entries to A/R and the bank.

**P21 · O2-12 · Fix · Low · Open** (O2C-11)

> **Issue (expected result):** "Reports load successfully" doesn't say which reports or what they should show.
>
> **Ask:** Please name the reports and check each against the test transactions: A/R aging, customer statements, a deferred revenue roll-forward and revenue by class.
