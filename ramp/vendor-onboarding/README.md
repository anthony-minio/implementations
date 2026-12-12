# Vendor onboarding forms

Review of Ramp's vendor forms, sent to vendors as part of the approval process, alongside the combined purchase request program (`../purchase-request-questionnaire/`). Same approach: capture, then recommend what to keep, cut, add and rephrase.

## Forms in Ramp (2026-12-12)

| **Form** | **Questions** | **Approval workflows** |
|---|---|---|
| **MinIO Vendor Form** | 13 | 4 |
| **MinIO Vendor Onboarding & Risk Assessment Questionnaire** | 112 | 2 |
| **Bank Verification Letter or Voided Check** | 1 | 6 |
| **W-9 or W-8 Tax Form** | 2 | 4 |
| **MinIO Supplier Code of Conduct** | 6 | 5 |
| **Certificate of Insurance** | 1 | 4 |

## Status

All six forms captured 2026-12-12. Working document built with the create-doc skill: edit `sections/`, run `bash tools/build.sh`, and republish `output/vendor-onboarding-forms.html` to https://claude.ai/artifact/944pZKDwAF56QLPxQVLhh2. Never edit `output/` by hand. Screenshots in `screenshots/`, named `YYYYMMDD-nn`.

## Log

| Date | Change |
|---|---|
| 2026-12-12 | Folder created; forms list and first MinIO Vendor Form screenshots saved |
| 2026-12-12 | MinIO Vendor Form screenshots (15); Risk Assessment Questionnaire pasted as text (`RISK-ASSESSMENT-QUESTIONNAIRE-AS-PASTED.md`) |
| 2026-12-12 | Remaining forms captured. Goal agreed: one onboarding form for every vendor, one supplemental form for higher-risk vendors. Working document created with proposed forms |
| 2026-12-12 | Proposed forms redesigned with sections and conditional questions, so vendors see only what applies |
| 2026-12-12 | Supplemental form: no-certification branch expanded (SOC 2 Type I, working toward, or none answer the core security questions) |
| 2026-12-12 | Downstream data check added: no cut until confirmed Ramp, AP or NetSuite do not need the field (tax ID, classification, bank details, payment terms, currency) |
| 2026-12-12 | Ramp docs checked: tax and bank details via native onboarding steps (structured, 1099 and NetSuite), not custom form uploads. Form 1 updated |
