# Proposed forms

Two forms replace the six: **Form 1. Vendor onboarding** (built in Ramp as "Become a MinIO Authorized Vendor") for every new vendor, and **Form 2. Enhanced security and compliance screen** for higher-risk vendors. Tax and bank details move out of the forms into Ramp's own steps.

## What the vendor receives

One email from Ramp with one secure link, sent by the **Request vendor information** step in the purchase request approval workflow. Behind the link, the vendor completes:

| **Part** | **What it is** | **Who** |
|---|---|---|
| **Tax details** | Ramp's own step, not a form. The vendor uploads a W-9 (US) or W-8 (outside the US), or types the details. Ramp reads the W-9 into structured fields (tax classification, legal name, tax ID, tax address), which feed 1099s; the tax ID syncs to NetSuite. Replaces the W-9 or W-8 Tax Form | Every new vendor |
| **Payment details** | Ramp's own step, not a form. The vendor gives one of the payment methods MinIO allows: ACH, domestic wire, international wire or check, each of which can be turned off (recommended: no check), with "Ask vendor to confirm they own this account" required. Ramp shows only the last four digits of the account, so Form 1 also asks for a bank letter for NetSuite. Replaces the Bank Verification Letter or Voided Check form | Every new vendor |
| **Form 1. Vendor onboarding** | Custom form: business details, billing contact and bank letter, compliance, confirmation | Every new vendor |
| **Form 2. Enhanced security and compliance screen** | Custom form: data, security certifications and practices, incidents, product-specific and business risk | Higher-risk vendors only (see below) |

## How the forms are sent

| **Form** | **Sent when** |
|---|---|
| **Vendor onboarding** | Every new vendor, in the vendor onboarding step of the purchase request approval workflow, together with Ramp's native Tax details and Payment details requests. Turn on **Require completion** so approval waits for the vendor [TBC: before or after the request is approved] |
| **Enhanced security and compliance screen** | New vendor, and the request's Expense Category is in the Technology group (Cloud infrastructure, Data center & colocation, IT equipment & hardware, Software subscriptions, Usage-based software) **or** the request's Data Visibility and Processing answer is Yes |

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

## Form 2. Enhanced security and compliance screen (proposal)

**Proposal, 2026-12-22.** Waiting for Anthony's review. Form title in Ramp: **MinIO Vendor Enhanced Security and Compliance Screen**. Same format as Form 1, plus a column showing where the purchase request already asks something similar, so Anthony can decide whether to keep both. Built from the Risk Assessment questionnaire, Ramp's guidance (vendor onboarding, due diligence checklist, vendor management), common security questionnaires (SIG Lite, CAIQ) and what Ramp does downstream.

**Sent when:** new vendor, and the purchase request's Expense Category is in the Technology group **or** its Data Visibility and Processing answer is Yes (see **How the forms are sent**).

**How many questions:** 42 in all, in 7 sections. Questions 1 and 2 (what the vendor provides, and what data it will handle) decide the rest; Sections 2 and 4 are shown or hidden as a whole. Estimates: a SaaS vendor with a SOC 2 Type II report and customer data answers about 25; the same vendor without SOC 2 or ISO 27001, about 35; a hardware vendor with no data access, about 11.

**Vendor instructions (proposed):**

> MinIO and our customers trust us with their data, so we review the security of vendors who will handle it or connect to our systems. Please answer for the product or service you are providing to MinIO.
>
> Before you start, have these ready, if you have them:
>
> - Your SOC 2 Type II report or ISO 27001 certificate (or a link to your trust center)
> - Your Data Processing Agreement (DPA) and privacy policy
> - Your most recent penetration test summary
> - Your cyber liability insurance certificate
>
> If you have a current SOC 2 Type II report or ISO 27001 certificate, you can skip many of the security questions. Most vendors finish in 15 to 30 minutes.
>
> Questions? Please reach out to [TBC: Security team email, or accountspayable@min.io]

### Section 1. Your product or service

