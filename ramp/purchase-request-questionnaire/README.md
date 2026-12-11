# Purchase request questionnaire

Building a unified program questionnaire for purchase requests in Ramp: combine the multi-path intake into a single path, or fewer paths, with logical question flow and conditional question presentation.

## Asana

| Ticket | Name | Relation |
|---|---|---|
| FS-76 | Propose new intake question list and logic in Ramp | This project. https://app.asana.com/1/163565154279805/project/1219443754801875/task/1219908053038854 |
| FS-141 | Ramp modifcations following 11/9 meeting | Related. Sets the before spend approval matrix and PO routing the purchase request workflow has to follow. https://app.asana.com/1/163565154279805/project/1219443754801875/task/1220393082705369 |

Steps, from FS-76:

1. Capture questions posed in each path
2. Revise questions
3. Determine conditional gating
4. Determine any workflow updates needed
5. Demo
6. Launch

From FS-141, the parts that touch purchase requests (verbatim):

- Before spend workflows approval matrix
  - Sheng approves everything
  - Sheng + Jasmine >=$1,000 ($5,000 for purchase request)
  - Sheng + Jasmine + Garima >=$10,000
- Before spend workflows functional changes
  - Anything coded to benefits (check COA) goes to Tamara in addition to Susie (POs)
  - Anything coded to external recruiting / contingent workforce (check COA) goes to Erik Berg (POs)
  - IT spend should go to Mikey (should already but double check) (POs)

## Plan

Agreed with Anthony 2026-11-20.

| Group | Programs | Goal |
|---|---|---|
| A | General Procurement Request, Software / SaaS Purchase Request, Professional Services Purchase Request | Combine into one program if possible |
| Out of scope | Referral Partner Request | Excluded 2026-11-24: referral payouts should be handled a different way. Captured in `REFERRAL-PARTNER.md` for reference |
| Out of scope | PO from Signed Contracts, Confidential Procurement Request Form (was group B) | Dropped from scope 2026-11-24 |

Order of work:

1. Questions and program descriptions, for all programs in both groups. Starting with General Procurement Request.
   1. Capture every program first.
   2. Then discuss, across all of them: optimized question flow, question logic, optimizing the questions themselves, and anything else that comes up.
   3. Method (agreed 2026-11-24): group every question into high-level categories, then review the questions one by one, category by category. Open points such as the event questions and the SOC 2 description are settled in that review.
2. Approval workflows, after the questions are settled.

The final draft proposal also covers, for each program:

