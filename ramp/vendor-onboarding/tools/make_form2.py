#!/usr/bin/env python3
"""Build the Form 2 proposal (enhanced security and compliance screen) and
splice it into sections/03-PROPOSED-FORMS.md, between "## Form 2." and
"## Downstream data check". Edit the tables below and rerun, then
bash tools/build.sh.
"""
import os

os.chdir(os.path.join(os.path.dirname(__file__), ".."))

BR = "`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}"


def cell(s):
    s = s.replace("|", "\\|")
    return BR.join(x.strip() for x in s.split("\n"))


def table(head, rows):
    out = ["| " + " | ".join(f"**{h}**" for h in head) + " |", "|" + "---|" * len(head)]
    for r in rows:
        out.append("| " + " | ".join(cell(c) for c in r) + " |")
    return "\n".join(out)


H = ["#", "Title", "Description", "Type and options", "Required", "Shown when", "Already asked in the purchase request?"]
NO = "No"
NO_CERT = "18 includes neither SOC 2 Type II nor ISO 27001"
SEC = []

SEC.append(("Section 1. Your product or service", "Shown to every vendor who receives this form. Questions 1 and 2 decide what follows: the product-specific questions here, and whether Sections 2 and 4 are shown.", [
    ("**1**", "Service Type", "What are you providing to MinIO? Choose all that apply.", "Multi select: Software or a cloud service we use online (SaaS); Software installed on MinIO systems; Hardware; Services where your team works with MinIO data or systems (for example consulting, contractors, support, or processing data we send you)", "Yes", "Always", "Partly. The requester picks an **Expense Category** and, for IT purchases, **Hardware Classification** or **Software Classification**. Those describe the purchase; this asks the vendor what it will actually provide, and drives the questions below"),
    ("**2**", "Data Types", "Which MinIO or customer data will you see, store or process? Choose all that apply.", "Multi select: None; Customer data; Employee or personal data; Finance data; Source code; Internal documents; Account access (Google, Salesforce, etc). Same options as the purchase request, plus None", "Yes", "Always", "**Yes: Data Classification** (same options). The requester's answer routes the request; the vendor's answer confirms it"),
    ("**3**", "Single Sign-On", "Does your product support single sign-on (SSO) with Okta, and automatic account set-up and removal (SCIM)?", "Single select: Yes, SSO; Yes, SSO and SCIM; No; Not sure. Same answers as the purchase request", "Yes", "1 includes Software or a cloud service we use online", "**Yes: Single Sign-on (SSO) Supported**, but the requester is asked only when Software Classification is New tool or Replacement, and may not know. The vendor's answer is the reliable one"),
    ("**4**", "Security Updates", "How do you provide security updates, and for how long will you support the version MinIO buys?", "Paragraph", "Yes", "1 includes Software installed on MinIO systems or Hardware", NO),
    ("**5**", "Business Continuity", "Do you have a business continuity and disaster recovery plan, tested at least once a year?", "Boolean", "Yes", "1 includes Software or a cloud service we use online", NO),
]))

