#!/usr/bin/env python3
"""Build the vendor question comparison table.

Writes:
  sections/04-QUESTION-COMPARISON.md       table for the working document
  output/vendor-question-comparison.csv    same table for Google Sheets, with
                                           =HYPERLINK formulas in Duplicate

Questions come from sections/02-CURRENT-FORMS.md (small forms, typed here) and
RISK-ASSESSMENT-QUESTIONNAIRE-AS-PASTED.md (parsed). Purchase req and Duplicate
mappings are judgment calls, kept in the tables below.
"""
import csv
import json
import os
import re

os.chdir(os.path.join(os.path.dirname(__file__), ".."))

# ---------------------------------------------------------------- questions
VF = [
    "Legal Company Name", "Country of Incorporation", "Year Established",
    "Company Website", "Primary Industry/Service Category",
    "Primary Contact Name", "Title/Role", "Email Address", "Phone Number",
    "Secondary Contact", "Headquarters Address", "Vendor net payment terms",
    "Submitted By (Name)",
]
BANK = ["Please Upload your bank verification letter."]
W9 = ["Please upload your completed and signed W-9 or applicable W-8 tax form.",
      "Upload contracts or documents"]
COC = ["Do you electronically consent to MinIO's Vendor Code of Conduct?",
       "If you do not consent, Please explain why", "Company Name:", "Name:",
       "Title", "Select a date"]
COI = ['Upload contracts or documents (description: "Proof of active business insurance coverage")']


def parse_risk():
    s = open("RISK-ASSESSMENT-QUESTIONNAIRE-AS-PASTED.md").read()
    body = s[s.index("```text") + 8:s.rindex("```")]
    lines = [l.strip() for l in body.split("\n") if l.strip()][2:]  # skip title, intro
    desc_starts = ("Please include Name, Title, Email, and Phone",
                   "Please provide the Name, Title, Email, and a brief description",
                   "Please describe the frequency, content, and method",
                   "For each reference, include:")
    out = []
    cond = None
    for t in lines:
        if t.startswith("Ask if"):
            cond = t
            continue
        if t.startswith(desc_starts) or t in ("GDPR/CCPA Compliance Statement", "Privacy Policy"):
            out[-1]["desc"] = t
            continue
        out.append({"q": t, "cond": cond})
        cond = None
    return out


RA = parse_risk()
assert len(RA) == 113, len(RA)

FORMS = [  # (key, source label, questions)
    ("VF", "MinIO Vendor Form", VF),
    ("RA", "Risk Assessment", [r["q"] for r in RA]),
    ("BANK", "Bank Verification", BANK),
    ("W9", "W-9 or W-8", W9),
    ("COC", "Code of Conduct", COC),
    ("COI", "Certificate of Insurance", COI),
]

rows = []          # dicts: n, key, source, question
idx = {}           # "RA12" -> global number
for key, label, qs in FORMS:
    for i, q in enumerate(qs, 1):
        n = len(rows) + 1
        idx[f"{key}{i}"] = n
        rows.append({"n": n, "local": f"{key}{i}", "key": key, "i": i, "source": label, "q": q})


def clean(q):
    q = q.replace("*", "")
    q = re.sub(r"\s+", " ", q).strip()
    return q


for r in rows:
    r["q"] = clean(r["q"])
# Two link fields share a title; add their descriptions so they can be told apart.
rows[idx["RA71"] - 1]["q"] += " (description: GDPR/CCPA Compliance Statement)"
rows[idx["RA72"] - 1]["q"] += " (description: Privacy Policy)"

# Follow-ups: conditional questions and their parent.
FOLLOW = {
    "RA2": "RA1", "RA28": "RA27", "RA32": "RA31", "RA33": "RA31", "RA34": "RA31",
    "RA35": "RA34", "RA36": "RA31", "RA37": "RA36", "RA38": "RA31", "RA39": "RA38",
    "RA42": "RA41", "RA44": "RA43", "RA45": "RA43", "RA52": "RA51", "RA62": "RA61",
    "RA64": "RA63", "RA67": "RA66", "RA69": "RA68", "RA74": "RA73", "RA75": "RA73",
    "RA84": "RA83", "RA89": "RA88", "RA95": "RA94", "RA98": "RA97", "RA101": "RA100",
    "RA103": "RA102", "RA105": "RA104", "COC2": "COC1",
}
# Every conditional question in the paste must be listed above.
for i, r in enumerate(RA, 1):
    assert (r["cond"] is not None) == (f"RA{i}" in FOLLOW), i
for child, parent in FOLLOW.items():
    rows[idx[child] - 1]["follow"] = idx[parent]