- Change order form questions (Ramp has a separate change order form per program)
- AI instructions (Ramp's "Guide how AI prefills requests from uploaded documents", up to 2,000 characters)

## Files

| File | Purpose |
|---|---|
| `PROGRAMS.md` | Current Ramp procurement programs: the paths being combined |
| `sections/`, `tools/`, `doc.env`, `output/` | Review document built with the create-doc skill: `python3 tools/make_sections.py` writes `sections/` from the capture files and `CATEGORIES.md`, then `bash tools/build.sh`. Published at https://claude.ai/artifact/WHhQAHwfQ5gprRZ2fi8HKc. `sections/03-PROPOSED-QUESTIONS.md` and `sections/04-COMBINED-PROGRAM-REVIEW.md` are written by hand; the other sections are generated. Never edit `output/` by hand |
| `COA-EXPENSE-ACCOUNTS.md` | Expense, cost of revenue and fixed asset accounts from the NetSuite chart of accounts, for mapping request categories |
| `HANDOFF.md` | Hand-off notes for a new session: where things are, decisions, preferences, next steps |
| `CATEGORIES.md` | Every in-scope question grouped into categories, with a proposed category flow. The working list for the review |
| `GENERAL-PROCUREMENT.md` | General Procurement Request as it is set up in Ramp today |
| `PROFESSIONAL-SERVICES.md` | Professional Services Purchase Request as it is set up in Ramp today |
| `SOFTWARE-SAAS.md` | Software / SaaS Purchase Request as it is set up in Ramp today |
| `REFERRAL-PARTNER.md` | Referral Partner Request as it is set up in Ramp today |
| `second-icon-explainer.png` | Shows the approval icon (left of the branch icon): the question is used in approval conditions |
| `screenshots/` | Source screenshots from Ramp, named `YYYYMMDD-<what>` |

## Status

Step 1 in progress. Program list captured 2026-11-20. General Procurement Request captured 2026-11-20. Professional Services Purchase Request captured 2026-11-23. Software / SaaS Purchase Request captured 2026-11-24. Referral Partner Request captured 2026-11-24. Group A capture complete. Questions grouped into categories 2026-11-24 (`CATEGORIES.md`); review next. Group B (PO from Signed Contracts, Confidential Procurement Request Form) not captured.

## Log

| Date | Change |
|---|---|
| 2026-11-20 | Project folder created |
| 2026-11-20 | Program list captured from Ramp (Procurement > Programs, All tab) |
| 2026-11-20 | Plan agreed: group A and group B, questions and descriptions before approval workflows |
| 2026-11-20 | Professional Services Purchase Request added to group A |
| 2026-11-20 | General Procurement Request: description, form settings and questions 1 to 5 captured |
| 2026-11-20 | General Procurement Request: questions 6 to 9 and the #6 condition captured, 10 to 12 seen blurred |
| 2026-11-20 | General Procurement Request: questions 10 to 12, #9 and #11 conditions captured |
| 2026-11-20 | General Procurement Request: questions 13 and 14, conditions on #12 to #14 captured |
| 2026-11-20 | General Procurement Request: questions 15 to 17 captured |
| 2026-11-20 | General Procurement Request: questions 18 to 22 captured |
| 2026-11-20 | General Procurement Request: questions 23 to 25, #22 and #23 conditions captured |
| 2026-11-20 | General Procurement Request: questions 26 to 28 and their conditions captured |
| 2026-11-20 | General Procurement Request: change order form and AI instructions captured, both empty. Both added to the final draft scope |
| 2026-11-21 | Professional Services Purchase Request: description, form settings and questions 1 to 5 captured |
| 2026-11-21 | Professional Services Purchase Request: questions 6 to 9 captured |
| 2026-11-21 | Professional Services Purchase Request: questions 10 to 14 captured |
| 2026-11-21 | Professional Services Purchase Request: questions 15 to 17 and their conditions captured |
| 2026-11-21 | Professional Services Purchase Request: questions 18 to 22 captured |
| 2026-11-21 | Professional Services Purchase Request: questions 23 to 25, #22 and #24 conditions captured |
| 2026-11-21 | Professional Services Purchase Request: questions 26 and 27, conditions on #25 to #27 captured |
| 2026-11-21 | Professional Services Purchase Request: questions 28 to 30 and their conditions captured |
| 2026-11-21 | Professional Services Purchase Request: questions 31 and 32 captured |
| 2026-11-23 | Professional Services Purchase Request: complete. #32 is the last question; change order form blank; no AI instructions |
| 2026-11-23 | Software / SaaS Purchase Request: description, form settings and questions 1 to 4 captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 5 to 8 captured (#7 condition only) |
| 2026-11-23 | Software / SaaS Purchase Request: #7 confirmed |
| 2026-11-23 | Software / SaaS Purchase Request: questions 9 to 13 captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 14 to 16, #13 and #14 conditions captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 17 to 20, #20 condition captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 21 to 24, #21 condition captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 25 to 27 and their conditions captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 28 to 30 and their conditions captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 31 to 33 (SOC 2), #31 and #32 conditions captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 34 to 36, #33 and #36 conditions captured |
| 2026-11-23 | Software / SaaS Purchase Request: questions 37 to 39 and their conditions captured |
| 2026-11-23 | Software / SaaS Purchase Request: question 40 captured |
| 2026-11-24 | Software / SaaS Purchase Request: complete. #40 is the last question; change order form blank; no AI instructions |
| 2026-11-24 | Referral Partner Request: description, form settings and questions 1 to 5 captured |
| 2026-11-24 | Referral Partner Request: questions 6 to 9, #7 condition captured |
| 2026-11-24 | Referral Partner Request: complete. 10 questions; change order form has 1 question; no AI instructions |
| 2026-11-24 | Scope: group B dropped; Referral Partner excluded. Review method agreed: categorise, then review one by one |
| 2026-11-24 | Approval icon identified (used in approval conditions). `CATEGORIES.md` added: 100 questions in 10 categories plus Other |
| 2026-11-24 | Ramp docs checked: no person picker, no submit-on-behalf for new requests; Boolean and Number types exist. Noted in `CATEGORIES.md` |
| 2026-11-24 | `CATEGORIES.md` de-duplicated: 100 questions come down to 49 distinct questions; full list kept as an appendix. Corrected: Ramp has a user picker question (Anthony's test) |
| 2026-11-24 | Review document published: summary of distinct questions and all 100 questions, each with programs |
| 2026-12-09 | Ramp default questions recorded: request name, frequency and amount are fixed at the top; vendor and approval message are defaults that can move. Marked in the review document |
| 2026-12-09 | Correction: the five default questions are suggestions and can be moved, changed or deleted. Review approach set: (a) order, (b) unified question set, (c) phrasing; order to follow what approvers need first |
| 2026-12-09 | Request name, Frequency and Amount must come first, in that order; titles and descriptions can change. Frequency has start and end dates; Amount uses line items. Sections with their own conditions are available. Proposed wording for the first three added as `sections/03-PROPOSED-QUESTIONS.md` |
| 2026-12-09 | Recurring amount test: rate is per billing period; Ramp shows the recurring amount and the total for the term. Amount description updated |
| 2026-12-09 | First three questions built in Ramp by Anthony; recorded in `sections/03-PROPOSED-QUESTIONS.md` with suggested edits |
| 2026-12-09 | Request category drafted from Anthony's list (PO categories only); expense accounts TBC pending COA Draft v1 |
| 2026-12-09 | Chart of accounts received; request categories mapped to expense accounts |
| 2026-12-09 | Proposed category names added: one per expense account, with group and original category |
| 2026-12-09 | Capitalized purchases get their own category (over $5,000 per item, fixed asset account); rent and CAM split |
| 2026-12-09 | Business purpose, outcome, impact and success measures (D4.2 to D4.5) combined into one Business justification question |
| 2026-12-10 | Recommendation for revenue questions (D6.1 to D6.4): two questions, Expected pipeline and Target accounts; GTM alignment dropped. Pending Anthony's decision |
| 2026-12-10 | Revenue questions agreed as two; reworded in plain language for junior sales and marketing staff. Business justification as built recorded |
| 2026-12-10 | Recommendation for security and compliance (D9.1 to D9.12): twelve questions to eight. Pending Anthony's decision |
| 2026-12-11 | Combined program as built reviewed: coverage of the 49 distinct questions, remaining questions, observations and Ramp features (`sections/04-COMBINED-PROGRAM-REVIEW.md`) |
| 2026-12-11 | Request Type rule updated (existing vendors can choose any type); AI Training description fixed |
| 2026-12-11 | Contract tracking reads uploaded documents only: upload required for Signed Contract; link plus optional PDF for click-through terms |
| 2026-12-11 | Purchase Method: "Signed Contract" to be renamed "Contract to be signed"; draft or quote at request, signed copy after approval |
| 2026-12-11 | Purchase Method option renamed "Contract signing"; Purchase Documentation Upload required for it (Require this question if) |
| 2026-12-11 | Purchase Documentation Links required for Online click-through agreement. Next: vendor onboarding forms |