Shown to every vendor who receives this form. Questions 1 and 2 decide what follows: the product-specific questions here, and whether Sections 2 and 4 are shown.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** | **Already asked in the purchase request?** |
|---|---|---|---|---|---|---|
| **1** | Service Type | What are you providing to MinIO? Choose all that apply. | Multi select: Software or a cloud service we use online (SaaS); Software installed on MinIO systems; Hardware; Services where your team works with MinIO data or systems (for example consulting, contractors, support, or processing data we send you) | Yes | Always | Partly. The requester picks an **Expense Category** and, for IT purchases, **Hardware Classification** or **Software Classification**. Those describe the purchase; this asks the vendor what it will actually provide, and drives the questions below |
| **2** | Data Types | Which MinIO or customer data will you see, store or process? Choose all that apply. | Multi select: None; Customer data; Employee or personal data; Finance data; Source code; Internal documents; Account access (Google, Salesforce, etc). Same options as the purchase request, plus None | Yes | Always | **Yes: Data Classification** (same options). The requester's answer routes the request; the vendor's answer confirms it |
| **3** | Single Sign-On | Does your product support single sign-on (SSO) with Okta, and automatic account set-up and removal (SCIM)? | Single select: Yes, SSO; Yes, SSO and SCIM; No; Not sure. Same answers as the purchase request | Yes | 1 includes Software or a cloud service we use online | **Yes: Single Sign-on (SSO) Supported**, but the requester is asked only when Software Classification is New tool or Replacement, and may not know. The vendor's answer is the reliable one |
| **4** | Security Updates | How do you provide security updates, and for how long will you support the version MinIO buys? | Paragraph | Yes | 1 includes Software installed on MinIO systems or Hardware | No |
| **5** | Business Continuity | Do you have a business continuity and disaster recovery plan, tested at least once a year? | Boolean | Yes | 1 includes Software or a cloud service we use online | No |

### Section 2. MinIO data

Whole section shown only when the vendor will handle MinIO data: 2 is not None.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** | **Already asked in the purchase request?** |
|---|---|---|---|---|---|---|
| **6** | Data Location | Where will MinIO data be stored or processed, and by which cloud or hosting providers?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: AWS us-east-1 (Virginia, US) and Google Cloud europe-west1 (Belgium).* | Paragraph | Yes | Section | No |
| **7** | Connection Method | How will you connect to or receive MinIO data?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: API access to our Salesforce, a login to our Google Workspace, file uploads, or reports our team sends you.* | Paragraph | Yes | Section | **Yes: Connectivity and Actions** (how the vendor or tool will connect to our data, and what it will do with it) |
| **8** | Subprocessors | Do other companies (subprocessors) handle MinIO data for you?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: your cloud host, support desk or email provider.* | Boolean | Yes | Section | **Yes: Third Party Involvement (Other Companies)** |
| **9** | Subprocessor List | List each company and what it does with MinIO data, or paste a link to your published subprocessor list. | Paragraph | Yes | 8 is Yes | **Yes: Third Party Connectivity and Actions** |
| **10** | AI Use | Does your product or service use AI on MinIO data?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: features that summarize, classify or generate content from our data.* | Boolean | Yes | Section | **Yes: AI Utilization** |
| **11** | AI Training | Is MinIO data used to train or improve AI models, yours or anyone else's? | Boolean | Yes | 10 is Yes | **Yes: AI Training** |
| **12** | AI Training Opt-Out | Can MinIO opt out of its data being used for AI training? If so, how? | Paragraph | Yes | 11 is Yes | No |
| **13** | Data Return and Deletion | When our contract ends, how and how quickly will you return or delete MinIO data?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*For example: "Deleted from all systems, including backups, within 30 days, with written confirmation on request."* | Paragraph | Yes | Section | No |
| **14** | Privacy Documents Upload | Upload your Data Processing Agreement (DPA) and privacy policy.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*If you only have links, add them in the next question.* | File upload | No | 2 includes Customer data or Employee or personal data | **Partly: Compliance Documentation Upload** (lists the DPA; not the privacy policy) |
| **15** | Privacy Documents Links | Links to your Data Processing Agreement (DPA) and privacy policy, if not uploaded above.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*Press Enter after each link.* | Paragraph | No | As 14 | **Partly: Compliance Documentation Links** |
| **16** | Cyber Insurance | Do you carry cyber liability insurance? | Boolean | Yes | Section | No |
| **17** | Cyber Insurance Certificate | Upload a current certificate showing your cyber liability coverage. | File upload | Yes | 16 is Yes | No |

### Section 3. Security certifications

