# Question comparison

Every question on the six vendor forms in Ramp today, numbered 1 to 136 across all forms. Follow-up questions (shown only on a given answer) have their own row and name the question they follow. Wording as in Ramp, without the required-field asterisk.

- **Purchase req**: the comparable question already asked of the requester in the combined program, "Submit a purchase request at MinIO". "Partly" means it covers some of the same ground. A dash means the requester is not asked.
- **Duplicate**: other vendor form questions that ask the same thing, by number. "Partly" means they overlap. Numbers link to the row.
- A Google Sheets copy with working links is in `output/vendor-question-comparison.csv` (File > Import, "Replace spreadsheet" or "Create new spreadsheet", so the table lands on the first tab).

| **Source** | **Questions** | **Numbers** |
|---|---|---|
| **MinIO Vendor Form** | 13 | 1 to 13 |
| **Risk Assessment** | 113 | 14 to 126 |
| **Bank Verification** | 1 | 127 |
| **W-9 or W-8** | 2 | 128 to 129 |
| **Code of Conduct** | 6 | 130 to 135 |
| **Certificate of Insurance** | 1 | 136 |

28 of the 136 rows are follow-ups. 20 questions have a comparable purchase request question and 22 more partly overlap one. 49 questions have a duplicate on another vendor form question and 29 more partly overlap one.