SEC.append(("Section 2. MinIO data", "Whole section shown only when the vendor will handle MinIO data: 2 is not None.", [
    ("**6**", "Data Location", "Where will MinIO data be stored or processed, and by which cloud or hosting providers?\n*For example: AWS us-east-1 (Virginia, US) and Google Cloud europe-west1 (Belgium).*", "Paragraph", "Yes", "Section", NO),
    ("**7**", "Connection Method", "How will you connect to or receive MinIO data?\n*For example: API access to our Salesforce, a login to our Google Workspace, file uploads, or reports our team sends you.*", "Paragraph", "Yes", "Section", "**Yes: Connectivity and Actions** (how the vendor or tool will connect to our data, and what it will do with it)"),
    ("**8**", "Subprocessors", "Do other companies (subprocessors) handle MinIO data for you?\n*For example: your cloud host, support desk or email provider.*", "Boolean", "Yes", "Section", "**Yes: Third Party Involvement (Other Companies)**"),
    ("**9**", "Subprocessor List", "List each company and what it does with MinIO data, or paste a link to your published subprocessor list.", "Paragraph", "Yes", "8 is Yes", "**Yes: Third Party Connectivity and Actions**"),
    ("**10**", "AI Use", "Does your product or service use AI on MinIO data?\n*For example: features that summarize, classify or generate content from our data.*", "Boolean", "Yes", "Section", "**Yes: AI Utilization**"),
    ("**11**", "AI Training", "Is MinIO data used to train or improve AI models, yours or anyone else's?", "Boolean", "Yes", "10 is Yes", "**Yes: AI Training**"),
    ("**12**", "AI Training Opt-Out", "Can MinIO opt out of its data being used for AI training? If so, how?", "Paragraph", "Yes", "11 is Yes", NO),
    ("**13**", "Data Return and Deletion", "When our contract ends, how and how quickly will you return or delete MinIO data?\n*For example: \"Deleted from all systems, including backups, within 30 days, with written confirmation on request.\"*", "Paragraph", "Yes", "Section", NO),
    ("**14**", "Privacy Documents Upload", "Upload your Data Processing Agreement (DPA) and privacy policy.\n*If you only have links, add them in the next question.*", "File upload", "No", "2 includes Customer data or Employee or personal data", "**Partly: Compliance Documentation Upload** (lists the DPA; not the privacy policy)"),
    ("**15**", "Privacy Documents Links", "Links to your Data Processing Agreement (DPA) and privacy policy, if not uploaded above.\n*Press Enter after each link.*", "Paragraph", "No", "As 14", "**Partly: Compliance Documentation Links**"),
    ("**16**", "Cyber Insurance", "Do you carry cyber liability insurance?", "Boolean", "Yes", "Section", NO),
    ("**17**", "Cyber Insurance Certificate", "Upload a current certificate showing your cyber liability coverage.", "File upload", "Yes", "16 is Yes", NO),
]))

SEC.append(("Section 3. Security certifications", "Shown to every vendor who receives this form. A current SOC 2 Type II report or ISO 27001 certificate means an independent auditor has tested the vendor's controls, so Section 4 is skipped.", [
    ("**18**", "Security Certifications", "Which of these security certifications or reports do you currently hold? Choose all that apply.", "Multi select: SOC 2 Type II; SOC 2 Type I; ISO 27001; FedRAMP; Other (for example PCI DSS or HITRUST); Working toward one; None", "Yes", "Always", "Partly: the requester can upload SOC 2 and ISO 27001 in **Compliance Documentation Upload**, but is not asked which the vendor holds"),
    ("**19**", "Certification Upload", "Upload your current report or certificate.\n*SOC 2 reports should cover a period ending within the last 12 months.*", "File upload", "No (see 20)", "18 includes SOC 2 Type II, SOC 2 Type I, ISO 27001, FedRAMP or Other", "**Yes: Compliance Documentation Upload** (SOC 2, ISO 27001)"),
    ("**20**", "Certification Links", "If your reports are on a trust center, or need an NDA to access, paste the link here.", "Paragraph", "No", "As 19", "**Yes: Compliance Documentation Links**"),
    ("**21**", "Certification Timeline", "Which certification are you working toward, and when do you expect it?", "Text", "Yes", "18 includes Working toward one", NO),
    ("**22**", "Security Questionnaire", "If you have completed a standard security questionnaire (SIG Lite, CAIQ or similar), upload it.\n*It can answer many of the questions in the next section.*", "File upload", "No", NO_CERT, NO),
]))

