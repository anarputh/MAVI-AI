# Workflow 3.1 — standing context

This folder is **Workflow 3.1**, a copy of the MAVI "Workflow 3" preliminary-analysis
pipeline. When asked to process companies / check for new drops, use the
**workflow3-company-analysis** skill.

**How 3.1 differs from Workflow 3:** the email body carries the **full analysis** —
every section, table and chart — as self-contained HTML (charts base64-embedded so the
pictures render inside the body). The PDF is still produced and attached, but only as a
fallback for mail clients that strip inline images. In the original Workflow 3 the body
was a short cover note and the analysis lived only in the attached PDF. Build the body
with `mm.email_body_full_html(...)` (see the skill's Step 5).

## Key rules (see the skill for full detail)
- One folder per company under this root. Folders starting with `_` are system folders.
- Read `<Company>\_brief.md` for that company's analysis instructions (fallback:
  `_analysis-brief.md` at this root). The brief is authoritative for content + format.
- The Excel MIS (when present) is the sole source of truth for every number. Do the
  reconciliation math in code, not by eye.
- Only process a company that has inputs, a brief, no `output\` folder yet, and whose
  newest input file is at least 5 minutes old.
- Final deliverables are STAGED, never emailed: write a same-named `.txt` (the email
  body — **the full memo as HTML, charts embedded**) and `<Company> - Preliminary
  Analysis.pdf` (fallback attachment) into `_ToSend\`. Power Automate sends them and
  moves them to `_Sent\`.
- You never send email, and you never delete files.

## HOUSE CHART STANDARDS (non-negotiable, all companies)
1. EVERY chart carries data labels on every plotted series — bars, lines
   and overlays alike. No exceptions. If density makes labels unreadable,
   reduce the series or widen the figure; do not drop the labels.
2. NO overlapping text anywhere. Check legends vs plotted data, axis
   labels vs tick labels, point labels vs each other, and annotations vs
   gridlines/target lines. Place legends outside the plot area
   (bbox_to_anchor) rather than over the data. Use tight_layout /
   constrained_layout, offset colliding point labels, and rotate or
   abbreviate long tick labels.
3. Tables: no wrapped/clipped header text; widen columns or abbreviate.

## Environment
- Windows, Microsoft Word installed (so `docx2pdf` works).
- Python deps: python-docx, matplotlib, pandas, openpyxl, pymupdf, python-pptx,
  pdfplumber, docx2pdf.