# ---------------------------------------------------------------- purchase req
# Question names as built in "Submit a purchase request at MinIO".
P = {
    "VF1": "Partly: Vendor", "VF4": "Vendor Details", "VF5": "Partly: Expense Category",
    "VF6": "Vendor Details", "VF8": "Vendor Details", "VF11": "Vendor Details",
    "VF12": "Payment Terms",
    "RA3": "Partly: Vendor", "RA4": "Partly: Vendor", "RA11": "Vendor Details",
    "RA12": "Partly: Vendor Details", "RA16": "Vendor Details", "RA17": "Vendor Details",
    "RA19": "Vendor Details", "RA22": "Partly: Expense Category",
    "RA23": "Request Description",
    "RA27": "Partly: Request Description; Business Justification",
    "RA28": "Partly: Request Description",
    "RA31": "Data Visibility and Processing", "RA32": "Connectivity and Actions",
    "RA33": "Data Classification", "RA34": "Data Classification",
    "RA35": "Partly: Data Classification",
    "RA36": "Partly: Third Party Involvement (Other Companies)",
    "RA37": "Partly: Third Party Involvement (Other Companies)",
    "RA40": "Partly: Compliance Documentation Upload",
    "RA44": "Partly: Compliance Documentation Upload",
    "RA45": "Partly: Compliance Documentation Upload",
    "RA55": "Partly: Third Party Involvement (Other Companies)",
    "RA57": "Data Classification",
    "RA59": "Partly: Third Party Involvement (Other Companies)",
    "RA65": "Partly: Compliance Documentation Upload; Compliance Documentation Links",
    "RA70": "Compliance Documentation Upload",
    "RA71": "Compliance Documentation Links", "RA72": "Compliance Documentation Links",
    "RA75": "Partly: Compliance Documentation Upload",
    "RA76": "Compliance Documentation Upload",
    "RA85": "Payment Terms", "RA86": "Partly: Vendor Details",
    "RA87": "Partly: Frequency (start date)",
    "RA92": "Partly: Connectivity and Actions",
    "RA93": "Partly: Vendor Details",
}
for k in P:
    assert k in idx, k

# ---------------------------------------------------------------- duplicates
# (a, b, kind): kind "dup" = same question, "part" = overlaps.
PAIRS = [
    ("VF1", "RA3", "dup"), ("VF1", "COC3", "dup"), ("RA3", "COC3", "dup"),
    ("VF2", "RA5", "dup"), ("VF3", "RA7", "dup"), ("VF4", "RA16", "dup"),
    ("VF5", "RA22", "dup"), ("VF6", "RA17", "dup"), ("VF7", "RA18", "dup"),
    ("VF8", "RA19", "dup"), ("VF9", "RA20", "dup"), ("VF10", "RA21", "dup"),
    ("VF11", "RA11", "dup"), ("VF11", "RA12", "part"), ("VF11", "RA86", "part"),
    ("RA11", "RA12", "part"), ("RA11", "RA86", "part"),
    ("VF12", "RA85", "dup"),
    ("VF13", "RA108", "dup"), ("VF13", "COC4", "part"), ("RA108", "COC4", "dup"),
    ("RA109", "COC5", "dup"), ("RA113", "COC6", "dup"),
    ("RA9", "W91", "part"), ("RA9", "W92", "part"), ("W91", "W92", "dup"),
    ("RA14", "RA15", "part"), ("RA14", "RA99", "part"), ("RA15", "RA99", "part"),
    ("RA33", "RA57", "dup"), ("RA33", "RA34", "part"), ("RA34", "RA57", "part"),
    ("RA37", "RA59", "dup"), ("RA36", "RA59", "part"),
    ("RA44", "RA45", "dup"), ("RA53", "RA54", "dup"),
    ("RA40", "RA70", "part"), ("RA65", "RA70", "part"), ("RA70", "RA76", "part"),
    ("RA70", "RA71", "part"), ("RA70", "RA72", "part"), ("RA70", "RA75", "part"),
    ("RA74", "RA75", "dup"),
    ("RA68", "RA100", "part"), ("RA68", "RA102", "part"),
    ("RA69", "RA101", "part"), ("RA69", "RA103", "part"),
    ("RA97", "RA104", "part"),
    ("RA78", "COI1", "dup"), ("RA82", "COI1", "dup"), ("RA78", "RA82", "dup"),
    ("RA79", "COI1", "part"), ("RA80", "RA78", "part"), ("RA80", "RA82", "part"),
    ("RA77", "RA81", "part"),
    ("RA90", "RA91", "dup"),
    ("RA92", "RA32", "part"),
    ("RA93", "RA21", "part"), ("RA93", "VF10", "part"),
]
dups = {r["n"]: {"dup": set(), "part": set()} for r in rows}
for a, b, kind in PAIRS:
    na, nb = idx[a], idx[b]
    dups[na][kind].add(nb)
    dups[nb][kind].add(na)

