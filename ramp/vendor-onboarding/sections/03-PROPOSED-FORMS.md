# Proposed forms

Two forms replace the six: **Form 1. Vendor onboarding** for every new vendor, and **Form 2. Supplemental: security and risk** for higher-risk vendors. Tax and bank details move out of the forms into Ramp's own steps.

## What the vendor receives

One email from Ramp with one secure link, sent by the **Request vendor information** step in the purchase request approval workflow. Behind the link, the vendor completes:

| **Part** | **What it is** | **Who** |
|---|---|---|
| **Tax details** | Ramp's own step, not a form. The vendor uploads a W-9 (US) or W-8 (outside the US), or types the details. Ramp reads the W-9 into structured fields (tax classification, legal name, tax ID, tax address), which feed 1099s; the tax ID syncs to NetSuite. Replaces the W-9 or W-8 Tax Form | Every new vendor |
| **Payment details** | Ramp's own step, not a form. The vendor gives one of the payment methods offered: ACH (account and routing number), check (check mailing address) or international wire (SWIFT and IBAN), with bank account confirmation on. Replaces the Bank Verification Letter or Voided Check form | Every new vendor |
| **Form 1. Vendor onboarding** | Custom form: business details, billing contact, compliance, confirmation | Every new vendor |
| **Form 2. Supplemental: security and risk** | Custom form: data, security and business risk | Higher-risk vendors only (see below) |

## How the forms are sent

| **Form** | **Sent when** |
|---|---|
| **Vendor onboarding** | Every new vendor, in the vendor onboarding step of the purchase request approval workflow, together with Ramp's native Tax details and Payment details requests. Turn on **Require completion** so approval waits for the vendor [TBC: before or after the request is approved] |
| **Supplemental: security and risk** | New vendor, and the request's Expense Category is in the Technology group (Cloud infrastructure, Data center & colocation, IT equipment & hardware, Software subscriptions, Usage-based software) **or** the request's Data Visibility and Processing answer is Yes |

Ramp's workflow **Split paths** can branch on request answers (single and multi select, Boolean, Number, Vendor, Department), so the supplemental form can be sent only on the higher-risk path. Vendor forms themselves support sections, question logic and the same range of question types (confirmed by Anthony in the form builder, 2026-12-18).

## Design principles

Vendor forms support the same logic as the purchase request program: sections, and questions shown only for certain answers (confirmed by Anthony, 2026-12-18). The current forms barely use it. The proposed forms do:

- **Ask the branching question first, then only what applies.** A US company never sees W-8 instructions; a vendor with a SOC 2 report never sees the detailed security questions the report already answers.
- **One question per fact, with the right type.** Email as Email, phone as Text, documents as File upload.
- **Every "Yes" that needs detail opens its own follow-up;** a "No" moves on.
- **Plain language and one-line descriptions,** as in the purchase request program.

## Form 1. Vendor onboarding

**Current proposal, 2026-12-18.** Waiting for Anthony's review. In the format of the combined purchase request program: a short title, a plain-language description with an example where it helps, the question type and options, whether it is required, and when it is shown.

Every vendor answers 10 questions; follow-ups add up to 3 more (13 at most). Tax and bank details are not asked here: Ramp's own Tax details and Payment details steps collect them (see **What the vendor receives** above). What changed from the 2026-12-12 draft is under **Form 1. Changes from the first draft**; what is still open is under **Form 1. Open items**.

**Vendor instructions (decided by Anthony, 2026-12-18):**

> Welcome to MinIO's vendor onboarding. We look forward to partnering with you, and need to ask a few details and screening questions to get you setup for payment.
>
> Before you start, have these ready:
>
> - Your W-9 (US companies) or W-8 (outside the US)
> - Your bank details
> - Your certificate of insurance, if your team will work on site at a MinIO office or event
>
> Please also review our Vendor Code of Conduct at https://www.min.io/legal/supplier-code-of-conduct
>
> MinIO will never ask you to change your bank details by email. If you get a request like that, contact us before acting on it.
>
> Questions? Please reach out to accountspayable@min.io

### Section 1. About your business

