# Current forms

Captured 2026-12-12 from screenshots (`screenshots/`) and, for the risk questionnaire, text pasted by Anthony (`RISK-ASSESSMENT-QUESTIONNAIRE-AS-PASTED.md`). Titles as in Ramp.

## MinIO Vendor Form

**Vendor instructions:** "This form is for general vendor requests that do not involve SaaS/software or professional services.**"

| **#** | **Question** | **Type** | **Required** |
|---|---|---|---|
| **1** | Legal Company Name | Text | Yes |
| **2** | Country of Incorporation | Text | Yes |
| **3** | Year Established | Number | Yes |
| **4** | Company Website | Link | No |
| **5** | Primary Industry/Service Category | Text | Yes |
| **6** | Primary Contact Name | Text | Yes |
| **7** | Title/Role | Text | Yes |
| **8** | Email Address | Email | Yes |
| **9** | Phone Number | Number | Yes |
| **10** | Secondary Contact | Text, description "optional" | No |
| **11** | Headquarters Address | Address | No |
| **12** | Vendor net payment terms | Vendor net payment terms | No |
| **13** | Submitted By (Name) | Text | Yes |

## Bank Verification Letter or Voided Check

**Vendor instructions:** "Please upload your completed Bank Verification Letter or Voided Check"

| **#** | **Question** | **Type** | **Required** |
|---|---|---|---|
| **1** | Please Upload your bank verification letter. | File upload | No |

## W-9 or W-8 Tax Form

**Vendor instructions:** "Please upload a completed and signed W-9 or applicable W-8 tax form."

| **#** | **Question** | **Type** | **Required** |
|---|---|---|---|
| **1** | Please upload your completed and signed W-9 or applicable W-8 tax form. | Text. Ramp flags it "Remove sensitive data question" | No |
| **2** | Upload contracts or documents | File upload | Yes |

## MinIO Supplier Code of Conduct

**Vendor instructions:** "Please review MinIO's Vendor Code of Conduct: https://www.min.io/legal/supplier-code-of-conduct"

| **#** | **Question** | **Type** | **Required** |
|---|---|---|---|
| **1** | Do you electronically consent to MinIO's Vendor Code of Conduct? Description: "By selecting "Yes," you confirm that you have reviewed the Supplier Code of Conduct linked above and agree to comply with its requirements." Options: Yes, I electronically consent; No, I do not consent | Choice | Yes |
| **2** | If you do not consent, Please explain why | Text, shown on "No" | Yes |
| **3** | Company Name: Description: "For questions or guidance, reach out to Compliance (compliance@minio.io) or Legal (legal@minio.io)." | Text | Yes |
| **4** | Name: | Text | Yes |
| **5** | Title | Text | Yes |
| **6** | Select a date | Date | Yes |

## Certificate of Insurance

**Vendor instructions:** "Please upload a Certificate of Insurance, if applicable based on the nature of the engagement."

| **#** | **Question** | **Type** | **Required** |
|---|---|---|---|
| **1** | Upload contracts or documents. Description: "Proof of active business insurance coverage" | File upload | [TBC: not marked required in the preview] |

## MinIO Vendor Onboarding & Risk Assessment Questionnaire

Grouped by topic. Ramp counts 112 questions, including follow-ups shown on "Yes". The opening text estimates 30 to 45 minutes to complete. Answer options were not in the paste.

| **Topic** | **Questions** |
|---|---|
| **NDA** | Active NDA with MinIO (upload if yes) |
| **Company profile** | Legal company name; DBA; country and state of incorporation; year established; business type; EIN / TIN; private or public; headquarters address; registered address; company registration number; ultimate parent; ownership structure; website |
| **Contacts** | Primary contact name, title, email, phone; secondary contact |
| **Products and relationship** | Industry / service category; description of product or service; other products or services offered; regulatory licenses; geographic market; purpose of the relationship (with Other); unique aspects of the business model; supporting documents |
| **Data access and handling** | Access to MinIO systems or customer data, then: environments or APIs accessed; data types; data classification (with Other regulated data); offshoring or cloud storage (vendors, locations); data residency requirements; data flow diagrams or DPA upload; categories of MinIO data collected; retention policy; where data is stored; employee access policies |
| **Security program** | Encryption in transit and at rest; formal information security program (summary and policy upload); security contact name, title, email, phone; Data Protection Officer; vulnerability scanning; incident response plan; third-party vendor management; staff training; need-to-know access control; MFA; certifications held |
| **Incidents and legal** | Security incidents or breaches in the past "three (5)" years, with audit findings; pending litigation affecting delivery; privacy or security enforcement actions |
| **Compliance documents** | Upload SOC 2, ISO 27001, penetration test (last 12 months), DPA, GDPR / CCPA statement, privacy policy, with link fields; third-party penetration testing; additional documents; Secretary of State verification |
| **Insurance and licences** | Certificate of insurance including cyber liability; professional liability certificate; amount and type of coverage; business license; liability insurance certificate |
| **Diversity** | Diversity ownership status (with Other) |
| **Commercial** | Vendor net payment terms; remit-to or operational address; target go-live or implementation deadline |
| **Continuity and support** | Business continuity and disaster recovery plan; support model and SLAs; onboarding or integration requirements; implementation and support contacts; operational risks; supporting documents |
| **Sanctions, ownership and regulatory** | Business with sanctioned countries or parties; beneficial owners with 25% or more; pending regulatory investigations; sanctions, fines or penalties for export control, AML or anti-corruption in the past five years; supporting documents |
| **References** | Two to three references, each with name, company, title, email, phone, relationship and context |
| **Attestation** | Submitter name, title, email, phone; typed signature; date |
