# Proposed forms

Two forms replace the six: **Form 1. Vendor onboarding** (built in Ramp as "Become a MinIO Authorized Vendor") for every new vendor, and **Form 2. Supplemental: security and risk** for higher-risk vendors. Tax and bank details move out of the forms into Ramp's own steps.

## What the vendor receives

One email from Ramp with one secure link, sent by the **Request vendor information** step in the purchase request approval workflow. Behind the link, the vendor completes:

| **Part** | **What it is** | **Who** |
|---|---|---|
| **Tax details** | Ramp's own step, not a form. The vendor uploads a W-9 (US) or W-8 (outside the US), or types the details. Ramp reads the W-9 into structured fields (tax classification, legal name, tax ID, tax address), which feed 1099s; the tax ID syncs to NetSuite. Replaces the W-9 or W-8 Tax Form | Every new vendor |
| **Payment details** | Ramp's own step, not a form. The vendor gives one of the payment methods MinIO allows: ACH, domestic wire, international wire or check, each of which can be turned off (recommended: no check), with "Ask vendor to confirm they own this account" required. Ramp shows only the last four digits of the account, so Form 1 also asks for a bank letter for NetSuite. Replaces the Bank Verification Letter or Voided Check form | Every new vendor |
| **Form 1. Vendor onboarding** | Custom form: business details, billing contact and bank letter, compliance, confirmation | Every new vendor |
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

## Form 1. Vendor onboarding (as built)

Built by Anthony in Ramp, from the proposal; captured from the form preview, 2026-12-18. Form title: **Become a MinIO Authorized Vendor**. 15 questions: 12 for every vendor, plus 3 follow-ups. Question types are not shown in the preview. Tax and bank details are entered in Ramp's own Tax details and Payment details steps (see **What the vendor receives** above).

**Vendor instructions, as built:**

> Welcome to MinIO's vendor onboarding. We look forward to partnering with you, and need to ask a few details and screening questions to get you setup for payment.
>
> Before you start, have these ready:
>
> - Your W-9 (US companies) or W-8 (outside the US)
> - Your bank details
> - Your certificate of insurance, if your team will work on site at a MinIO office or event
>
> Please also review our Supplier Code of Conduct at https://www.min.io/legal/supplier-code-of-conduct
>
> Questions? Please reach out to accountspayable@min.io

| **#** | **Section** | **Title** | **Description** | **Required** | **Shown when** |
|---|---|---|---|---|---|
| **1** | About You | Main Business Address | Provide your main business address, including country. | Yes | Always |
| **2** | About You | Company Website | Provide your company website. For example: https://www.example.com | No | Always |
| **3** | About You | Trading Name | If you do business under a name other than your legal name (a DBA or trading name), enter it here. For example: "Acme Labs" for Acme Laboratories Inc., or "Smith Design" for Jane Smith. Leave blank if you only use your legal name. | No | Always |
| **4** | About You | Billing Contact | The person or team who sends your invoices and receives payments, often called accounts receivable (AR). We'll send payment notices here. A shared inbox is best, for example ar@example-dot-com | Yes | Always |
| **5** | About You | Bank Verification Letter | Upload a letter from your bank. It must match the bank details you enter in the payment step. | Yes | Always |
| **6** | General Compliance | Code of Conduct Acknowledgment | Do you agree to follow MinIO's Supplier Code of Conduct? https://www.min.io/legal/supplier-code-of-conduct | Yes | Always |
| **7** | General Compliance | Code of Conduct Exception | Which parts can't you agree to, and why? MinIO Legal will follow up with you. | Yes | 6 is No |
| **8** | General Compliance | Sanctions | Is your company, or any of its owners, officers or parent companies, on a US sanctions list (such as the OFAC SDN list)? Or does your company do business in or with a country, person or company under US sanctions? For example: Iran or North Korea. | Yes | Always |
| **9** | General Compliance | Sanction Specifics | Provide an explanation for your answer:`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• If your company, an owner or a parent company is on a sanctions list: who is on it, and which list`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• If you do business in a sanctioned country, or with a sanctioned company or person: which country or who, and what the business is`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• How you comply with US sanctions laws | Yes | 8 is Yes |
| **10** | General Compliance | Conflict of Interest | Is any MinIO employee, or a member of their family, an owner, officer or employee of your company? Family includes a spouse or partner, parent, child or sibling. | Yes | Always |
| **11** | General Compliance | Conflict of Interest Specifics | Provide an explanation for your answer:`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• The MinIO employee's name`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• Their role at your company, or their family member's role (for example: owner, director or employee)`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• If it is a family member, how they are related to the MinIO employee (for example: spouse or sibling) | Yes | 10 is Yes |
| **12** | Insurance | Work Type | Which of these apply to your work for MinIO? Choose all that apply. | **No** (review note 2) | Always. [Options not visible in the preview] |
| **13** | Insurance | Certificate of Insurance | Upload a current certificate of insurance showing your coverage.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• On-site work: general liability and workers' compensation`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• Professional services: professional liability (errors and omissions) | Yes | **Always** (no condition in the preview; review note 1) |
| **14** | Attestation and Sign-off | Confirmation | I confirm the answers and information provided on this form are accurate and complete. | Yes | Always |
| **15** | Attestation and Sign-off | Submitted By | Provide your full name and job title | Yes | Always |