Shown to every vendor.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** |
|---|---|---|---|---|---|
| **1** | Business Address | Your main business address, including country. | Address | Yes | Always |
| **2** | Website | Your company website.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: https://www.example.com* | Link | No | Always |
| **3** | DBA / Trading Name | If you do business under a name other than your legal name (a DBA or trading name), enter it here.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: "Acme Labs" for Acme Laboratories Inc., or "Smith Design" for Jane Smith.*`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*Leave blank if you only use your legal name.* | Text | No | Always |

### Section 2. Billing contact

Shown to every vendor. Reviewed 2026-12-18: one billing contact instead of a primary contact plus an optional billing contact. The form exists to get the vendor paid, and Ramp sends payment notices and later requests for tax or bank details to the contact email on the vendor record, so that should be the vendor's billing (AR) team. MinIO already has the relationship contact: the requester gives it in the purchase request (Vendor Details), and the person who receives this form is someone at the vendor MinIO is already talking to. Titled "Billing Contact", not "AR Contact", so freelancers and small vendors understand it; the description says accounts receivable for larger vendors.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** |
|---|---|---|---|---|---|
| **4** | Billing Contact | The person or team who sends your invoices and receives payments, often called accounts receivable (AR). We'll send payment notices here.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*A shared inbox is best, for example ar@example.com.* | Contact (first name, last name, phone, email). If vendor forms have no Contact type: Billing Contact Name (Text) and Billing Contact Email (Email) | Yes | Always |

### Section 3. Compliance

Shown to every vendor. The Code of Conduct and sanctions apply whatever the vendor's risk level.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** |
|---|---|---|---|---|---|
| **5** | Supplier Code of Conduct | Do you agree to follow MinIO's Supplier Code of Conduct?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}https://www.min.io/legal/supplier-code-of-conduct | Single select: Yes, I agree; No, I do not agree | Yes | Always |
| **6** | Code of Conduct Exceptions | Which parts can't you agree to, and why?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*MinIO Legal will follow up with you.* | Paragraph | Yes | 5 is No |
| **7** | Sanctions | Does your company, or its parent or subsidiaries, do business with any country, person or company under US sanctions?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: Cuba, Iran, North Korea, Syria or Russia.* | Boolean | Yes | Always |
| **8** | Sanctions Details | Which countries or parties, what business, and how do you comply with sanctions laws? | Paragraph | Yes | 7 is Yes |
| **9** | On-Site Work | Will your team work on site at a MinIO office or event? | Boolean | Yes | Always |
| **10** | Certificate of Insurance | Upload a current certificate of insurance showing your general liability coverage. | File upload | Yes | 9 is Yes |
| **11** | Data and System Access | Will you see, store or connect to any MinIO or customer data or systems?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: customer or employee information, internal documents, source code, or a login to a MinIO system.*`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*If you don't know or are unsure, choose "Not sure".* | Single select: Yes; No; Not sure | Yes | Always. Yes or Not sure means MinIO sends the supplemental form if it has not been sent |

### Section 4. Confirm

Shown to every vendor. Ramp records the submission date, so there is no date question.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** |
|---|---|---|---|---|---|
| **12** | Submitted By | Your full name and job title. | Text | Yes | Always |
| **13** | Confirmation | I confirm the information in this form is accurate and complete. | Single select, one option: Yes, I confirm | Yes | Always |

## Form 1. Open items

| **#** | **Item** | **Affects** | **How to close it** |
|---|---|---|---|
| **1** | Does the Tax details classification ("Individual/sole proprietor") set the vendor's **Vendor Type** (Business or Individual), which syncs to NetSuite Person type? Ramp's API shows them as two separate vendor fields; the docs don't say whether one sets the other | No form change. Recommendation: AP sets Vendor Type when approving a new vendor whose tax classification is Individual/sole proprietor | Ask the Ramp CSM (question drafted 2026-12-18) |
| **2** | Which payment methods can the workflow step offer, and does MinIO want to offer check at all? | Payment details step; nothing in this form | Workflow step settings, or a test request to yourself; AP decision |
| **3** | What does the step's **Business verification** screening cover? | If it includes sanctions (OFAC) screening, questions 7 and 8 could go | Workflow step settings or Ramp CSM |
| **4** | Do vendor forms offer Ramp's **Contact** question type, and are its first and last name required (awkward for a shared inbox)? | Question 4. Without it, use Billing Contact Name (Text) and Billing Contact Email (Email) | Screenshot of the vendor form question type list |
| **5** | Can a vendor form answer be saved to a vendor field (contact email, phone, address, DBA)? | Questions 1, 3 and 4; otherwise AP copies the answers | Vendor form builder |
| **6** | Can the workflow branch on a vendor form answer, to send Form 2 when question 11 is Yes or Not sure? | Question 11 | Ramp docs say Split paths can use "responses from custom forms ... earlier in the workflow"; confirm it includes vendor forms |
| **7** | Can AP see a vendor's full bank account and routing number in Ramp, to copy into NetSuite for emergency payments through JPMorgan? Ramp does not sync bank details to NetSuite, and its API returns only the last four digits | If not, add a Bank Verification Letter upload to Form 1 | Ask the Ramp CSM (question drafted 2026-12-18) |