Shown to every vendor who receives this form. A current SOC 2 Type II report or ISO 27001 certificate means an independent auditor has tested the vendor's controls, so Section 4 is skipped.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** | **Already asked in the purchase request?** |
|---|---|---|---|---|---|---|
| **18** | Security Certifications | Which of these security certifications or reports do you currently hold? Choose all that apply. | Multi select: SOC 2 Type II; SOC 2 Type I; ISO 27001; FedRAMP; Other (for example PCI DSS or HITRUST); Working toward one; None | Yes | Always | Partly: the requester can upload SOC 2 and ISO 27001 in **Compliance Documentation Upload**, but is not asked which the vendor holds |
| **19** | Certification Upload | Upload your current report or certificate.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*SOC 2 reports should cover a period ending within the last 12 months.* | File upload | No (see 20) | 18 includes SOC 2 Type II, SOC 2 Type I, ISO 27001, FedRAMP or Other | **Yes: Compliance Documentation Upload** (SOC 2, ISO 27001) |
| **20** | Certification Links | If your reports are on a trust center, or need an NDA to access, paste the link here. | Paragraph | No | As 19 | **Yes: Compliance Documentation Links** |
| **21** | Certification Timeline | Which certification are you working toward, and when do you expect it? | Text | Yes | 18 includes Working toward one | No |
| **22** | Security Questionnaire | If you have completed a standard security questionnaire (SIG Lite, CAIQ or similar), upload it.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*It can answer many of the questions in the next section.* | File upload | No | 18 includes neither SOC 2 Type II nor ISO 27001 | No |

### Section 4. Security practices

Whole section shown only when 18 includes neither SOC 2 Type II nor ISO 27001, **and** the vendor will handle MinIO data (2 is not None). SOC 2 Type I tests only how controls are designed at one point in time, so a Type I holder answers this section too.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** | **Already asked in the purchase request?** |
|---|---|---|---|---|---|---|
| **23** | Encryption | Do you encrypt MinIO data both in transit and at rest? | Boolean | Yes | Section | No |
| **24** | Multi-Factor Authentication | Do you require multi-factor authentication (MFA) for all access to systems that hold MinIO data? | Boolean | Yes | Section | No |
| **25** | Access Control | Is access to MinIO data limited to staff who need it, and reviewed at least once a year? | Boolean | Yes | Section | No |
| **26** | Vulnerability Scanning | How often do you scan your systems for security vulnerabilities? | Single select: Continuously; Monthly; Quarterly; Less often; We don't | Yes | Section | No |
| **27** | Penetration Testing | When was your last penetration test by an outside firm? | Single select: Within the last 12 months; More than 12 months ago; Never | Yes | Section | Partly: **Compliance Documentation Upload** lists "A recent pen (penetration) test" |
| **28** | Penetration Test Summary | Upload the summary or letter from your most recent penetration test. | File upload | No | 27 is Within the last 12 months | Partly: as 27 |
| **29** | Incident Response Plan | Do you have a written incident response plan, tested at least once a year? | Boolean | Yes | Section | No |
| **30** | Security Training | Do all staff complete security and privacy training at least once a year? | Boolean | Yes | Section | No |
| **31** | Background Checks | Do you background-check staff who can access customer data, where local law allows? | Boolean | Yes | Section | No |
| **32** | Subprocessor Oversight | How do you check the security of the companies that handle MinIO data for you? | Paragraph | Yes | Section, and 8 is Yes | No |
| **33** | Security Policy | Upload your information security policy, if you have one. | File upload | No | Section | No |

### Section 5. Incidents and security contact

Shown to every vendor who receives this form.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** | **Already asked in the purchase request?** |
|---|---|---|---|---|---|---|
| **34** | Security Incidents | Have you had a security incident or data breach affecting customer data in the last 3 years? | Boolean | Yes | Always | No |
| **35** | Security Incident Details | Please explain your Yes answer:`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• What happened and what was affected`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}• What you changed to stop it happening again | Paragraph | Yes | 34 is Yes | No |
| **36** | Breach Notification | If a breach affects MinIO data, how quickly will you tell us? | Single select: Within 24 hours; Within 72 hours; Longer than 72 hours; No set commitment | Yes | 2 is not None | No |
| **37** | Security Contact | Who should MinIO contact about security issues?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*A security team inbox is best, for example security@example.com.* | Contact | Yes | Always | No |

### Section 6. Business and legal

Shown to every vendor who receives this form.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** | **Already asked in the purchase request?** |
|---|---|---|---|---|---|---|
| **38** | Legal and Regulatory Matters | In the last 5 years, has your company, or its parent or subsidiaries, faced any lawsuit, regulatory investigation, enforcement action or penalty that could affect your service to MinIO?`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*Include matters on privacy, security, export controls, anti-money-laundering or anti-corruption.* | Boolean | Yes | Always | No |
| **39** | Legal and Regulatory Details | Please explain your Yes answer: what it concerns, its status, and how it could affect your service to MinIO. | Paragraph | Yes | 38 is Yes | No |
| **40** | Owners | List anyone who owns 25% or more of your company, and their country.`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}*If your company is publicly traded, enter your stock exchange and ticker instead.* | Paragraph | Yes | Always | No |