SEC.append(("Section 4. Security practices", "Whole section shown only when 18 includes neither SOC 2 Type II nor ISO 27001, **and** the vendor will handle MinIO data (2 is not None). SOC 2 Type I tests only how controls are designed at one point in time, so a Type I holder answers this section too.", [
    ("**23**", "Encryption", "Do you encrypt MinIO data both in transit and at rest?", "Boolean", "Yes", "Section", NO),
    ("**24**", "Multi-Factor Authentication", "Do you require multi-factor authentication (MFA) for all access to systems that hold MinIO data?", "Boolean", "Yes", "Section", NO),
    ("**25**", "Access Control", "Is access to MinIO data limited to staff who need it, and reviewed at least once a year?", "Boolean", "Yes", "Section", NO),
    ("**26**", "Vulnerability Scanning", "How often do you scan your systems for security vulnerabilities?", "Single select: Continuously; Monthly; Quarterly; Less often; We don't", "Yes", "Section", NO),
    ("**27**", "Penetration Testing", "When was your last penetration test by an outside firm?", "Single select: Within the last 12 months; More than 12 months ago; Never", "Yes", "Section", "Partly: **Compliance Documentation Upload** lists \"A recent pen (penetration) test\""),
    ("**28**", "Penetration Test Summary", "Upload the summary or letter from your most recent penetration test.", "File upload", "No", "27 is Within the last 12 months", "Partly: as 27"),
    ("**29**", "Incident Response Plan", "Do you have a written incident response plan, tested at least once a year?", "Boolean", "Yes", "Section", NO),
    ("**30**", "Security Training", "Do all staff complete security and privacy training at least once a year?", "Boolean", "Yes", "Section", NO),
    ("**31**", "Background Checks", "Do you background-check staff who can access customer data, where local law allows?", "Boolean", "Yes", "Section", NO),
    ("**32**", "Subprocessor Oversight", "How do you check the security of the companies that handle MinIO data for you?", "Paragraph", "Yes", "Section, and 8 is Yes", NO),
    ("**33**", "Security Policy", "Upload your information security policy, if you have one.", "File upload", "No", "Section", NO),
]))

SEC.append(("Section 5. Incidents and security contact", "Shown to every vendor who receives this form.", [
    ("**34**", "Security Incidents", "Have you had a security incident or data breach affecting customer data in the last 3 years?", "Boolean", "Yes", "Always", NO),
    ("**35**", "Security Incident Details", "Please explain your Yes answer:\n• What happened and what was affected\n• What you changed to stop it happening again", "Paragraph", "Yes", "34 is Yes", NO),
    ("**36**", "Breach Notification", "If a breach affects MinIO data, how quickly will you tell us?", "Single select: Within 24 hours; Within 72 hours; Longer than 72 hours; No set commitment", "Yes", "2 is not None", NO),
    ("**37**", "Security Contact", "Who should MinIO contact about security issues?\n*A security team inbox is best, for example security@example.com.*", "Contact", "Yes", "Always", NO),
]))

SEC.append(("Section 6. Business and legal", "Shown to every vendor who receives this form.", [
    ("**38**", "Legal and Regulatory Matters", "In the last 5 years, has your company, or its parent or subsidiaries, faced any lawsuit, regulatory investigation, enforcement action or penalty that could affect your service to MinIO?\n*Include matters on privacy, security, export controls, anti-money-laundering or anti-corruption.*", "Boolean", "Yes", "Always", NO),
    ("**39**", "Legal and Regulatory Details", "Please explain your Yes answer: what it concerns, its status, and how it could affect your service to MinIO.", "Paragraph", "Yes", "38 is Yes", NO),
    ("**40**", "Owners", "List anyone who owns 25% or more of your company, and their country.\n*If your company is publicly traded, enter your stock exchange and ticker instead.*", "Paragraph", "Yes", "Always", NO),
]))

SEC.append(("Section 7. Attestation and Sign-off", "Shown to every vendor who receives this form. Same as Form 1.", [
    ("**41**", "Confirmation", "I confirm the answers and information provided on this form are accurate and complete.", "Single select, one option: Yes, I confirm", "Yes", "Always", NO),
    ("**42**", "Submitted By", "Provide your full name and job title", "Text", "Yes", "Always", NO),
]))