## Form 1. Changes from the first draft

The 2026-12-12 draft had 24 questions; the current proposal has 13 at most. Every draft question and where it went:

| **Draft** | **Now** | **Change and why** |
|---|---|---|
| **1.1** Company or individual? | Cut, pending open item 1 | The W-9 or W-8 records this as the tax classification. Restore it if the classification does not set Ramp's Vendor Type, which syncs to NetSuite |
| **1.2** Legal company name; **1.3** Your full legal name | Cut | Tax details collects the legal name as it appears on the tax form, the copy AP and the IRS check use |
| **1.4** Business or trading name, if different | **3** DBA / Trading Name | Uses "DBA", the term US vendors know, with "trading name" for vendors outside the US. Moved after address and website so the form doesn't open with an optional question. Text: the Ramp vendor record has a DBA Name field, but it does not sync to NetSuite and no question type is documented to fill it, so AP copies the answer |
| **1.5** Based in the US?; **1.6** Country | Cut | The Address question includes the country, and the Tax details step offers the right tax form itself |
| **1.7** Business address | **1** Business Address | Now the first question |
| **1.8**, **1.9** Remit-to address | Cut | Most vendors are paid by ACH, which needs no address. A vendor paid by check gives the check mailing address in Ramp's Payment details step, which Ramp uses for the check and syncs to NetSuite |
| **1.10** Website | **2** Website | Shown to every vendor, optional. Lets AP check the vendor is real before paying |
| **2.1** Main contact: name and title; **2.2** email; **2.3** phone | **4** Billing Contact | Replaced by one billing contact. MinIO already has the relationship contact from the purchase request (Vendor Details); the vendor record's contact email should be the billing team, because Ramp sends payment notices and later tax or bank requests there. Contact type collects name, phone and email in one question |
| **2.4**, **2.5** Separate billing contact, billing email | **4** Billing Contact | No longer needed: the billing contact is the only contact asked for |
| **3.1**, **3.2** Code of Conduct | **5**, **6** Supplier Code of Conduct, Code of Conduct Exceptions | "Yes, I agree / No, I do not agree" instead of Yes / No: a clearer record of agreement |
| **3.3**, **3.4** Sanctions | **7**, **8** Sanctions, Sanctions Details | Follow-up asks how the vendor complies, not just "please explain" |
| **3.5**, **3.6** On-site work, insurance | **9**, **10** On-Site Work, Certificate of Insurance | No change |
| **3.7** Data access | **11** Data and System Access | Same wording as the purchase request's Data Visibility and Processing question, so Security can compare the requester's and the vendor's answers |
| **4.1** Your name and title | **12** Submitted By | No change |
| **4.2** Confirm (Yes / No) | **13** Confirmation | One option, "Yes, I confirm", so the form cannot be submitted with No |

## Form 2. Supplemental: security and risk

**Vendor instructions (proposed):** "MinIO and our customers trust us with their data, so we review the security of vendors who handle it. Answer for the product or service you are providing to MinIO. If you have a SOC 2 or ISO 27001 report, most questions are skipped."

### Section 1. What you provide

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **1.1** | What are you providing to MinIO? | Multiple choice: Software we use online (SaaS or cloud service); Software installed on MinIO systems; Hardware; Services where your people access MinIO systems or data | Always |
| **1.2** | Upload your signed NDA with MinIO, if one exists | File upload, optional | Always |