# ---------------------------------------------------------------- full text
NONE = "-"
VFJ = json.load(open("data/vendor-forms-as-built.json"))
FORMJSON = {"VF": "MinIO Vendor Form", "BANK": "Bank Verification Letter or Voided Check",
            "W9": "W-9 or W-8 Tax Form", "COC": "MinIO Supplier Code of Conduct",
            "COI": "Certificate of Insurance"}
PRJ = json.load(open("../purchase-request-questionnaire/data/combined-program-as-built.json"))
PR = {q["title"].strip(): q for q in PRJ}


def shown_when_from_review():
    """'Shown when' column of the as-built table in the purchase request doc."""
    out = {}
    t = open("../purchase-request-questionnaire/sections/04-COMBINED-PROGRAM-REVIEW.md").read()
    t = t[t.index("## Program as built"):t.index("## Logic")]
    for line in t.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[1] and not cells[1].startswith("**") and cells[1] != "---":
            out[cells[1]] = cells[3].replace("**", "")
    return out


PR_SHOWN = shown_when_from_review()


def yn(v):
    return {True: "Yes", False: "No"}.get(v, str(v) if v not in (None, "") else "")


def parts_vendor(r):
    """[(label, text)] for a vendor form question; label None = title."""
    key, i = r["key"], r["i"]
    if key == "RA":
        ra = RA[i - 1]
        raw = ra["q"]
        title = re.sub(r"\s+", " ", raw.replace("*", "")).strip()
        parts = [(None, title)]
        if ra.get("desc"):
            parts.append(("Description", ra["desc"]))
        parts.append(("Options", "not in the paste"))
        parts.append(("Required", "Yes" if "*" in raw else "No"))
        if ra["cond"]:
            parts.append(("Condition", ra["cond"]))
        return parts
    q = VFJ[FORMJSON[key]]["questions"][i - 1]
    parts = [(None, q["title"].strip())]
    if (q.get("description") or "").strip():
        parts.append(("Description", q["description"].strip()))
    if q.get("options"):
        parts.append(("Options", "; ".join(q["options"])))
    parts.append(("Type", q.get("type") or ""))
    parts.append(("Required", yn(q.get("required"))))
    if (q.get("condition") or "").strip():
        parts.append(("Condition", q["condition"].strip()))
    return parts


def parts_preq(local):
    """[[(label, text)], ...] per matched purchase request question, plus partly flag."""
    if local not in P:
        return False, []
    v = P[local]
    partly = v.startswith("Partly: ")
    names = v[len("Partly: "):] if partly else v
    out = []
    for name in [x.strip() for x in names.split(";")]:
        note = ""
        m = re.match(r"(.+?) \((start date)\)$", name)
        if m:
            name, note = m.group(1), m.group(2)
        q = PR[name]
        parts = [(None, q["title"].strip() + (f" ({note})" if note else ""))]
        if (q.get("description") or "").strip():
            parts.append(("Description", q["description"].strip()))
        if q.get("options"):
            parts.append(("Options", "; ".join(q["options"])))
        parts.append(("Type", q.get("type") or ""))
        parts.append(("Required", yn(q.get("required"))))
        if PR_SHOWN.get(name):
            parts.append(("Shown when", PR_SHOWN[name]))
        out.append(parts)
    return partly, out


def md_inline(s):
    s = s.replace("\\", "\\\\").replace("|", "\\|").replace("*", "\\*")
    s = s.replace("_", "\\_").replace("<", "&lt;").replace("[", "\\[").replace("]", "\\]")
    return re.sub(r"\s*\n\s*", BR, s)


BR = "`<br>`{=html}`<w:r><w:br/></w:r>`{=openxml}"


def render_md(parts):
    out = []
    for label, text in parts:
        if not text:
            continue
        out.append(f"**{md_inline(text)}**" if label is None else f"*{label}:* {md_inline(text)}")
    return BR.join(out)


def render_txt(parts):
    return "\n".join(text if label is None else f"{label}: {text}" for label, text in parts if text)


def question_md(r):
    s = render_md(parts_vendor(r))
    if "follow" in r:
        s += BR + f"*Follow-up to* [#{r['follow']}](#q{r['follow']})"
    return s


def question_txt(r):
    s = render_txt(parts_vendor(r))
    if "follow" in r:
        s += f"\nFollow-up to #{r['follow']}"
    return s


