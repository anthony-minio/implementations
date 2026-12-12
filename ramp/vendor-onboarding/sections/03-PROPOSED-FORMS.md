# Proposed forms

Draft for review, 2026-12-12. Two forms replace the six. Plain language, short descriptions, and the right Ramp question type for each answer.

## How the forms are sent

| **Form** | **Sent when** |
|---|---|
| **Vendor onboarding** | Every new vendor, as a step in the purchase request approval workflow [TBC: before or after the request is approved] |
| **Supplemental: security and risk** | New vendor, and the request's Expense Category is in the Technology group (Cloud infrastructure, Data center & colocation, IT equipment & hardware, Software subscriptions, Usage-based software) **or** the request's Data Visibility and Processing answer is Yes |

[TBC: whether a vendor form step can be conditioned on request answers in the approval workflow; to confirm in the approval workflow review]

## Design principles

Vendor forms support the same logic as the purchase request program: sections, and questions shown only for certain answers [TBC: confirm which logic types vendor forms support; the current Supplier Code of Conduct form uses "Ask if"]. The current forms barely use it. The proposed forms do:

- **Ask the branching question first, then only what applies.** A US company never sees W-8 instructions; a vendor with a SOC 2 report never sees the detailed security questions the report already answers.
- **One question per fact, with the right type.** Email as Email, phone as Text, documents as File upload.
- **Every "Yes" that needs detail opens its own follow-up;** a "No" moves on.
- **Plain language and one-line descriptions,** as in the purchase request program.

## Form 1. Vendor onboarding

**Vendor instructions (proposed):** "Welcome to MinIO. Please complete this form so we can set you up as a vendor and pay you. It takes about 10 minutes. Have your tax form (W-9 or W-8) and bank details ready."

### Section 1. About you

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **1.1** | Are you a company or an individual (sole proprietor or freelancer)? | Single choice: Company; Individual | Always |
| **1.2** | Legal company name | Text | 1.1 is Company |
| **1.3** | Your full legal name | Text | 1.1 is Individual |
| **1.4** | Business or trading name, if different | Text, optional | Always |
| **1.5** | Where is your business based? | Single choice: United States; Outside the United States | Always |
| **1.6** | Country | Text [TBC: country list] | 1.5 is Outside the United States |
| **1.7** | Business address | Address | Always |
| **1.8** | Is your payment (remit-to) address the same as your business address? | Yes / No | Always |
| **1.9** | Remit-to address | Address | 1.8 is No |
| **1.10** | Website | Link, optional | 1.1 is Company |

### Section 2. Contacts

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **2.1** | Main contact: name and title | Text | Always |
| **2.2** | Main contact: email | Email | Always |
| **2.3** | Main contact: phone, with country code | Text | Always |
| **2.4** | Should invoices and payment questions go to the same person? | Yes / No | Always |
| **2.5** | Billing contact email | Email | 2.4 is No |

### Section 3. Tax

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **3.1** | Upload your completed and signed W-9 | File upload | 1.5 is United States |
| **3.2** | Upload your completed and signed W-8 (W-8BEN-E for companies, W-8BEN for individuals) | File upload | 1.5 is Outside the United States |

### Section 4. Payment

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **4.1** | How would you like to be paid? | Single choice: Bank transfer to a US account (ACH); International wire; Card | Always [TBC: payment methods AP offers] |
| **4.2** | Upload a bank letter or voided check showing the account name and number | File upload | 4.1 is Bank transfer to a US account |
| **4.3** | Upload a bank letter showing the account name, SWIFT code, and account number or IBAN | File upload | 4.1 is International wire |

[TBC: whether Ramp collects and verifies bank details itself, in which case 4.2 and 4.3 are replaced by Ramp's own fields]

### Section 5. Compliance

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **5.1** | Do you agree to MinIO's Supplier Code of Conduct (link)? | Yes / No | Always |
| **5.2** | Please explain why not | Paragraph | 5.1 is No |
| **5.3** | Does your company, or its parent or subsidiaries, do business with any country, person or company under US sanctions (for example Cuba, Iran, North Korea, Syria, Russia)? | Yes / No | Always |
| **5.4** | Please explain | Paragraph | 5.3 is Yes |
| **5.5** | Will your team work on site at a MinIO office or event? | Yes / No | Always |
| **5.6** | Upload your certificate of insurance (general liability) | File upload | 5.5 is Yes |
| **5.7** | Will you have access to MinIO or customer data, or to MinIO systems? | Yes / No / Not sure | Always. A Yes or Not sure tells MinIO to send the supplemental form if it has not been sent [TBC: whether the workflow can send it automatically on this answer] |

### Section 6. Confirm

| **#** | **Question** | **Type** | **Shown when** |
|---|---|---|---|
| **6.1** | Your name and title | Text | Always |
| **6.2** | I confirm the information in this form is accurate | Yes / No | Always |

A US company paid by ACH, with no on-site work and no data access, answers 19 questions; nobody sees all 28.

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

Anthony, 2026-12-12: before cutting or changing any question, check whether Ramp, AP or the NetSuite sync needs the answer as a structured, machine-readable field. A document upload is not enough if a downstream process reads the field. [TBC: research into Ramp's documentation in progress]

| **Data** | **Downstream use to check** | **Status** |
|---|---|---|
| **Tax ID (EIN / TIN)** | 1099 filing and TIN matching; NetSuite vendor Tax ID | [TBC: keep as a field unless Ramp reads it from the W-9 automatically] |
| **Tax classification (company, individual, LLC type)** | 1099 eligibility | [TBC] |
| **Legal name and business (DBA) name** | Vendor record, 1099, NetSuite vendor name | Kept |
| **Address and remit-to address** | Vendor record, 1099 mailing, payment | Kept, as Address fields |
| **Country** | W-8 handling, withholding, NetSuite subsidiary or currency | Kept [TBC: field type] |
| **Bank details** | Bill Pay | [TBC: Ramp's own secure bank details collection, or the bank letter upload] |
| **Payment terms** | Vendor record default terms; NetSuite terms | [TBC: the current MinIO Vendor Form uses Ramp's "Vendor net payment terms" field, which suggests vendor forms can write vendor record fields. Keep it, or set it in AP] |
| **Billing and remittance email** | Payment notifications | Kept |
| **Currency** | Bill Pay, NetSuite | [TBC: add if Ramp needs it from the vendor] |

Rule for the forms: where Ramp offers a field type that writes to the vendor record (for example Address, Vendor net payment terms), use it instead of Text or File upload.

## Cut from the risk questionnaire

Pending the downstream data check above.

| **Question** | **Reason** |
|---|---|
| **EIN / TIN** | On the W-9 or W-8. Ramp flags tax IDs in free text as sensitive. [TBC: cut only if Ramp reads it from the W-9; otherwise keep it as a structured, secure field] |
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

1. **Bank details are the highest fraud risk in vendor onboarding.** Whatever form collects them, AP should confirm new or changed bank details by phone using a number already on file, not one from the same email or form. [TBC: whether Ramp verifies vendor bank details itself]
2. **The forms should match the combined purchase request.** The supplemental form repeats some of the request's Compliance Specifics questions on purpose: the requester answers what the vendor will do; the vendor confirms how it protects the data. Security reviews both.
3. **Sanctions and the Supplier Code of Conduct go to every vendor**, because they apply regardless of risk level and take seconds to answer.