WH = ["#", "From the old forms", "Why"]
WHY = [
    ("1", "Risk Assessment: purpose of the relationship (#40, #41), product description (#36)", "Drives the product-specific questions. The old purpose question mixed buying reasons with risk. No \"Other\" option: Form 2 only goes to technology or data vendors, who fit one of the four types, and \"Other\" would trigger nothing"),
    ("2", "Risk Assessment: access to MinIO systems or data (#44), types of data (#46), classification (#47), other regulated data (#48), categories of data collected (#70)", "Four overlapping questions merged into one, with the purchase request's options so Security can compare requester and vendor answers. Moved to Section 1 so it can hide Section 2 in one rule"),
    ("3", "Purchase request: Single Sign-on (SSO) Supported", "IT needs SSO and SCIM for Okta; the vendor knows the answer for certain"),
    ("4", "New", "Installed software and hardware need patches; MinIO needs to know for how long"),
    ("5", "Risk Assessment: business continuity and disaster recovery (#101, #102)", "Asked only for online services, where an outage stops MinIO's work"),
    ("6", "Risk Assessment: offshore or cloud storage (#49, #50), data residency (#51, #52), where data is stored (#72)", "Where data sits matters for customer contracts and privacy law (for example GDPR transfers). One question with an example replaces five"),
    ("7", "Risk Assessment: environments, APIs or repositories accessed (#45), integrations (#105)", "Tells Security and IT what access to grant and review"),
    ("8, 9", "Risk Assessment: third-party vendor management (#68), cloud vendors (#50)", "Subprocessors are where most data exposure happens; standard in DPAs and security questionnaires (SIG, CAIQ)"),
    ("10, 11, 12", "New; the purchase request added AI questions (AI Utilization, AI Training)", "Not in the old forms. Whether MinIO data trains AI models is now a standard due diligence question and a DPA clause; the opt-out question gives Legal something to act on"),
    ("13", "Risk Assessment: retention policy (#71)", "What happens to MinIO data at the end of the contract is the practical form of a retention policy"),
    ("14, 15", "Risk Assessment: data flow diagrams or DPA (#53), compliance documents (#83), links (#84, #85)", "DPA and privacy policy only when personal data is involved. Data flow diagrams cut: Security can ask for them"),
    ("16, 17", "Risk Assessment: insurance including cyber (#91), amount and type (#93)", "Cyber insurance only matters when the vendor handles data, so it sits in the data section. Other insurance is in Form 1"),
    ("18 to 20", "Risk Assessment: certifications held (#78), compliance documents (#83, #89)", "Ramp's due diligence checklist and vendor management guide both name the SOC 2 report. A current SOC 2 Type II or ISO 27001 lets the vendor skip Section 4"),
    ("21", "New", "Gives Security a date to follow up on, instead of a vendor with nothing"),
    ("22", "New", "SIG Lite and CAIQ are the industry-standard questionnaires; many vendors already have one completed, which saves both sides time"),
    ("23 to 33", "Risk Assessment: encryption (#54, #55), MFA (#76, #77), access control (#73 to #75), vulnerability scanning (#64, #65), penetration testing (#86 to #88), incident response (#66, #67), training (#69), third-party oversight (#68), security policy (#56 to #58). Background checks new", "The core controls a SOC 2 audit would test, asked directly only when there is no SOC 2 Type II or ISO 27001. Yes/No and single choice instead of essays, so answers are comparable. \"Do your third-party vendors perform penetration testing\" fixed to ask about the vendor itself"),
    ("34, 35", "Risk Assessment: incidents in the past \"three (5)\" years (#79, #80)", "Period fixed to 3 years. Audit findings dropped: the SOC 2 report covers them"),
    ("36", "New", "Breach notification time is standard in DPAs; GDPR requires controllers to report within 72 hours, so MinIO needs to hear sooner"),
    ("37", "Risk Assessment: security contact name, title, email, phone (#59 to #62), DPO (#63)", "Four fields become one Contact question. DPO dropped: the security contact covers it"),
    ("38, 39", "Risk Assessment: pending litigation (#81, #82), regulatory investigations (#113, #114), privacy enforcement (#115, #116), export, AML and anti-corruption penalties (#117, #118)", "Four question pairs merged into one; Ramp's due diligence checklist lists litigation history"),
    ("40", "Risk Assessment: beneficial owners 25% or more (#112), ultimate parent (#27), ownership structure (#28)", "Lets AP check owners as well as the company on the OFAC list. Public companies give a ticker instead"),
    ("41, 42", "Risk Assessment: submitter name, title, email, phone, signature, date (#121 to #126)", "Same sign-off as Form 1. Ramp records the date and the submitter's account"),
]