### Section 2. Data

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **2.1** | What MinIO or customer data will you see, store or process? | Multiple choice: None; Customer data; Employee or personal data; Financial data; Source code; Internal documents; Access to MinIO systems or accounts; Other | Always |
| **2.2** | Where will the data be stored, and with which providers? Example: "AWS, us-east-1" | Paragraph | 2.1 is not None |
| **2.3** | Do other companies (subprocessors) handle MinIO data for you? | Yes / No | 2.1 is not None |
| **2.4** | List them and what they do | Paragraph | 2.3 is Yes |
| **2.5** | Does your product use AI on MinIO data? | Yes / No | 2.1 is not None |
| **2.6** | Will MinIO data be used to train AI models? | Yes / No | 2.5 is Yes |
| **2.7** | Upload or link your Data Processing Agreement (DPA) and privacy policy | File upload and Paragraph | 2.1 includes Customer data or Employee or personal data |

### Section 3. Security

A vendor with a current SOC 2 Type II or ISO 27001 report uploads it and skips 3.5 to 3.15: an independent auditor has already tested those controls. A vendor without one answers them, so MinIO gets the same information from the vendor directly.

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **3.1** | Which of these do you hold? | Multiple choice: SOC 2 Type II; SOC 2 Type I; ISO 27001; FedRAMP; Working toward one; None | Always |
| **3.2** | Upload or link the report or certificate | File upload and Paragraph | 3.1 includes SOC 2 Type II, SOC 2 Type I, ISO 27001 or FedRAMP |
| **3.3** | Which one, and when do you expect it? | Text and Date | 3.1 is Working toward one |
| **3.4** | Have you completed a standard security questionnaire (SIG Lite, CAIQ or similar) you can share instead? Upload it | File upload, optional | 3.1 is Working toward one or None |
| **3.5** | Do you encrypt data in transit and at rest? | Yes / No | 3.1 is SOC 2 Type I, Working toward one or None |
| **3.6** | Do you require multi-factor authentication (MFA) for all access to systems holding MinIO data? | Yes / No | As 3.5 |
| **3.7** | Is access to customer data limited to staff who need it, and reviewed regularly? | Yes / No | As 3.5 |
| **3.8** | How often do you scan your systems for vulnerabilities? | Single choice: Continuously; Monthly; Quarterly; Less often; We don't | As 3.5 |
| **3.9** | When was your last penetration test by an outside firm? Upload the summary if you can | Date, then File upload (optional) | As 3.5 |
| **3.10** | Do you have a written incident response plan? | Yes / No | As 3.5 |
| **3.11** | Do your staff complete security and privacy training at least once a year? | Yes / No | As 3.5 |
| **3.12** | How do you check the security of your own vendors who handle our data? | Paragraph | As 3.5, and 2.3 is Yes |
| **3.13** | How do you return or delete MinIO data when our contract ends? | Paragraph | As 3.5, and 2.1 is not None |
| **3.14** | Upload your information security policy, if you have one | File upload, optional | As 3.5 |
| **3.15** | Anything else about your security program we should know? | Paragraph, optional | As 3.5 |
| **3.16** | Have you had a security incident or data breach in the last 3 years? | Yes / No | Always |
| **3.17** | What happened, and what did you fix? | Paragraph | 3.16 is Yes |
| **3.18** | How quickly will you tell MinIO about a breach affecting our data? | Single choice: Within 24 hours; Within 72 hours; Longer | 2.1 is not None |
| **3.19** | Security contact: name and email | Text, Email | Always |

SOC 2 Type I is a point-in-time review of how controls are designed, not a test of whether they work over time, so a Type I holder also answers 3.5 to 3.15.

### Section 4. Product-specific

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **4.1** | Does it support single sign-on (SSO), and automatic account set-up and removal (SCIM)? | Single choice: SSO and SCIM; SSO only; Neither | 1.1 includes Software we use online |
| **4.2** | How do you provide security updates, and for how long? | Paragraph | 1.1 includes Software installed on MinIO systems or Hardware |
| **4.3** | Are the people who access our systems background-checked? | Yes / No | 1.1 includes Services where your people access MinIO systems or data |