The Risk Assessment parses to 113 questions; Ramp counts 112. The difference is likely the two "Include relevant links" fields (#84, #85), which may count as one question in Ramp. [TBC]

| **#** | **Source** | **Question** | **Purchase req** | **Duplicate** |
|---|---|---|---|---|
| [1]{#q1} | MinIO Vendor Form | Legal Company Name | Partly: Vendor | [#16](#q16), [#132](#q132) |
| [2]{#q2} | MinIO Vendor Form | Country of Incorporation | - | [#18](#q18) |
| [3]{#q3} | MinIO Vendor Form | Year Established | - | [#20](#q20) |
| [4]{#q4} | MinIO Vendor Form | Company Website | Vendor Details | [#29](#q29) |
| [5]{#q5} | MinIO Vendor Form | Primary Industry/Service Category | Partly: Expense Category | [#35](#q35) |
| [6]{#q6} | MinIO Vendor Form | Primary Contact Name | Vendor Details | [#30](#q30) |
| [7]{#q7} | MinIO Vendor Form | Title/Role | - | [#31](#q31) |
| [8]{#q8} | MinIO Vendor Form | Email Address | Vendor Details | [#32](#q32) |
| [9]{#q9} | MinIO Vendor Form | Phone Number | - | [#33](#q33) |
| [10]{#q10} | MinIO Vendor Form | Secondary Contact | - | [#34](#q34); partly [#106](#q106) |
| [11]{#q11} | MinIO Vendor Form | Headquarters Address | Vendor Details | [#24](#q24); partly [#25](#q25), [#99](#q99) |
| [12]{#q12} | MinIO Vendor Form | Vendor net payment terms | Payment Terms | [#98](#q98) |
| [13]{#q13} | MinIO Vendor Form | Submitted By (Name) | - | [#121](#q121); partly [#133](#q133) |
| [14]{#q14} | Risk Assessment | Do you have an active NDA with MinIO? | - | - |
| [15]{#q15} | Risk Assessment | If Yes, Please upload (follow-up to #14) | - | - |
| [16]{#q16} | Risk Assessment | Legal Company Name | Partly: Vendor | [#1](#q1), [#132](#q132) |
| [17]{#q17} | Risk Assessment | Doing Business As (DBA) | Partly: Vendor | - |
| [18]{#q18} | Risk Assessment | Country of Incorporation | - | [#2](#q2) |
| [19]{#q19} | Risk Assessment | State of Incorporation (if US-based) | - | - |
| [20]{#q20} | Risk Assessment | Year Established | - | [#3](#q3) |
| [21]{#q21} | Risk Assessment | Business Type | - | - |
| [22]{#q22} | Risk Assessment | Employer Identification Number (EIN) / Tax Identification Number (TIN) | - | partly [#128](#q128), [#129](#q129) |
| [23]{#q23} | Risk Assessment | Is your company Privately Owned or Publicly Traded? | - | - |
| [24]{#q24} | Risk Assessment | Headquarters Address | Vendor Details | [#11](#q11); partly [#25](#q25), [#99](#q99) |
| [25]{#q25} | Risk Assessment | Registered Address (if different from Headquarters) | Partly: Vendor Details | partly [#11](#q11), [#24](#q24) |
| [26]{#q26} | Risk Assessment | Company Registration Number | - | - |
| [27]{#q27} | Risk Assessment | Ultimate Parent Company (if applicable) | - | partly [#28](#q28), [#112](#q112) |
| [28]{#q28} | Risk Assessment | Ownership Structure (attach organizational chart if available) | - | partly [#27](#q27), [#112](#q112) |
| [29]{#q29} | Risk Assessment | Website | Vendor Details | [#4](#q4) |
| [30]{#q30} | Risk Assessment | Primary Contact Name | Vendor Details | [#6](#q6) |
| [31]{#q31} | Risk Assessment | Title | - | [#7](#q7) |
| [32]{#q32} | Risk Assessment | Email address | Vendor Details | [#8](#q8) |
| [33]{#q33} | Risk Assessment | Phone Number: | - | [#9](#q9) |
| [34]{#q34} | Risk Assessment | Secondary Contact Information (optional) | - | [#10](#q10); partly [#106](#q106) |
| [35]{#q35} | Risk Assessment | Primary Industry / Service Category | Partly: Expense Category | [#5](#q5) |
| [36]{#q36} | Risk Assessment | Description of Product / Service Provided | Request Description | - |
| [37]{#q37} | Risk Assessment | What other products or services do you offer? | - | - |
| [38]{#q38} | Risk Assessment | Regulatory Licenses Held (if any) | - | - |
| [39]{#q39} | Risk Assessment | Geographic Market Served | - | - |
| [40]{#q40} | Risk Assessment | Purpose of Vendor Relationship ( Select all that apply) | Partly: Request Description; Business Justification | - |
| [41]{#q41} | Risk Assessment | If other, Please specify (follow-up to #40) | Partly: Request Description | - |
| [42]{#q42} | Risk Assessment | Are there any unique aspects of your business model or service delivery relevant to this engagement? | - | - |
| [43]{#q43} | Risk Assessment | Please attach supporting documentation as necessary to clarify your business profile or regulatory status | - | - |
| [44]{#q44} | Risk Assessment | Will your product/service require access to MinIO systems or customer data? | Data Visibility and Processing | - |
| [45]{#q45} | Risk Assessment | Which MinIO environments, APIs, or data repositories will your organization access? (follow-up to #44) | Connectivity and Actions | partly [#105](#q105) |
| [46]{#q46} | Risk Assessment | What type(s) of data will be accessed? (follow-up to #44) | Data Classification | [#70](#q70); partly [#47](#q47) |
| [47]{#q47} | Risk Assessment | Please specify the classification of data to be accessed: (follow-up to #44) | Data Classification | partly [#46](#q46), [#70](#q70) |
| [48]{#q48} | Risk Assessment | Other regulated data (please specify) (follow-up to #47) | Partly: Data Classification | - |
| [49]{#q49} | Risk Assessment | Does your company offshore or store any data in the cloud as part of this engagement? (follow-up to #44) | Partly: Third Party Involvement (Other Companies) | partly [#72](#q72) |
| [50]{#q50} | Risk Assessment | If yes, please specify the vendor(s), location(s), and process: (follow-up to #49) | Partly: Third Party Involvement (Other Companies) | [#72](#q72) |
| [51]{#q51} | Risk Assessment | Are there any data residency or localization requirements applicable to your company or this engagement? (follow-up to #44) | - | - |
| [52]{#q52} | Risk Assessment | If yes, please describe (follow-up to #51) | - | - |
| [53]{#q53} | Risk Assessment | Please Attach any relevant data flow diagrams, data processing agreements, or supporting documentation as appropriate. | Partly: Compliance Documentation Upload | partly [#83](#q83) |
| [54]{#q54} | Risk Assessment | Do you encrypt personal data in transit and at rest? | - | - |
| [55]{#q55} | Risk Assessment | If yes, please describe the encryption standards and protocols used: (follow-up to #54) | - | - |
| [56]{#q56} | Risk Assessment | Do you have a formal Information Security Program in place? | - | - |
| [57]{#q57} | Risk Assessment | If yes, please provide a summary or attach your Information Security Policy below. (follow-up to #56) | Partly: Compliance Documentation Upload | [#58](#q58) |
| [58]{#q58} | Risk Assessment | If yes, please attach your Information Security Policy (follow-up to #56) | Partly: Compliance Documentation Upload | [#57](#q57) |
| [59]{#q59} | Risk Assessment | Security Contact Name: | - | - |
| [60]{#q60} | Risk Assessment | Position Title | - | - |
| [61]{#q61} | Risk Assessment | Email address | - | - |
| [62]{#q62} | Risk Assessment | Phone Number | - | - |
| [63]{#q63} | Risk Assessment | Who is your Data Protection Officer (DPO), and what are their responsibilities? | - | - |
| [64]{#q64} | Risk Assessment | Do you regularly scan your systems for public vulnerabilities? | - | - |
| [65]{#q65} | Risk Assessment | If yes, please describe the frequency and tools used: (follow-up to #64) | - | - |
| [66]{#q66} | Risk Assessment | Please provide a summary or upload your Incident Response Plan below, including escalation procedures and notification timelines. [Attach file] | - | [#67](#q67) |
| [67]{#q67} | Risk Assessment | Please upload Incident Response Plan if Applicable | - | [#66](#q66) |
| [68]{#q68} | Risk Assessment | How do you vet and manage third-party vendors with access to MinIO systems or data? | Partly: Third Party Involvement (Other Companies) | - |
| [69]{#q69} | Risk Assessment | What employee training is provided on data privacy and information security? | - | - |
| [70]{#q70} | Risk Assessment | Please list the specific categories of customer/employee/user data of COMPANY that will be collected. | Data Classification | [#46](#q46); partly [#47](#q47) |
| [71]{#q71} | Risk Assessment | Describe the retention policy of such data. | - | - |
| [72]{#q72} | Risk Assessment | Describe how and where COMPANY data is stored. If you use cloud computing services, which providers | Partly: Third Party Involvement (Other Companies) | [#50](#q50); partly [#49](#q49) |
| [73]{#q73} | Risk Assessment | If employees will have access to COMPANY data, describe any applicable policies, procedures and training governing such employee’s access to customer data. | - | - |
| [74]{#q74} | Risk Assessment | Do you have access control measures in place to ensure data is accessed strictly on a need-to-know basis? | - | - |
| [75]{#q75} | Risk Assessment | Please describe your access control framework and review process: (follow-up to #74) | - | - |
| [76]{#q76} | Risk Assessment | Do you require Multi-Factor Authentication (MFA) for all remote or privileged access? | - | - |
| [77]{#q77} | Risk Assessment | If yes, please specify the MFA technologies in use: (follow-up to #76) | - | - |
| [78]{#q78} | Risk Assessment | List all security and privacy certifications or attestations currently held (e.g., ISO 27001, SOC 2, GDPR, CCPA, FedRAMP): | Partly: Compliance Documentation Upload; Compliance Documentation Links | partly [#83](#q83) |
| [79]{#q79} | Risk Assessment | Have you experienced any material security incidents or data breaches in the past three (5) years? If recent third-party audit reports identified any security gaps or issues, briefly summarize such issues and the steps taken to fully resolve them. Please also provide a copy of such audit reports. | - | - |
| [80]{#q80} | Risk Assessment | If yes, please describe the nature of the incident(s), impact, and remediation steps taken: (follow-up to #79) | - | - |
| [81]{#q81} | Risk Assessment | Are there any pending litigation matters that may impact your ability to deliver services to MinIO? | - | partly [#113](#q113), [#115](#q115) |
| [82]{#q82} | Risk Assessment | If yes, please provide details: (follow-up to #81) | - | partly [#114](#q114), [#116](#q116) |
| [83]{#q83} | Risk Assessment | Please upload your current compliance documents, including any applicable SOC 2 Report, ISO 27001 Certification, most recent penetration test summary (within the last 12 months), Data Processing Agreement (DPA), GDPR/CCPA compliance statement, and Privacy Policy. Link fields are below to add links | Compliance Documentation Upload | partly [#53](#q53), [#78](#q78), [#84](#q84), [#85](#q85), [#88](#q88), [#89](#q89) |
| [84]{#q84} | Risk Assessment | Include relevant links (description: GDPR/CCPA Compliance Statement) | Compliance Documentation Links | partly [#83](#q83) |
| [85]{#q85} | Risk Assessment | Include relevant links (description: Privacy Policy) | Compliance Documentation Links | partly [#83](#q83) |
| [86]{#q86} | Risk Assessment | Do your third-party vendors perform regular penetration testing? | - | - |
| [87]{#q87} | Risk Assessment | If yes, Please provide a summary of penetration testing (follow-up to #86) | - | [#88](#q88) |
| [88]{#q88} | Risk Assessment | Penetration Testing Summary (attach if available) (follow-up to #86) | Partly: Compliance Documentation Upload | [#87](#q87); partly [#83](#q83) |
| [89]{#q89} | Risk Assessment | Please upload any additional supporting compliance documentation | Compliance Documentation Upload | partly [#83](#q83) |
| [90]{#q90} | Risk Assessment | Secretary of State Verification (Optional) | - | partly [#94](#q94) |
| [91]{#q91} | Risk Assessment | Please upload Certificate of Insurance ( Including Cyber Liability Coverage) | - | [#95](#q95), [#136](#q136); partly [#93](#q93) |
| [92]{#q92} | Risk Assessment | please upload Professional Liability Insurance Certificate ( if applicable) | - | partly [#136](#q136) |
| [93]{#q93} | Risk Assessment | Please specify the amount of Insurance and type of coverage maintained by your organization. | - | partly [#91](#q91), [#95](#q95) |
| [94]{#q94} | Risk Assessment | Please upload Business License | - | partly [#90](#q90) |
| [95]{#q95} | Risk Assessment | Please upload Liability Insurance Certificate (if applicable) | - | [#91](#q91), [#136](#q136); partly [#93](#q93) |
| [96]{#q96} | Risk Assessment | Diversity Ownership Status | - | - |
| [97]{#q97} | Risk Assessment | If other, please specify (follow-up to #96) | - | - |
| [98]{#q98} | Risk Assessment | Vendor net payment terms | Payment Terms | [#12](#q12) |
| [99]{#q99} | Risk Assessment | Remit-To or Operational Address (if different from Headquarters) | Partly: Vendor Details | partly [#11](#q11), [#24](#q24) |
| [100]{#q100} | Risk Assessment | Target Go- Live Date or Implementation Deadline | Partly: Frequency (start date) | - |
| [101]{#q101} | Risk Assessment | Business Continuity and Disaster Recovery Plan (Please upload if available) | - | - |
| [102]{#q102} | Risk Assessment | If yes, please upload a summary or attach the relevant documentation (follow-up to #101) | - | - |
| [103]{#q103} | Risk Assessment | Please describe your support model (e.g., hours of operation, escalation procedures, response times) and upload standard SLAs if available. | - | [#104](#q104) |
| [104]{#q104} | Risk Assessment | Please upload SLA's if available | - | [#103](#q103) |
| [105]{#q105} | Risk Assessment | Please describe any specific onboarding requirements, technical integrations, or dependencies necessary for successful implementation with MinIO systems. | Partly: Connectivity and Actions | partly [#45](#q45) |
| [106]{#q106} | Risk Assessment | Please provide Key contacts for Implementation and Support | Partly: Vendor Details | partly [#10](#q10), [#34](#q34) |
| [107]{#q107} | Risk Assessment | Are there any anticipated operational risks, dependencies, or constraints that may impact service delivery? | - | - |
| [108]{#q108} | Risk Assessment | If yes, please describe: (follow-up to #107) | - | - |
| [109]{#q109} | Risk Assessment | Please upload any additional documentation relevant to your operational processes, support structure, or technical integration requirements | - | - |
| [110]{#q110} | Risk Assessment | Does your company, or any of its parent, subsidiaries, or controlled entities, conduct business in or with any country, individual, or entity that is currently subject to U.S. trade sanctions or embargoes (e.g., Cuba, Iran, North Korea, Syria, Russia)? | - | partly [#117](#q117) |
| [111]{#q111} | Risk Assessment | If yes, please explain: (follow-up to #110) | - | - |
| [112]{#q112} | Risk Assessment | Please disclose all beneficial owners with 25% or more ownership in your organization. | - | partly [#27](#q27), [#28](#q28) |
| [113]{#q113} | Risk Assessment | Are there any pending regulatory investigations or enforcement actions involving your company, parent, subsidiaries, or controlled entities? | - | partly [#81](#q81) |
| [114]{#q114} | Risk Assessment | If yes, please provide details (follow-up to #113) | - | partly [#82](#q82) |
| [115]{#q115} | Risk Assessment | Are you subject to any enforcement actions, investigations or litigation related to privacy or information security? | - | partly [#81](#q81) |
| [116]{#q116} | Risk Assessment | If yes, Please provide details (follow-up to #115) | - | partly [#82](#q82) |
| [117]{#q117} | Risk Assessment | Has your organization, or any of its parent, subsidiaries, or controlled entities, been subject to any sanctions, fines, or penalties related to export controls, AML, or anti-corruption laws in the past five (5) years? | - | partly [#110](#q110) |
| [118]{#q118} | Risk Assessment | If yes, please explain (follow-up to #117) | - | - |
| [119]{#q119} | Risk Assessment | Please upload Supporting Documentation (Sanctions Compliance, Beneficial Ownership, Regulatory Investigations) | - | - |
| [120]{#q120} | Risk Assessment | Please provide references from previous clients, partners, or relevant organizations who can validate your company’s reputation and performance history. At least two references are required; three are preferred. | - | - |
| [121]{#q121} | Risk Assessment | Submitter Name: | - | [#13](#q13), [#133](#q133) |
| [122]{#q122} | Risk Assessment | Title: | - | [#134](#q134) |
| [123]{#q123} | Risk Assessment | Email | - | - |
| [124]{#q124} | Risk Assessment | Phone | - | - |
| [125]{#q125} | Risk Assessment | Authorized Signature ( Typed ) | - | - |
| [126]{#q126} | Risk Assessment | Date of submission | - | [#135](#q135) |
| [127]{#q127} | Bank Verification | Please Upload your bank verification letter. | - | - |
| [128]{#q128} | W-9 or W-8 | Please upload your completed and signed W-9 or applicable W-8 tax form. | - | [#129](#q129); partly [#22](#q22) |
| [129]{#q129} | W-9 or W-8 | Upload contracts or documents | - | [#128](#q128); partly [#22](#q22) |
| [130]{#q130} | Code of Conduct | Do you electronically consent to MinIO's Vendor Code of Conduct? | - | - |
| [131]{#q131} | Code of Conduct | If you do not consent, Please explain why (follow-up to #130) | - | - |
| [132]{#q132} | Code of Conduct | Company Name: | - | [#1](#q1), [#16](#q16) |
| [133]{#q133} | Code of Conduct | Name: | - | [#121](#q121); partly [#13](#q13) |
| [134]{#q134} | Code of Conduct | Title | - | [#122](#q122) |
| [135]{#q135} | Code of Conduct | Select a date | - | [#126](#q126) |
| [136]{#q136} | Certificate of Insurance | Upload contracts or documents (description: "Proof of active business insurance coverage") | - | [#91](#q91), [#95](#q95); partly [#92](#q92) |