### Section 7. Attestation and Sign-off

Shown to every vendor who receives this form. Same as Form 1.

| **#** | **Title** | **Description** | **Type and options** | **Required** | **Shown when** | **Already asked in the purchase request?** |
|---|---|---|---|---|---|---|
| **41** | Confirmation | I confirm the answers and information provided on this form are accurate and complete. | Single select, one option: Yes, I confirm | Yes | Always | No |
| **42** | Submitted By | Provide your full name and job title | Text | Yes | Always | No |

### Overlap with the purchase request

Nine questions are asked of the requester in "Submit a purchase request at MinIO" in much the same way: 2, 3, 7, 8, 9, 10, 11, 19 and 20. Six more overlap partly: 1, 14, 15, 18, 27 and 28. They are proposed here anyway, for Anthony to decide. Two ways to treat them:

- **Keep both (recommended for 2, 3 and 7 to 11).** The requester answers at request time, so the approval can be routed; the vendor answers later and knows its own product. Security compares the two. The vendor's answers to 2 and 3 are the more reliable.
- **Collect documents from the vendor only (recommended for 14, 15, 19 and 20).** Requesters often don't have a vendor's SOC 2 report or DPA. The purchase request's Compliance Documentation Upload and Links are already optional, so they can stay for requesters who have the documents, with Form 2 as the place they are expected.

### Why each question

Numbers in brackets are rows in **Question comparison**.