def preq_md(local):
    partly, qs = parts_preq(local)
    if not qs:
        return NONE
    blocks = [render_md(p) for p in qs]
    head = "*Partly:*" + BR if partly else ""
    return head + (BR + BR).join(blocks)


def preq_txt(local):
    partly, qs = parts_preq(local)
    if not qs:
        return NONE
    return ("Partly:\n" if partly else "") + "\n\n".join(render_txt(p) for p in qs)


def dup_parts(n):
    return sorted(dups[n]["dup"]), sorted(dups[n]["part"])


def dup_text(n, link):
    d, p = dup_parts(n)
    bits = []
    if d:
        bits.append(", ".join(link(x) for x in d))
    if p:
        bits.append("partly " + ", ".join(link(x) for x in p))
    return "; ".join(bits) if bits else NONE


stats = {
    "total": len(rows),
    "preq": sum(1 for r in rows if r["local"] in P and not P[r["local"]].startswith("Partly")),
    "preq_part": sum(1 for r in rows if r["local"] in P and P[r["local"]].startswith("Partly")),
    "dup": sum(1 for r in rows if dups[r["n"]]["dup"]),
    "dup_part": sum(1 for r in rows if not dups[r["n"]]["dup"] and dups[r["n"]]["part"]),
    "follow": sum(1 for r in rows if "follow" in r),
}

counts = {label: len(qs) for _, label, qs in FORMS}
first = {}
for r in rows:
    first.setdefault(r["source"], r["n"])

md = []
md.append("# Question comparison\n")
md.append(
    f"Every question on the six vendor forms in Ramp today, numbered 1 to {stats['total']} across all forms. "
    "Follow-up questions (shown only on a given answer) have their own row and name the question they follow. "
    "Each question is shown in full as in Ramp: title, description, answer options, type, whether required, and the condition that shows it. "
    "The Risk Assessment was pasted as text, which has no answer options or types; its required flag comes from the asterisk.\n"
)
md.append("- **Purchase req**: the comparable question already asked of the requester in the combined program, "
          "\"Submit a purchase request at MinIO\", shown in full: title, description, options, type, whether required, and when it is shown. \"Partly\" means it covers some of the same ground. A dash means the requester is not asked.")
md.append("- **Duplicate**: other vendor form questions that ask the same thing, by number. \"Partly\" means they overlap. Numbers link to the row.")
md.append(f"- A Google Sheets copy with working links is in `output/vendor-question-comparison.csv` (File > Import, \"Replace spreadsheet\" or \"Create new spreadsheet\", so the table lands on the first tab).\n")
md.append("| **Source** | **Questions** | **Numbers** |")
md.append("|---|---|---|")
for _, label, qs in FORMS:
    a, b = first[label], first[label] + len(qs) - 1
    md.append(f"| **{label}** | {len(qs)} | {a if a == b else f'{a} to {b}'} |")
md.append("")
md.append(
    f"{stats['follow']} of the {stats['total']} rows are follow-ups. "
    f"{stats['preq']} questions have a comparable purchase request question and {stats['preq_part']} more partly overlap one. "
    f"{stats['dup']} questions have a duplicate on another vendor form question and {stats['dup_part']} more partly overlap one.\n"
)
md.append(
    "The Risk Assessment parses to 113 questions; Ramp counts 112. The difference is likely the two \"Include relevant links\" "
    "fields (#84, #85), which may count as one question in Ramp. [TBC]\n"
)
md.append("| **#** | **Source** | **Question** | **Purchase req** | **Duplicate** |")
md.append("|---|---|---|---|---|")
for r in rows:
    n = r["n"]
    md.append(
        f"| [{n}]{{#q{n}}} | {r['source']} | {question_md(r)} | "
        f"{preq_md(r['local'])} | {dup_text(n, lambda x: f'[#{x}](#q{x})')} |"
    )
md.append("")
open("sections/04-QUESTION-COMPARISON.md", "w").write("\n".join(md))

# Google Sheets: header in row 1, question n in row n+1. A cell holds one link,
# so the formula jumps to the first number listed and shows them all.
os.makedirs("output", exist_ok=True)
with open("output/vendor-question-comparison.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["#", "Source", "Question", "Purchase req", "Duplicate"])
    for r in rows:
        n = r["n"]
        d, p = dup_parts(n)
        text = dup_text(n, lambda x: f"#{x}")
        if d or p:
            target = (d or p)[0]
            cell = f'=HYPERLINK("#gid=0&range=A{target + 1}","{text}")'
        else:
            cell = text
        w.writerow([n, r["source"], question_txt(r), preq_txt(r["local"]), cell])

print(stats)