Decisions made while building, compared with the proposal: Business Address kept (proposal: cut, as the tax form gives an address); Data and System Access cut, as the purchase request already asks it; Confirmation without "I am authorized to submit this form on behalf of my company"; Conflict of Interest Specifics asks for the employee's name, not job title; Bank Verification Letter no longer mentions a voided check or SWIFT and IBAN.

### Review notes, 2026-12-18

| **#** | **Note** | **Suggested fix** |
|---|---|---|
| **1** | **Certificate of Insurance is required for every vendor.** It has no condition, so a vendor with no on-site or professional work cannot submit without uploading insurance | Add "Ask if Work Type is On-site work or Professional services" |
| **2** | **Work Type is not required,** and its options are not visible in the preview. With fix 1, a vendor who skips it never sees the insurance question | Make it required; check the options include "Neither" |
| **3** | **Instructions no longer match the form:** the insurance bullet says on-site only; the bank letter is required but not in the "have these ready" list; the line "MinIO will never ask you to change your bank details by email. If you get a request like that, contact us before acting on it." was dropped; "get you setup" should be "get you set up" | Insurance bullet: "Your certificate of insurance, if you will work on site or provide professional services". Bank bullet: "Your bank details, and a letter from your bank". Put the bank email line back unless dropped on purpose |
| **4** | Optional: Confirmation does not say the person is authorized to answer for the company | Add "I am authorized to submit this form on behalf of my company" |
| **5** | Optional: the title "Become a MinIO Authorized Vendor" could be read as a partner or certification program | "MinIO Vendor Onboarding" |

### Open items