| **#** | **From the old forms** | **Why** |
|---|---|---|
| 1 | Risk Assessment: purpose of the relationship (#40, #41), product description (#36) | Drives the product-specific questions. The old purpose question mixed buying reasons with risk. No "Other" option: Form 2 only goes to technology or data vendors, who fit one of the four types, and "Other" would trigger nothing |
| 2 | Risk Assessment: access to MinIO systems or data (#44), types of data (#46), classification (#47), other regulated data (#48), categories of data collected (#70) | Four overlapping questions merged into one, with the purchase request's options so Security can compare requester and vendor answers. Moved to Section 1 so it can hide Section 2 in one rule |
| 3 | Purchase request: Single Sign-on (SSO) Supported | IT needs SSO and SCIM for Okta; the vendor knows the answer for certain |
| 4 | New | Installed software and hardware need patches; MinIO needs to know for how long |
| 5 | Risk Assessment: business continuity and disaster recovery (#101, #102) | Asked only for online services, where an outage stops MinIO's work |
| 6 | Risk Assessment: offshore or cloud storage (#49, #50), data residency (#51, #52), where data is stored (#72) | Where data sits matters for customer contracts and privacy law (for example GDPR transfers). One question with an example replaces five |
| 7 | Risk Assessment: environments, APIs or repositories accessed (#45), integrations (#105) | Tells Security and IT what access to grant and review |
| 8, 9 | Risk Assessment: third-party vendor management (#68), cloud vendors (#50) | Subprocessors are where most data exposure happens; standard in DPAs and security questionnaires (SIG, CAIQ) |
| 10, 11, 12 | New; the purchase request added AI questions (AI Utilization, AI Training) | Not in the old forms. Whether MinIO data trains AI models is now a standard due diligence question and a DPA clause; the opt-out question gives Legal something to act on |
| 13 | Risk Assessment: retention policy (#71) | What happens to MinIO data at the end of the contract is the practical form of a retention policy |
| 14, 15 | Risk Assessment: data flow diagrams or DPA (#53), compliance documents (#83), links (#84, #85) | DPA and privacy policy only when personal data is involved. Data flow diagrams cut: Security can ask for them |
| 16, 17 | Risk Assessment: insurance including cyber (#91), amount and type (#93) | Cyber insurance only matters when the vendor handles data, so it sits in the data section. Other insurance is in Form 1 |
| 18 to 20 | Risk Assessment: certifications held (#78), compliance documents (#83, #89) | Ramp's due diligence checklist and vendor management guide both name the SOC 2 report. A current SOC 2 Type II or ISO 27001 lets the vendor skip Section 4 |
| 21 | New | Gives Security a date to follow up on, instead of a vendor with nothing |
| 22 | New | SIG Lite and CAIQ are the industry-standard questionnaires; many vendors already have one completed, which saves both sides time |
| 23 to 33 | Risk Assessment: encryption (#54, #55), MFA (#76, #77), access control (#73 to #75), vulnerability scanning (#64, #65), penetration testing (#86 to #88), incident response (#66, #67), training (#69), third-party oversight (#68), security policy (#56 to #58). Background checks new | The core controls a SOC 2 audit would test, asked directly only when there is no SOC 2 Type II or ISO 27001. Yes/No and single choice instead of essays, so answers are comparable. "Do your third-party vendors perform penetration testing" fixed to ask about the vendor itself |
| 34, 35 | Risk Assessment: incidents in the past "three (5)" years (#79, #80) | Period fixed to 3 years. Audit findings dropped: the SOC 2 report covers them |
| 36 | New | Breach notification time is standard in DPAs; GDPR requires controllers to report within 72 hours, so MinIO needs to hear sooner |
| 37 | Risk Assessment: security contact name, title, email, phone (#59 to #62), DPO (#63) | Four fields become one Contact question. DPO dropped: the security contact covers it |
| 38, 39 | Risk Assessment: pending litigation (#81, #82), regulatory investigations (#113, #114), privacy enforcement (#115, #116), export, AML and anti-corruption penalties (#117, #118) | Four question pairs merged into one; Ramp's due diligence checklist lists litigation history |
| 40 | Risk Assessment: beneficial owners 25% or more (#112), ultimate parent (#27), ownership structure (#28) | Lets AP check owners as well as the company on the OFAC list. Public companies give a ticker instead |
| 41, 42 | Risk Assessment: submitter name, title, email, phone, signature, date (#121 to #126) | Same sign-off as Form 1. Ramp records the date and the submitter's account |

### Cut from the Risk Assessment

Everything in the Risk Assessment not used in Form 1 or Form 2, and why:

| **Old questions** | **Why cut** |
|---|---|
| NDA (#14, #15) | Legal holds MinIO's NDAs; asking the vendor to upload one adds nothing |
| Company profile: DBA, incorporation, year established, business type, tax ID, private or public, addresses, registration number, website, contacts (#16 to #34) | In Form 1 or Ramp's Tax details step, or cut (see Form 1) |
| Industry, other products, licences, geographic market, unique aspects, supporting documents (#35, #37 to #39, #42, #43) | Sales information, not due diligence; the purchase request covers what is being bought |
| Data flow diagrams (#53, part) | Security can ask for them when needed |
| Data Protection Officer (#63) | The security contact covers it; many vendors have no DPO |
| Secretary of State verification, business license (#90, #94) | Rarely change a decision; AP's OFAC search and the tax ID check confirm the business |
| Certificate of insurance, professional liability (#91, #92, #95) | In Form 1 (Insurance section) |
| Diversity ownership (#96, #97) | Not asked unless MinIO reports on supplier diversity |
| Payment terms, remit-to address (#98, #99) | AP sets terms; Ramp's Payment details step collects payment addresses |
| Target go-live, support model and SLAs, onboarding requirements, implementation contacts, operational risks, operational documents (#100, #103 to #109) | Belong to the purchase request or the contract and statement of work |
| Sanctions questions and documents (#110, #111, #119) | In Form 1; AP searches the OFAC list |
| References (#120) | Belong in sourcing, before a vendor is chosen |

### Downstream check

| **Item** | **Finding** | **Effect** |
|---|---|---|
| **Documents (SOC 2, DPA, privacy policy, certificates)** | Ramp's vendor profile has a Documents tab with types including SOC 2, Questionnaire, Privacy policy and Certificate of insurance. Ramp's docs don't say whether file uploads on a vendor form are saved there | [TBC: test with a submitted form. If not, Security or AP files them on the vendor's Documents tab] |
| **Expiry** | Ramp sends reminders for contract dates, but its docs describe no expiry tracking for other vendor documents | SOC 2 reports and insurance certificates expire yearly. Someone needs to ask for the new one [TBC: owner] |
| **SSO answer (3)** | No Ramp field; used by IT for Okta set-up | IT reads it on the vendor's form |
| **Routing on answers** | Ramp's docs say Split paths can use answers from custom forms earlier in the workflow | Workflow phase: who reviews answers that need attention (no certification, incidents, AI training, legal matters) [TBC: test] |

### Open items

| **#** | **Item** | **Owner** |
|---|---|---|
| **1** | Contact email in the instructions: Security team or accountspayable@min.io | Anthony |
| **2** | Who reviews Form 2 answers, and who asks for renewed SOC 2 reports and certificates each year | Security; workflow phase |
| **3** | Whether file uploads on vendor forms are saved to the vendor's Documents tab | Test after building |
| **4** | Decisions on the overlapping questions (above) | Anthony |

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