### Section 5. Business risk

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **5.1** | Do you have a business continuity and disaster recovery plan? | Yes / No | 1.1 includes Software we use online |
| **5.2** | Do you carry cyber liability insurance? | Yes / No | 2.1 is not None |
| **5.3** | Upload the certificate | File upload | 5.2 is Yes |
| **5.4** | Is there any pending litigation or regulatory investigation that could affect your service to MinIO? | Yes / No | Always |
| **5.5** | Please describe | Paragraph | 5.4 is Yes |
| **5.6** | List owners with 25% or more of your company | Paragraph | Always |

### Section 6. Confirm

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **6.1** | Your name and title | Text | Always |
| **6.2** | I confirm the information in this form is accurate | Yes / No | Always |

A SaaS vendor with a SOC 2 Type II report and customer data answers about 20 questions. The same vendor without a report answers about 31. A hardware vendor with no data access answers about 12.

## Downstream data check

Anthony, 2026-12-12: before cutting or changing any question, check whether Ramp, AP or the NetSuite sync needs the answer as a structured, machine-readable field. Researched in Ramp's public help center and API documentation, 2026-12-12; to confirm in the product or with the Ramp CSM.

**Finding:** Ramp's vendor onboarding workflow step has native parts for **Tax details** (request a W-9 or other tax documentation) and **Payment details** (request bank account information, with an option to require bank account confirmation). These write structured fields to the vendor record. A File upload question in a custom vendor form only stores the file; no Ramp document says it is read or mapped.

| **Data** | **Downstream use** | **Recommendation** |
|---|---|---|
| **Tax ID (EIN / TIN) and TIN type** | 1099 filing; IRS TIN check runs once tax details are complete; syncs to NetSuite TIN | Collect through the native **Tax details** step, not the custom form. Ramp parses an uploaded W-9 into the fields or the vendor types them. Turn on **Require an uploaded tax document** |
| **Federal tax classification** | 1099 eligibility (set automatically from Bill Pay spend and classification); syncs to NetSuite "is 1099 eligible" | Native Tax details step |
| **Legal name and tax address** | Required tax details for every vendor | Native Tax details step |
| **W-8 (non-US vendors)** | Tax record; upload only | Native Tax details step |
| **Bank details (ACH, international wire)** | Bill Pay payment methods; not synced to NetSuite | Native **Payment details** step, with **require bank account confirmation** on. A bank letter is only needed when Ramp's ownership check asks for one; a custom upload question adds nothing |
| **Payment terms** | Vendor record; syncs to NetSuite Terms | A form question can map to the vendor's payment terms ("Vendor net payment terms" question type). Keep it as that type, or set terms in AP [TBC: decide who sets terms] |
| **Contact email and phone** | Sync to NetSuite Email and Phone (contact name does not sync). Ramp sends payment notices and later information requests to the vendor contact email | Form 1 asks for the billing contact (Contact type), so the vendor record holds the billing team [TBC: whether a vendor form question can map to the vendor contact fields; otherwise AP copies it] |
| **Mailing address** | Syncs to NetSuite default address | Keep as an Address question [TBC: whether it maps to the vendor record] |
| **Currency and subsidiary** | Not in Ramp's NetSuite vendor sync; managed in NetSuite | Not asked on the form |
| **DBA / trading name** (checked 2026-12-18) | The Ramp vendor record has an optional **Vendor DBA Name** field. It is not in the NetSuite vendor sync, and the Tax details step does not collect it (classification, legal name, address and TIN only). No documented vendor form question type maps to it | Text question (Form 1, DBA / Trading Name). AP copies the answer into the vendor's DBA Name field [TBC: whether the vendor form builder offers a question type or mapping for it] |
| **Print on check name** (checked 2026-12-18) | NetSuite "Print on check as" syncs with Ramp's **Print on Check Name**, used as the Pay To name on check payments. If empty, Ramp uses the vendor name | Not asked. Relevant only if MinIO pays by check and the payee name differs from the vendor name; AP sets it [TBC: confirm with AP] |
| **Vendor type: individual or business** (checked 2026-12-18) | Ramp's **Vendor Type** syncs to NetSuite **Person type** | Not asked on Form 1, pending a check [TBC: whether the Tax details classification ("Individual/sole proprietor") sets Vendor Type. If not, restore the draft's "Company or individual?" question as a Single select] |
| **Sanctions and business screening** (checked 2026-12-18) | The **Request vendor information** workflow step also offers **Business verification**: "Run a screening on the vendor's business". Ramp's docs do not say what the screening covers | Keep the Form 1 sanctions question for now [TBC: whether Business verification includes sanctions (OFAC) screening; if it does, the form question could go] |

