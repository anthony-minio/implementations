# NetSuite UAT

Review of SOA's UAT test scripts: feedback based on NetSuite practice and on MinIO's business and operations. UAT is scheduled for 2026-12-08 to 2026-12-10 and the week of 2026-12-14.

The walkthrough page is published at https://claude.ai/artifact/5MVe657SpejMGEWzTz7KwD. It gives our overall response first, then each workbook tab by tab, with snippets to paste into the SharePoint files.

## Files

| Path | Purpose |
|---|---|
| `soa-scripts/` | Copies of SOA's five workbooks as received on 2026-11-24. Reference only: the masters are on SOA's SharePoint, and every edit or comment is made there |
| `sections/` | Source of the walkthrough page, one file per part. The only place findings are edited |
| `output/` | Generated from `sections/`: `uat-review.html` (published as an Artifact), `uat-review.docx`, `uat-review-preview.pdf`. Never edit by hand |
| `tools/`, `doc.env` | create-doc build. `page-template.html` adds a plain-text Copy button to each snippet |

## Process

1. Walk through the findings with Anthony, who posts the agreed snippets to SharePoint.
2. Set each finding's status (Open, Posted, Changed or Dropped) in `sections/`.
3. Run `bash tools/build.sh` and republish `output/uat-review.html` to the same Artifact.

Finding IDs (X-01, D2B-01 and so on) are for the walkthrough and are not pasted into SharePoint.