| **#** | **Item** | **Owner** |
|---|---|---|
| **1** | Payment methods in the Payment details step: recommended ACH and wires only, no check, with "Ask vendor to confirm they own this account" required | AP |
| **2** | Sanctions country examples in question 8 | Legal or Compliance |
| **3** | Insurance types and minimum amounts, and who reviews certificates and tracks expiry | Legal; AP |
| **4** | Whether questions 1, 3 and 4 can be mapped to vendor fields (address, DBA, primary contact) in the form builder; otherwise AP copies them | Anthony |
| **5** | AP process: search each new vendor's legal name on Treasury's OFAC Sanctions List Search (https://sanctionssearch.ofac.treas.gov/) and note the result; set Vendor Type for individuals before the first NetSuite sync; copy bank details from the bank letter into NetSuite | AP |
| **6** | Workflow phase: who reviews Code of Conduct No, sanctions Yes and conflict of interest Yes answers; move the AI screening agent after the Request vendor information step; vendor approvals | Workflow phase |

## Form 1. History: first draft to proposal

For the record. Numbers in the "Now" column refer to the 2026-12-18 proposal, before Anthony built the form; the form as built is above.

The 2026-12-12 draft had 24 questions; the current proposal has 16 at most. Every draft question and where it went:

| **Draft** | **Now** | **Change and why** |
|---|---|---|
| **1.1** Company or individual? | Cut | The tax form records the tax classification. AP checks Vendor Type for individuals before the vendor first syncs to NetSuite |
| **1.2** Legal company name; **1.3** Your full legal name | Cut | Tax details collects the legal name as it appears on the tax form, the copy AP and the IRS check use |
| **1.4** Business or trading name, if different | **3** DBA / Trading Name | Uses "DBA", the term US vendors know, with "trading name" for vendors outside the US. Moved after address and website so the form doesn't open with an optional question. Mapped to the vendor's DBA name, if the form builder allows it |
| **1.5** Based in the US?; **1.6** Country | Cut | The Address question includes the country, and the Tax details step offers the right tax form itself |
| **1.7** Business address | **1** Business Address | Now the first question. Mapped to the vendor's address, if the form builder allows it |
| **1.8**, **1.9** Remit-to address | Cut | Most vendors are paid by ACH, which needs no address. A vendor paid by check gives the check mailing address in Ramp's Payment details step |
| **1.10** Website | **2** Website | Shown to every vendor, optional. Lets AP check the vendor is real before paying |
| **2.1** to **2.3** Main contact: name and title, email, phone | **4** Billing Contact | Replaced by one billing contact, mapped to the vendor's primary contact. MinIO already has the relationship contact from the purchase request |
| **2.4**, **2.5** Separate billing contact, billing email | **4** Billing Contact | No longer needed: the billing contact is the only contact asked for |
| (none) | **5** Bank Verification Letter | New. Ramp shows only the last four digits of a bank account, so AP needs the letter to record bank details in NetSuite for emergency payments |
| **3.1**, **3.2** Code of Conduct | **6**, **7** Supplier Code of Conduct, Code of Conduct Exceptions | "Yes, I agree / No, I do not agree" instead of Yes / No: a clearer record of agreement |
| **3.3**, **3.4** Sanctions | **8**, **9** Sanctions, Sanctions Details | Kept (Anthony, 2026-12-18). Now also asks whether the company or its owners are on a sanctions list, the bigger risk for MinIO. AP also searches the OFAC list |
| (none) | **10**, **11** Conflict of Interest, Conflict of Interest Details | New (Anthony, 2026-12-18). Ramp's vendor onboarding guide lists conflict-of-interest reviews next to sanctions screening |
| **3.5**, **3.6** On-site work, insurance | **12**, **13** On-Site Work, Certificate of Insurance | No change |
| **3.7** Data access | **14** Data and System Access | Same wording as the purchase request's Data Visibility and Processing question, so Security can compare the requester's and the vendor's answers. Sends Form 2 through Split paths, once tested |
| **4.1** Your name and title | **15** Submitted By | No change |
| **4.2** Confirm (Yes / No) | **16** Confirmation | One option, "Yes, I confirm", so the form cannot be submitted with No |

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
| **Bank details (ACH, international wire)** | Bill Pay payment methods; not synced to NetSuite. Ramp's API returns only the last four digits of a vendor account, and Ramp's AI assistant says the app masks them for every role | Native **Payment details** step, with ownership confirmation required. Form 1 question 5 asks for a bank verification letter, which AP uses to record the full details in NetSuite for emergency payments through JPMorgan |
| **Payment terms** | Vendor record; syncs to NetSuite Terms | A form question can map to the vendor's payment terms ("Vendor net payment terms" question type). Keep it as that type, or set terms in AP [TBC: decide who sets terms] |
| **Contact email and phone** | Sync to NetSuite Email and Phone (contact name does not sync). Ramp sends payment notices and later information requests to the vendor contact email | Form 1 question 4, Billing Contact (Contact type), mapped to the vendor's primary contact [TBC: mapping option in the vendor form builder] |
| **Mailing address** | Syncs to NetSuite default address | Form 1 question 1, Business Address, mapped to the vendor's address [TBC: mapping option in the vendor form builder] |
| **Currency and subsidiary** | Not in Ramp's NetSuite vendor sync; managed in NetSuite | Not asked on the form |
| **DBA / trading name** (checked 2026-12-18) | The Ramp vendor record has an optional **Vendor DBA Name** field. It is not in the NetSuite vendor sync, and the Tax details step does not collect it | Form 1 question 3, mapped to the vendor's DBA name if the form builder allows it; otherwise AP copies it |
| **Print on check name** (checked 2026-12-18) | NetSuite "Print on check as" syncs with Ramp's **Print on Check Name**, used as the Pay To name on check payments. If empty, Ramp uses the vendor name | Not asked. Relevant only if MinIO pays by check and the payee name differs from the vendor name; AP sets it [TBC: confirm with AP] |
| **Vendor type: individual or business** (checked 2026-12-18) | Ramp's **Vendor Type** syncs to NetSuite **Person type**. Ramp's docs don't say whether the tax classification sets it | Not asked. AP checks Vendor Type for individuals before the vendor first syncs to NetSuite |
| **Sanctions screening** (checked 2026-12-18) | Ramp's help article on procurement workflows lists a **Business verification** option in the Request vendor information step, but it is not on MinIO's screen (Anthony, 2026-12-18). MinIO has an AI agent, "Vendor Sanctions & Legitimacy Screening", in the workflow | Form 1 questions 8 and 9 kept, plus AP's search on Treasury's OFAC Sanctions List Search for each new vendor. The AI agent is background research only |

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
