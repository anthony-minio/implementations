# Hand-off notes

For picking this project up in a new session. Updated 2026-12-11.

## Where things are

- Branch: `claude/quirky-mendel-faascs` in `anthony-minio/implementations` (no `main`; commit and push to this branch).
- Project folder: `ramp/purchase-request-questionnaire/`. `README.md` has the plan and a dated log of every decision.
- Review document (create-doc skill): `python3 tools/make_sections.py` regenerates `sections/01-SUMMARY.md` and `sections/02-ALL-QUESTIONS.md` from the capture files and `CATEGORIES.md`. `sections/03-PROPOSED-QUESTIONS.md` and `sections/04-COMBINED-PROGRAM-REVIEW.md` are hand-written. Build with `bash tools/build.sh`; publish `output/purchase-request-questions.html` to the same Artifact: https://claude.ai/artifact/WHhQAHwfQ5gprRZ2fi8HKc
- Original programs captured: `GENERAL-PROCUREMENT.md` (28 questions), `PROFESSIONAL-SERVICES.md` (32), `SOFTWARE-SAAS.md` (40), `REFERRAL-PARTNER.md` (out of scope). `CATEGORIES.md`: 100 questions to 49 distinct (IDs D1.1 to D10.3, DO.1, DO.2).
- Chart of accounts: `COA-EXPENSE-ACCOUNTS.md`. Request categories mapped one per account in `sections/03-PROPOSED-QUESTIONS.md`.
- Combined program as built by Anthony: screenshots `screenshots/combined-program/` (2026-12-11), reviewed in `sections/04-COMBINED-PROGRAM-REVIEW.md` with full logic.

## Decisions so far

- Scope: combine General Procurement, Software / SaaS and Professional Services into one program. Referral Partner and the two group B programs are out of scope.
- Request name, Frequency and Amount must come first, in that order; titles and descriptions can change. Other defaults can move or be deleted.
- Order follows what approvers need first: cost, what, why; then due diligence and documents.
- Expense Category maps one name to one account; capitalized items have their own "over $5,000 per item" names (threshold TBC with Finance).
- Business purpose, outcome, impact and success measures combined into Business Justification.
- Revenue questions: two (Pipeline Impact, Target Accounts), in plain language for junior staff. GTM alignment dropped.
- Security: Anthony built Compliance Specifics from the recommendation, with AI questions added.
- Ramp facts: recurring amount is per billing period and Ramp totals the term; line items can have their own dates; Ramp has a User question type, Boolean and Number types; sections can have their own conditions; answers can be limited by rules.

## Anthony's preferences

- Descriptions short and plain; examples help; written for junior staff.
- Wants recommendations with reasons, then decides; record decisions in the doc and README log.
- Sends screenshots in batches and may say "no need to react" until done.

## Next steps

1. Anthony to respond to the observations in `sections/04-COMBINED-PROGRAM-REVIEW.md` (timeline, SOC 2, vendor details, payment terms, Request Type rule for existing vendors, wording fixes).
2. Vendor onboarding forms: `ramp/vendor-onboarding/` (README, screenshots, `RISK-ASSESSMENT-QUESTIONNAIRE-AS-PASTED.md`). Working document there (create-doc), published at https://claude.ai/artifact/944pZKDwAF56QLPxQVLhh2. Goal: one onboarding form for every vendor plus a supplemental security and risk form for higher-risk vendors. Draft of both forms awaiting Anthony's review.
3. Approval workflows: program uses "Modular PR Flow" (11 steps). FS-141 has the approval matrix and routing (benefits to Tamara, recruiting / contingent workforce to Erik Berg, IT to Mikey; Sheng, Jasmine >= $5,000 for purchase requests, Garima >= $10,000).
4. Open TBCs: Frequency options; one-time fees on recurring requests; day count (364 vs 365); capitalization threshold; which categories are bought by PO (benefits, insurance, licenses, memberships); whether a User answer can route approvals.

Asana: FS-76 (this project) and FS-141 (Ramp modifications following 11/9 meeting) in the Finsys project.
