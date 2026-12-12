# Proposed forms

Draft for review, 2026-12-12. Two forms replace the six. Plain language, short descriptions, and the right Ramp question type for each answer.

## How the forms are sent

| **Form** | **Sent when** |
|---|---|
| **Vendor onboarding** | Every new vendor, as a step in the purchase request approval workflow [TBC: before or after the request is approved] |
| **Supplemental: security and risk** | New vendor, and the request's Expense Category is in the Technology group (Cloud infrastructure, Data center & colocation, IT equipment & hardware, Software subscriptions, Usage-based software) **or** the request's Data Visibility and Processing answer is Yes |

[TBC: whether a vendor form step can be conditioned on request answers in the approval workflow; to confirm in the approval workflow review]

## Form 1. Vendor onboarding

**Vendor instructions (proposed):** "Welcome to MinIO. Please complete this form so we can set you up as a vendor and pay you. It takes about 10 minutes. Have your W-9 or W-8 and a bank letter or voided check ready."

| **#** | **Question** | **Type** | **Required** | **Replaces** |
|---|---|---|---|---|
| **1** | Legal company name | Text | Yes | Vendor Form 1; questionnaire |
| **2** | Doing business as (if different) | Text | No | Questionnaire DBA |
| **3** | Company website | Link | No | Vendor Form 4 |
| **4** | Country of incorporation | Text [TBC: a country list if Ramp offers one] | Yes | Vendor Form 2 |
| **5** | Headquarters address | Address | Yes | Vendor Form 11 (now optional) |
| **6** | Remit-to address, if different | Address | No | Questionnaire |
| **7** | Main contact: name and title | Text | Yes | Vendor Form 6, 7 |
| **8** | Main contact: email | Email | Yes | Vendor Form 8 |
| **9** | Main contact: phone | Text | Yes | Vendor Form 9 (was a Number field) |
| **10** | Billing contact email (where we send remittance and payment questions) | Email | Yes | New |
| **11** | Upload your completed and signed W-9 (US) or W-8 (outside the US) | File upload | Yes | W-9 or W-8 form |
| **12** | Upload a bank letter or voided check showing your account details | File upload | Yes | Bank Verification form |
| **13** | Do you agree to MinIO's Supplier Code of Conduct? Description with the link | Yes / No | Yes | Code of Conduct form |
| **14** | If no, please explain why | Paragraph | Yes, if 13 is No | Code of Conduct form |
| **15** | Does your company, or its parent or subsidiaries, do business with any country, person or company under US sanctions (for example Cuba, Iran, North Korea, Syria, Russia)? | Yes / No | Yes | Questionnaire |
| **16** | If yes, please explain | Paragraph | Yes, if 15 is Yes | Questionnaire |
| **17** | Upload a certificate of insurance, if you have one | File upload | No | Certificate of Insurance form |
| **18** | Your name and title | Text | Yes | Vendor Form 13; Code of Conduct 4, 5 |
| **19** | I confirm the information in this form is accurate | Yes / No (or checkbox) | Yes | Questionnaire attestation |

Ramp records the submission date, so no date question is needed.

## Form 2. Supplemental: security and risk

**Vendor instructions (proposed):** "MinIO and our customers trust us with their data, so we review the security of vendors who will handle it. Please answer for the product or service you are providing to MinIO. Attach documents where asked; links are fine if you publish them on a trust page."

| **#** | **Question** | **Type** | **Required** | **Shown when** |
|---|---|---|---|---|
| **S1** | Upload your signed NDA with MinIO, if one exists | File upload | No | Always |
| **S2** | What MinIO or customer data will you see, store or process? | Multiple choice: Customer data; Employee or personal data; Financial data; Source code; Internal documents; Access to MinIO systems or accounts; None; Other | Yes | Always |
| **S3** | Where will that data be stored, and by which providers (for example AWS us-east-1)? | Paragraph | Yes | S2 is not None |
| **S4** | Do you use other companies (subprocessors) to handle MinIO data? List them | Paragraph | Yes | S2 is not None |
| **S5** | Will MinIO data be used to train AI models? | Yes / No | Yes | S2 is not None |
| **S6** | Which security certifications do you hold? | Multiple choice: SOC 2 Type II; SOC 2 Type I; ISO 27001; FedRAMP; None; Other | Yes | Always |
| **S7** | Upload or link your SOC 2 report or ISO 27001 certificate | File upload and Paragraph for links | Yes | S6 is not None |
| **S8** | If you have no certification, describe your security program, or upload your security policy | Paragraph and File upload | Yes | S6 is None |
| **S9** | Do you encrypt data in transit and at rest? | Yes / No | Yes | Always |
| **S10** | Do you require multi-factor authentication (MFA) for all access to systems holding MinIO data? | Yes / No | Yes | Always |
| **S11** | Have you had a security incident or data breach in the last 3 years? If yes, describe what happened and what you fixed | Yes / No, then Paragraph | Yes | Always |
| **S12** | How quickly will you notify MinIO of a breach affecting our data? | Single choice: Within 24 hours; Within 72 hours; Longer | Yes | Always |
| **S13** | When was your last penetration test? Upload or link the summary | Date, then File upload | No | Always |
| **S14** | Security contact: name and email | Text, Email | Yes | Always |
| **S15** | Upload your Data Processing Agreement (DPA) and privacy policy, or link them | File upload and Paragraph | No | S2 includes personal data |
| **S16** | Do you have a business continuity and disaster recovery plan? | Yes / No | Yes | Always |
| **S17** | Do you carry cyber liability insurance? Upload the certificate | Yes / No, then File upload | Yes | Always |
| **S18** | Is there any pending litigation or regulatory investigation that could affect your service to MinIO? | Yes / No, then Paragraph | Yes | Always |
| **S19** | List owners with 25% or more of your company | Paragraph | Yes | Always |
| **S20** | Your name and title; I confirm this information is accurate | Text; Yes / No | Yes | Always |

## Cut from the risk questionnaire

| **Question** | **Reason** |
|---|---|
| **EIN / TIN** | On the W-9 or W-8. Ramp flags tax IDs in free text as sensitive |
| **Year established, business type, private or public, registration number, Secretary of State verification, business license** | Rarely change a decision; ask only if Legal needs them |
| **Industry / service category, description of product or service, purpose of the relationship** | Already on the purchase request (Expense Category, Request Description) |
| **Other products or services, geographic market, unique aspects of the business model** | Sales information, not due diligence |
| **Target go-live, implementation requirements, implementation contacts, support model, operational risks** | Belong to the purchase request or the contract, not vendor onboarding |
| **Vendor net payment terms** | Set by the contract and by AP, not by the vendor's form |
| **Diversity ownership status** | [TBC: keep, optional, only if MinIO reports on supplier diversity] |
| **References** | Rarely checked once a vendor is chosen; ask for them in sourcing for large purchases instead |
| **Detailed security questions** (access control framework, vulnerability scanning tools, staff training, third-party vendor management, retention policy, employee access policies, data flow diagrams, data residency) | Covered by a SOC 2 or ISO 27001 report. Security can ask follow-up questions when there is no certification |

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
