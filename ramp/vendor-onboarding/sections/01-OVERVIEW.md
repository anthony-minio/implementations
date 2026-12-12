# Overview

Ramp's vendor forms are sent to vendors as a step in an approval workflow (Ramp: "Create and send vendor forms as part of your approval process"). MinIO has six today. This document captures them and proposes a simpler design.

## Goal

Agreed with Anthony 2026-12-12:

| | |
|---|---|
| **Onboarding form** | One form sent to every new vendor |
| **Supplemental form** | A second form for higher-risk vendors only: software, hardware, and any vendor that will see or store MinIO or customer data |

## Forms in Ramp today

| **Form** | **Questions** | **Approval workflows** | **What it is** |
|---|---|---|---|
| **MinIO Vendor Form** | 13 | 4 | Company and contact details. Instructions say it is for vendors that are not software or professional services |
| **MinIO Vendor Onboarding & Risk Assessment Questionnaire** | 112 | 2 | Full due diligence: company, data, security, legal, insurance, continuity, sanctions, references |
| **Bank Verification Letter or Voided Check** | 1 | 6 | Bank details document |
| **W-9 or W-8 Tax Form** | 2 | 4 | Tax form |
| **MinIO Supplier Code of Conduct** | 6 | 5 | Consent to the Supplier Code of Conduct |
| **Certificate of Insurance** | 1 | 4 | Insurance certificate, if applicable |

Today a vendor can receive up to five separate forms, and the two main forms are chosen by the same split as the old purchase request programs (software and services versus everything else), which the combined program no longer uses.