Sources: https://support.ramp.com/manage-vendor-tax-details, https://support.ramp.com/vendor-tin-verification, https://support.ramp.com/1099-filing-on-ramp, https://support.ramp.com/request-payment-tax-and-other-details-from-vendors, https://support.ramp.com/bank-account-confirmation, https://support.ramp.com/vendor-verification, https://support.ramp.com/configuring-procurement-workflows, https://support.ramp.com/two-way-vendor-information-sync, https://support.ramp.com/vendor-management-on-ramp (Vendor DBA Name), https://support.ramp.com/import-erp-vendors-into-ramp (Print on Check Name, Vendor Type)

Rule for the forms: where Ramp offers a native step or a field type that writes to the vendor record, use it instead of Text or File upload.

## Cut from the risk questionnaire

Checked against the downstream data check above.

| **Question** | **Reason** |
|---|---|
| **EIN / TIN** | Collected as a structured field by Ramp's native Tax details step; a free-text copy is flagged by Ramp as sensitive |
| **Year established, business type, private or public, registration number, Secretary of State verification, business license** | Rarely change a decision; ask only if Legal needs them |
| **Industry / service category, description of product or service, purpose of the relationship** | Already on the purchase request (Expense Category, Request Description) |
| **Other products or services, geographic market, unique aspects of the business model** | Sales information, not due diligence |
| **Target go-live, implementation requirements, implementation contacts, support model, operational risks** | Belong to the purchase request or the contract, not vendor onboarding |
| **Vendor net payment terms** | Set by the contract and by AP. [TBC: the field may populate the vendor record; see the downstream data check] |
| **Diversity ownership status** | [TBC: keep, optional, only if MinIO reports on supplier diversity] |
| **References** | Rarely checked once a vendor is chosen; ask for them in sourcing for large purchases instead |
| **Detailed security questions** (access control framework, vulnerability scanning tools, staff training, third-party vendor management, retention policy, employee access policies) | Kept in simpler form, but asked only when the vendor has no SOC 2 Type II or ISO 27001 report (Form 2, 3.5 to 3.15). Data flow diagrams and data residency cut; Security can ask for them |

## Errors to fix if the current forms stay in use

| **Form** | **Problem** |
|---|---|
| **Risk questionnaire** | "In the past three (5) years" gives two periods |
| | "Do your third-party vendors perform regular penetration testing?" asks about the vendor's vendors; it means the vendor |
| | "COMPANY" is a placeholder in four questions; it should read "MinIO" |
| | Opening text estimates 30 to 45 minutes; with 112 questions this discourages completion |
| **MinIO Vendor Form** | Phone Number is a Number field, which drops leading zeros and "+" country codes |
| | Instructions limit it to non-software and non-services vendors, a split the combined purchase request program no longer uses |
| **W-9 or W-8 Tax Form** | The W-9 question is a Text field, flagged by Ramp as a sensitive data question, and not required; the upload is a separate generic "Upload contracts or documents" question |
| **Bank Verification** | The only question is not required, so the form can be submitted empty |
| **Certificate of Insurance** | The question title is the generic "Upload contracts or documents" |

## Observations

1. **Bank details are the highest fraud risk in vendor onboarding.** Ramp's bank account confirmation is optional and, in Ramp's words, "does not guarantee against fraud". Turn it on, use vendor approvals for bank detail changes, and have AP confirm new or changed bank details by phone using a number already on file.
2. **The forms should match the combined purchase request.** The supplemental form repeats some of the request's Compliance Specifics questions on purpose: the requester answers what the vendor will do; the vendor confirms how it protects the data. Security reviews both.
3. **Sanctions and the Supplier Code of Conduct go to every vendor**, because they apply regardless of risk level and take seconds to answer.