CUT = [
    ("NDA (#14, #15)", "Legal holds MinIO's NDAs; asking the vendor to upload one adds nothing"),
    ("Company profile: DBA, incorporation, year established, business type, tax ID, private or public, addresses, registration number, website, contacts (#16 to #34)", "In Form 1 or Ramp's Tax details step, or cut (see Form 1)"),
    ("Industry, other products, licences, geographic market, unique aspects, supporting documents (#35, #37 to #39, #42, #43)", "Sales information, not due diligence; the purchase request covers what is being bought"),
    ("Data flow diagrams (#53, part)", "Security can ask for them when needed"),
    ("Data Protection Officer (#63)", "The security contact covers it; many vendors have no DPO"),
    ("Secretary of State verification, business license (#90, #94)", "Rarely change a decision; AP's OFAC search and the tax ID check confirm the business"),
    ("Certificate of insurance, professional liability (#91, #92, #95)", "In Form 1 (Insurance section)"),
    ("Diversity ownership (#96, #97)", "Not asked unless MinIO reports on supplier diversity"),
    ("Payment terms, remit-to address (#98, #99)", "AP sets terms; Ramp's Payment details step collects payment addresses"),
    ("Target go-live, support model and SLAs, onboarding requirements, implementation contacts, operational risks, operational documents (#100, #103 to #109)", "Belong to the purchase request or the contract and statement of work"),
    ("Sanctions questions and documents (#110, #111, #119)", "In Form 1; AP searches the OFAC list"),
    ("References (#120)", "Belong in sourcing, before a vendor is chosen"),
]

md = []
md.append("""## Form 2. Enhanced security and compliance screen (proposal)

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
""")
for name, note, rows in SEC:
    md.append(f"### {name}\n\n{note}\n")
    md.append(table(H, rows) + "\n")

md.append("""### Overlap with the purchase request

Nine questions are asked of the requester in "Submit a purchase request at MinIO" in much the same way: 2, 3, 7, 8, 9, 10, 11, 19 and 20. Six more overlap partly: 1, 14, 15, 18, 27 and 28. They are proposed here anyway, for Anthony to decide. Two ways to treat them:

- **Keep both (recommended for 2, 3 and 7 to 11).** The requester answers at request time, so the approval can be routed; the vendor answers later and knows its own product. Security compares the two. The vendor's answers to 2 and 3 are the more reliable.
- **Collect documents from the vendor only (recommended for 14, 15, 19 and 20).** Requesters often don't have a vendor's SOC 2 report or DPA. The purchase request's Compliance Documentation Upload and Links are already optional, so they can stay for requesters who have the documents, with Form 2 as the place they are expected.

### Why each question

Numbers in brackets are rows in **Question comparison**.
""")
md.append(table(WH, WHY) + "\n")
md.append("""### Cut from the Risk Assessment

Everything in the Risk Assessment not used in Form 1 or Form 2, and why:
""")
md.append(table(["Old questions", "Why cut"], CUT) + "\n")
md.append("""### Downstream check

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
""")

p = "sections/03-PROPOSED-FORMS.md"
s = open(p).read()
i = s.index("## Form 2.")
j = s.index("## Downstream data check")
s = s[:i] + "\n".join(md).rstrip() + "\n\n" + s[j:]
open(p, "w").write(s)
print("Form 2 written")
