# -*- coding: utf-8 -*-
"""
mavi_memo — reusable toolkit for the MAVI Workflow-3 preliminary-analysis memos.

Sector-agnostic. Handles Indian Series-B–pre-IPO companies across AI/software,
deep tech, discretionary consumption and tech platforms. It does NOT do the
analysis (that is company-specific and driven by the brief) — it standardises the
*presentation* so every memo meets the CLAUDE.md house chart standards without the
agent re-deriving them: currency/font handling (₹ and USD), labelled charts with no
overlapping text, a clean docx skeleton, reconciliation primitives, and the
PDF → QA → stage-with-`_NeedsReview`-gate plumbing.

Typical use inside <Company>/output/build.py:

    import sys; sys.path.append(r"<skill_base>/assets")
    import mavi_memo as mm
    mm.setup(currency="INR")          # or "USD"
    fig, ax = mm.fig()
    ax.bar(x, y); mm.label_bars(ax, x, y, mm.money)
    mm.savefig(fig, "charts/ex1.png")
    doc = mm.new_memo()
    mm.heading(doc, "Executive summary", top=0)
    mm.body(doc, "...")
    mm.exhibit(doc, "charts/ex1.png", "Exhibit 1 — ...")
    mm.save(doc, docx_path)
    mm.to_pdf(docx_path, pdf_path); mm.render_pages(pdf_path, qa_dir)
    mm.stage(company="Foo", root=ROOT, classification="CLEAN", pdf=pdf_path,
             email_body=txt, notes=[])
"""
import os, sys, json, shutil, datetime, glob, time
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

# ------------------------------------------------------------------ palette
# Colour-blind-safe, print-friendly. Use PALETTE[i] for the i-th series.
BLUE="#2f5f8f"; TEAL="#3a8f8f"; ORANGE="#d98a37"; RED="#c0504d"
GREEN="#4a9a5a"; GREY="#8a8f99"; PURPLE="#6b5b95"; GOLD="#c9a227"
PALETTE=[BLUE,ORANGE,GREEN,TEAL,RED,PURPLE,GOLD,GREY]
NAVY=(0x1f,0x3a,0x5f); DARK=(0x22,0x22,0x22); MID=(0x66,0x66,0x66)

# ------------------------------------------------------------------ currency
# Indian companies default to INR with lakh/crore; ARR/SaaS often report USD.
_CFG={"currency":"INR","sym":"₹","token":"₹"}

def _rupee_font():
    """Return (font_name, rupee_token). Falls back to 'Rs ' only if no glyph."""
    from matplotlib import font_manager
    from matplotlib.ft2font import FT2Font
    for cand in ["Nirmala UI","Mangal","Segoe UI","Kokila","DejaVu Sans"]:
        try:
            fp=font_manager.findfont(cand, fallback_to_default=False)
            if FT2Font(fp).get_char_index(0x20B9)!=0:
                return cand,"₹"
        except Exception:
            continue
    return "DejaVu Sans","Rs "

def setup(currency="INR"):
    """Configure matplotlib house style + currency. Call once before plotting."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    _CFG["currency"]=currency.upper()
    if _CFG["currency"]=="INR":
        font,tok=_rupee_font(); _CFG["sym"]="₹"; _CFG["token"]=tok
    else:
        font="Segoe UI"; _CFG["sym"]="$"; _CFG["token"]="$"
    plt.rcParams.update({"font.family":font,"font.size":10,"axes.titlesize":12,
        "axes.titleweight":"bold","figure.dpi":150,"axes.spines.top":False,
        "axes.spines.right":False,"axes.grid":True,"grid.alpha":0.25,"grid.linewidth":0.6})
    return _CFG["token"]

# --- money formatters. `money` auto-picks INR/USD from setup(); scale-aware. ---
def money(v, dp=0):
    t=_CFG["token"]
    return f"{t}{v:,.{dp}f}" if _CFG["currency"]=="INR" else f"{t}{v:,.{dp}f}"
def inr_cr(v, dp=2):   return f"{_CFG['token']}{v/1e7:,.{dp}f} Cr"   # value in rupees -> crore
def inr_l(v, dp=1):    return f"{_CFG['token']}{v/1e5:,.{dp}f} L"    # value in rupees -> lakh
def usd_mn(v, dp=1):   return f"${v/1e6:,.{dp}f} Mn"                 # value in USD -> million
def pct(v, dp=0):      return f"{v:.{dp}f}%"
def pct0(v):           return "0%" if abs(v)<0.5 else f"{v:.0f}%"    # avoids "-0%"

# ------------------------------------------------------------------ charts
def fig(w=8.6, h=4.8):
    import matplotlib.pyplot as plt
    return plt.subplots(figsize=(w,h), layout="constrained")

def savefig(f, path):
    import matplotlib.pyplot as plt
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    f.savefig(path, bbox_inches="tight", facecolor="white"); plt.close(f)
    return path

def label_bars(ax, xs, ys, fmt, color="#222222", fs=8):
    """House standard: label every bar."""
    import numpy as np
    for x,y in zip(xs,ys):
        if y is None or (isinstance(y,float) and np.isnan(y)): continue
        ax.annotate(fmt(y),(x,y),textcoords="offset points",
                    xytext=(0,6 if y>=0 else -8),ha="center",
                    va="bottom" if y>=0 else "top",fontsize=fs,color=color)

def label_points(ax, xs, ys, fmt, color, dy=8, fs=7.0, halo=False):
    """House standard: label every line point. halo=True for labels over bars/dense lines."""
    import numpy as np
    bb=dict(boxstyle="round,pad=0.12",fc="white",ec="none",alpha=0.72) if halo else None
    for x,y in zip(xs,ys):
        if y is None or (isinstance(y,float) and np.isnan(y)): continue
        ax.annotate(fmt(y),(x,y),textcoords="offset points",xytext=(0,dy),
                    ha="center",va="bottom" if dy>=0 else "top",
                    fontsize=fs,color=color,fontweight="bold",bbox=bb)

def legend_below(ax, ncol=3, handles=None, labels=None):
    """House standard: legend OFF the data (below the plot)."""
    if handles is None: handles,labels=ax.get_legend_handles_labels()
    ax.legend(handles,labels,loc="upper center",bbox_to_anchor=(0.5,-0.14),
              ncol=ncol,fontsize=8,frameon=False)

def legend_outside(ax, title=None):
    """House standard: legend OFF the data (to the right)."""
    ax.legend(loc="center left",bbox_to_anchor=(1.01,0.5),fontsize=8,frameon=False,title=title)

def stagger_labels(ax, points, fmt, ylo, yhi, x_off=0.35, gap_frac=0.052, fs=7):
    """Label a set of clustered end-points with vertical stagger + leader lines so
    none overlap. `points` = list of (label, color, x, y). Returns nothing.
    Use for many series whose final points crowd together (e.g. per-store CPD)."""
    pts=sorted(points, key=lambda p:p[3]); gap=(yhi-ylo)*gap_frac; prev=ylo
    for lab,c,x,y in pts:
        ly=max(y, prev+gap); prev=ly
        ax.annotate(f"{lab}  {fmt(y)}",(x,y),xytext=(x+x_off,ly),textcoords="data",
                    ha="left",va="center",fontsize=fs,color=c,fontweight="bold",
                    arrowprops=dict(arrowstyle="-",color=c,lw=0.6,alpha=0.6))

def target_line(ax, y, label, color="black"):
    ax.axhline(y,color=color,ls="--",lw=1.1)
    ax.annotate(label,(0,y),textcoords="offset points",xytext=(0,6),fontsize=8,color=color)

def waterfall(ax, steps, fmt):
    """steps = list of (label, value, color, kind) where kind in {'abs','delta'}.
    'abs' bars anchor at 0 and reset the running total; 'delta' bars float. Labels every bar."""
    run=0
    for i,(lab,val,col,kind) in enumerate(steps):
        if kind=="abs": ax.bar(i,val,color=col,alpha=.9); top=val; run=val
        else: ax.bar(i,val,bottom=run,color=col,alpha=.9); top=run+val; run=top
        # deltas reuse the same formatter (so precision matches the abs bars), with a sign
        txt=fmt(val) if kind=="abs" else (("+" if val>=0 else "–")+fmt(abs(val)))
        ax.annotate(txt,(i,top),
                    textcoords="offset points",xytext=(0,6 if top>=0 else -8),
                    ha="center",va="bottom" if top>=0 else "top",fontsize=8.5,fontweight="bold")
    ax.axhline(0,color="black",lw=.9)
    ax.set_xticks(range(len(steps))); ax.set_xticklabels([s[0] for s in steps],fontsize=8)

# ------------------------------------------------------------------ docx
def new_memo(font="Calibri", size=10.5):
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    doc=Document(); st=doc.styles["Normal"]
    st.font.name=font; st.font.size=Pt(size); st.font.color.rgb=RGBColor(*DARK)
    st.paragraph_format.space_after=Pt(6); st.paragraph_format.line_spacing=1.12
    for m in ("top","bottom"): setattr(doc.sections[0], f"{m}_margin", Inches(0.8))
    for m in ("left","right"): setattr(doc.sections[0], f"{m}_margin", Inches(0.85))
    return doc

def heading(doc, txt, size=14, top=12):
    from docx.shared import Pt, RGBColor
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(top)
    p.paragraph_format.space_after=Pt(4); p.paragraph_format.keep_with_next=True
    r=p.add_run(txt); r.bold=True; r.font.size=Pt(size); r.font.color.rgb=RGBColor(*NAVY)
    return p

def body(doc, txt, justify=True):
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    p=doc.add_paragraph()
    if justify: p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(txt); return p

def bullet(doc, txt):
    from docx.shared import Pt
    p=doc.add_paragraph(style="List Bullet"); p.paragraph_format.space_after=Pt(3)
    p.add_run(txt); return p

def exhibit(doc, img, caption, width_in=6.1):
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(2)
    p.paragraph_format.keep_with_next=True
    p.add_run().add_picture(img, width=Inches(width_in))
    c=doc.add_paragraph(); c.alignment=WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after=Pt(10)
    r=c.add_run(caption); r.italic=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor(*MID)
    return p

def table(doc, headers, rows, caption=None, style="Light Grid Accent 1"):
    """Render a real table (no wrapped headers — keep header labels short/abbreviated)."""
    from docx.shared import Pt, RGBColor
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style=style
    for cell,h in zip(t.rows[0].cells, headers):
        run=cell.paragraphs[0].add_run(str(h)); run.bold=True; run.font.size=Pt(9.5)
    for row in rows:
        cells=t.add_row().cells
        for cell,val in zip(cells,row):
            cell.text=str(val)
            for p in cell.paragraphs:
                if p.runs: p.runs[0].font.size=Pt(9.5)
    if caption:
        cp=doc.add_paragraph(); cp.alignment=WD_ALIGN_PARAGRAPH.CENTER
        r=cp.add_run(caption); r.italic=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor(*MID)
    return t

def save(doc, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True); doc.save(path); return path

# ------------------------------------------------------------------ reconciliation
def foots(parts, total, tol=0.005):
    """Check that sum(parts) == total within `tol` (fractional). Returns dict with
    delta and pass/fail — use to satisfy the 'MIS is source of truth' ground rule."""
    s=sum(p for p in parts if p is not None)
    delta=total-s; rel=abs(delta)/total if total else 0.0
    return {"sum":s,"total":total,"delta":delta,"rel":rel,"ok":rel<=tol}

def share(part, whole): return (part/whole*100.0) if whole else float("nan")

# ------------------------------------------------------------------ pipeline
def to_pdf(docx_path, pdf_path):
    """Word via docx2pdf; LibreOffice headless fallback."""
    try:
        from docx2pdf import convert; convert(docx_path, pdf_path)
    except Exception as e:
        import subprocess
        subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",
                        os.path.dirname(pdf_path) or ".", docx_path], check=True)
    return pdf_path

def render_pages(pdf_path, qa_dir, dpi=110):
    import glob, fitz
    os.makedirs(qa_dir, exist_ok=True)
    for f in glob.glob(os.path.join(qa_dir,"*.png")): os.remove(f)
    d=fitz.open(pdf_path); n=d.page_count
    for i,pg in enumerate(d):
        pg.get_pixmap(dpi=dpi).save(os.path.join(qa_dir,f"page_{i+1:02d}.png"))
    return n

def email_body_from_docx(docx_path, intro=None, rupee_to_rs=True):
    """Render the memo prose to plain text for the email body (charts stay in the PDF)."""
    from docx import Document
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    from docx.table import Table
    doc=Document(docx_path); HEAD="1F3A5F"; out=[]
    if intro: out+= [intro, ""]
    def is_head(p):
        return any(r.font.color and r.font.color.rgb is not None and str(r.font.color.rgb)==HEAD and r.bold for r in p.runs)
    for child in doc.element.body.iterchildren():
        if child.tag==qn("w:p"):
            p=Paragraph(child,doc); t=p.text.strip()
            if not t: continue
            if is_head(p): out+= ["", t.upper(), "-"*len(t)]
            elif (p.style.name if p.style else "")=="List Bullet": out.append(f"  - {t}")
            else: out.append(t)
        elif child.tag==qn("w:tbl"):
            t=Table(child,doc); out.append("")
            for i,row in enumerate(t.rows):
                cells=[c.text.strip() for c in row.cells]
                out.append("  "+" | ".join(cells))
                if i==0: out.append("  "+"-"*(sum(len(c) for c in cells)+3*len(cells)))
            out.append("")
    txt="\n".join(out)
    while "\n\n\n" in txt: txt=txt.replace("\n\n\n","\n\n")
    if rupee_to_rs: txt=txt.replace("₹","Rs ")
    return txt

def email_body_html(docx_path, intro=None, rupee_to_rs=True):
    """Short HTML email body: a 2-3 sentence framing + the Executive summary only.
    The full formatted memo (every exhibit + the category table) travels as the attached
    PDF, so the body stays a clean cover note. Output is HTML because Outlook / Send-an-email
    renders the body as HTML — a plain-text memo would collapse all its line breaks."""
    import html as _html
    from docx import Document
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    doc=Document(docx_path); HEAD="1F3A5F"
    def is_head(p):
        return any(r.font.color and r.font.color.rgb is not None and str(r.font.color.rgb)==HEAD and r.bold for r in p.runs)
    # Collect the prose under the first heading (the memo opens on "Executive summary")
    # up to the next section heading — that block is the whole cover-note payload.
    paras=[]; seen_first_head=False; done=False
    for child in doc.element.body.iterchildren():
        if done: break
        if child.tag==qn("w:p"):
            p=Paragraph(child,doc); t=p.text.strip()
            if is_head(p):
                if not seen_first_head: seen_first_head=True; continue  # the Exec-summary heading
                done=True; break                                       # next section -> stop
            if seen_first_head and t: paras.append(t)
        elif child.tag==qn("w:tbl") and seen_first_head:
            done=True; break                                           # a table -> exec summary ended
    if rupee_to_rs:
        paras=[x.replace("₹","Rs ") for x in paras]
        if intro: intro=intro.replace("₹","Rs ")
    esc=lambda s:_html.escape(s, quote=False)   # element text: escape & < > only, keep ' and "
    P='<p style="margin:0 0 12px 0;">'
    out=['<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#222;line-height:1.55;">',
         f'{P}Hi team,</p>']
    if intro: out.append(f'{P}{esc(intro)}</p>')
    out.append(f'{P}<b>Executive summary</b></p>')
    for para in paras: out.append(f'{P}{esc(para)}</p>')
    out.append(f'{P}The full preliminary analysis — every exhibit and the category-margin '
               'table — is attached as a PDF.</p>')
    out.append('</div>')
    return "\n".join(out)

def email_body_full_html(docx_path, intro=None, rupee_to_rs=True):
    """FULL memo rendered as a self-contained HTML email body — every heading, paragraph,
    bullet, table AND every exhibit chart, with the charts base64-embedded so they travel
    inside the body itself (no separate image hosting, no Power-Automate change: the flow
    still just reads this .txt into the HTML body). This is the Workflow-3.1 behaviour — the
    whole analysis lives in the email body, and the PDF rides along only as a fallback.

    Output is HTML because Send-an-email renders the body as HTML. Images are inlined as
    `data:` URIs. Caveat: classic Outlook *desktop* (the old Word rendering engine) may not
    render data-URI <img> tags — Outlook-on-web, Gmail, Apple Mail and mobile all do; the
    attached PDF is the fallback for any client that strips inline images."""
    import html as _html, base64
    from docx import Document
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    from docx.table import Table
    doc=Document(docx_path); HEAD="1F3A5F"; MIDC="666666"
    esc=lambda s:_html.escape(s, quote=False)
    rs=lambda s:(s.replace("₹","Rs ") if rupee_to_rs else s)

    def is_head(p):
        return any(r.font.color and r.font.color.rgb is not None and str(r.font.color.rgb)==HEAD and r.bold for r in p.runs)
    def is_caption(p):
        runs=[r for r in p.runs if r.text.strip()]
        return bool(runs) and all(r.italic for r in runs) and \
               any(r.font.color and r.font.color.rgb is not None and str(r.font.color.rgb)==MIDC for r in runs)
    def images_in(p):
        out=[]
        for blip in p._p.findall(".//"+qn("a:blip")):
            rid=blip.get(qn("r:embed"))
            if not rid: continue
            part=doc.part.related_parts.get(rid)
            if part is None: continue
            out.append((part.blob, part.content_type))
        return out

    P='<p style="margin:0 0 12px 0;">'
    out=['<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#222;'
         'line-height:1.55;max-width:760px;margin:0 auto;">',
         f'{P}Hi team,</p>']
    if intro: out.append(f'{P}{esc(rs(intro))}</p>')
    for child in doc.element.body.iterchildren():
        if child.tag==qn("w:p"):
            p=Paragraph(child,doc)
            imgs=images_in(p)
            if imgs:
                for blob,ctype in imgs:
                    b64=base64.b64encode(blob).decode("ascii")
                    out.append('<div style="text-align:center;margin:8px 0 2px 0;">'
                               f'<img src="data:{ctype};base64,{b64}" '
                               'style="max-width:100%;height:auto;display:inline-block;" /></div>')
                continue
            t=p.text.strip()
            if not t: continue
            t=rs(t)
            if is_head(p):
                out.append('<p style="margin:20px 0 8px 0;">'
                           f'<b style="font-size:16px;color:#1F3A5F;">{esc(t)}</b></p>')
            elif is_caption(p):
                out.append('<p style="margin:0 0 14px 0;text-align:center;font-style:italic;'
                           f'font-size:12px;color:#666;">{esc(t)}</p>')
            elif (p.style.name if p.style else "")=="List Bullet":
                out.append('<p style="margin:0 0 6px 20px;text-indent:-14px;">'
                           f'&bull;&nbsp;{esc(t)}</p>')
            else:
                out.append(f'{P}{esc(t)}</p>')
        elif child.tag==qn("w:tbl"):
            tbl=Table(child,doc)
            out.append('<table style="border-collapse:collapse;margin:10px auto 14px auto;'
                       'font-size:13px;">')
            for i,row in enumerate(tbl.rows):
                cells=[rs(c.text.strip()) for c in row.cells]
                tag="th" if i==0 else "td"
                style=("border:1px solid #ccc;padding:5px 10px;background:#1F3A5F;color:#fff;"
                       "text-align:left;") if i==0 else "border:1px solid #ccc;padding:5px 10px;"
                out.append("<tr>"+"".join(f'<{tag} style="{style}">{esc(c)}</{tag}>' for c in cells)+"</tr>")
            out.append("</table>")
    out.append('</div>')
    return "\n".join(out)

def stage(company, root, classification, pdf, email_body, notes=None, diverging=None, stamp=None):
    """Route the deliverables per the QA classification (the `_NeedsReview` gate).
      classification: 'CLEAN' -> _ToSend\\ (Power Automate will email it)
                      'NEEDS REVIEW' -> _NeedsReview\\<Company>\\ (+ _review-notes.txt), never emailed
      notes: list of unresolved [BLOCK] items;  diverging: list of "figure: MIS=x vs brief=y".
      stamp: date suffix appended to the deliverable base name so successive analyses of the
             same company never overwrite each other (the .pdf/.txt still share one base name,
             so Power Automate still pairs them). Defaults to today's date (YYYY-MM-DD); pass
             stamp="" for the bare "<Company> - Preliminary Analysis" name (legacy behaviour).
    Returns the folder written to."""
    if stamp is None:
        stamp=datetime.date.today().isoformat()
    base=f"{company} - Preliminary Analysis" + (f" - {stamp}" if stamp else "")
    if classification.upper().startswith("CLEAN"):
        dest=os.path.join(root,"_ToSend"); os.makedirs(dest,exist_ok=True)
        shutil.copyfile(pdf, os.path.join(dest,base+".pdf"))
        open(os.path.join(dest,base+".txt"),"w",encoding="utf-8").write(email_body)
    else:
        dest=os.path.join(root,"_NeedsReview",company); os.makedirs(dest,exist_ok=True)
        shutil.copyfile(pdf, os.path.join(dest,base+".pdf"))
        open(os.path.join(dest,base+".txt"),"w",encoding="utf-8").write(email_body)
        with open(os.path.join(dest,"_review-notes.txt"),"w",encoding="utf-8") as f:
            f.write("HELD FOR REVIEW — not emailed. Clear the items below, then move the "
                    ".pdf/.txt pair into _ToSend to send.\n\nUnresolved QA [BLOCK] items:\n")
            for n in (notes or ["(none listed)"]): f.write(f"  - {n}\n")
            f.write("\nFigures that diverged from the brief (MIS is source of truth):\n")
            for d in (diverging or ["(none)"]): f.write(f"  - {d}\n")
    return dest

def mark_processed(company_dir, classification, summary_lines):
    with open(os.path.join(company_dir,"output","_processed.txt"),"w",encoding="utf-8") as f:
        f.write(f"Processed {datetime.datetime.now(datetime.timezone.utc).isoformat()} UTC\n")
        f.write(f"Classification: {classification}\n")
        for ln in summary_lines: f.write(ln.rstrip("\n")+"\n")

def archive_prior_run(company_dir, tag=None, move_inputs=False):
    """Re-enable an already-processed company folder for a FRESH analysis, without
    discarding the previous cycle.

    The skill's "done" gate is the presence of `<Company>\\output\\`. This moves that
    folder into `<Company>\\_archive-<tag>\\output\\` (leading `_` = ignored by Step 0),
    so the company becomes eligible again while the prior run stays fully preserved.

      tag:         archive-folder suffix; defaults to today's date (YYYY-MM-DD).
      move_inputs: Scenario A (default, False) — leave the existing input files loose in
                   the folder so the next run reads OLD + NEW together (new supplements old).
                   Scenario B (True) — also sweep the current loose input files into the
                   archive, so only a freshly dropped data room is analysed.

    Returns the archive path, or None if there was no `output\\` to archive (nothing to do).
    """
    if tag is None:
        tag=datetime.date.today().isoformat()
    out=os.path.join(company_dir,"output")
    if not os.path.isdir(out):
        return None
    archive=os.path.join(company_dir,f"_archive-{tag}")
    os.makedirs(archive,exist_ok=True)
    shutil.move(out, os.path.join(archive,"output"))
    if move_inputs:
        for f in glob.glob(os.path.join(company_dir,"*")):
            if os.path.isfile(f) and not os.path.basename(f).startswith("_"):
                shutil.move(f, os.path.join(archive, os.path.basename(f)))
    return archive

# ---------------------------------------------------------------------------
# Auto-detected refresh of an already-processed company — two modes:
#
#   SUPPLEMENT (Scenario A)  — new input files were dropped into a processed folder
#     and NO `_archive*` folder was created. Re-analyse ALL loose inputs together
#     (old + new; the analysis works out what the latest info is) and add a
#     "What changed" page vs the previous analysis, then stage for sending.
#
#   REPLACE (Scenario B)     — the human retired the old data room by creating a
#     `_archive` (or `_archive-<label>`) subfolder and moving the old files into it,
#     then dropped the new files loose. Analyse ONLY the new loose inputs.
#
# Trigger (both): the folder has an `output\` folder (previously processed), there
# are loose input files newer than the last run, and the newest has settled. The
# `_archive*` folder is the SWITCH between the two modes, not the trigger — Scenario
# A fires with no archive folder at all. `prepare_refresh` always preserves the prior
# run under `_archived-<date>\` so the "What changed" page can diff against it.
# ---------------------------------------------------------------------------

def loose_inputs(company_dir):
    """The input files that would be analysed: files sitting directly in the company
    folder, excluding `_`-prefixed system files and any subfolder (archives included)."""
    return [f for f in glob.glob(os.path.join(company_dir,"*"))
            if os.path.isfile(f) and not os.path.basename(f).startswith("_")]

def newest_loose_input_mtime(company_dir):
    return max((os.path.getmtime(f) for f in loose_inputs(company_dir)), default=None)

def pending_archive_dirs(company_dir):
    """Mode-switch signal for a REPLACE refresh: subfolders named exactly `_archive` or
    `_archive-<...>`. A consumed `_archived-<date>` folder is intentionally NOT matched
    (different token), so it never re-switches a later refresh into replace mode."""
    out=[]
    for d in glob.glob(os.path.join(company_dir,"_archive*")):
        if not os.path.isdir(d): continue
        b=os.path.basename(d)
        if b=="_archive" or b.startswith("_archive-"):
            out.append(d)
    return sorted(out)

def last_run_time(company_dir):
    """When this folder was last processed — mtime of output\\_processed.txt, else the
    output\\ dir mtime, else None (never processed)."""
    p=os.path.join(company_dir,"output","_processed.txt")
    if os.path.isfile(p): return os.path.getmtime(p)
    out=os.path.join(company_dir,"output")
    return os.path.getmtime(out) if os.path.isdir(out) else None

def refresh_mode(company_dir, settle=300):
    """Classify how an already-processed folder should be refreshed, or None if it should not.
      None         -> not a refresh (unprocessed, no newer loose inputs, or still settling).
      "supplement" -> new inputs, NO `_archive*` folder: re-analyse ALL loose inputs and add a
                      "What changed" page vs the previous run (Scenario A).
      "replace"    -> an `_archive*` folder is present: analyse ONLY the new loose inputs
                      (Scenario B).
    Trigger (both): output\\ exists, a loose input is newer than the last run, and the newest
    loose input has settled >= `settle` seconds."""
    if not os.path.isdir(os.path.join(company_dir,"output")): return None
    newest=newest_loose_input_mtime(company_dir)
    if newest is None: return None
    if (time.time()-newest) < settle: return None
    last=last_run_time(company_dir)
    if not (last is None or newest > last): return None
    return "replace" if pending_archive_dirs(company_dir) else "supplement"

def refresh_pending(company_dir, settle=300):
    """True iff this already-processed folder is due for an auto-refresh (either mode)."""
    return refresh_mode(company_dir, settle) is not None

def prepare_refresh(company_dir, mode=None):
    """Clear the "done" gate for a detected refresh, preserving the prior run so the
    "What changed" page can diff against it. Returns a dict describing the refresh:
        {"mode": "supplement"|"replace", "prev_output": <path or None>, "archive": <path>}
    or None if the folder is not a refresh.

      REPLACE  — fold the leftover output\\ into the human's pending `_archive*` folder, then
                 rename it `_archived-<date>` (consuming the mode switch). New loose inputs stay.
      SUPPLEMENT — no human archive: move output\\ into a skill-made `_archived-<date>\\output\\`
                 so the prior run is preserved and the gate reopens. ALL loose inputs stay.
    `prev_output` is where the previous run's artifacts now live — read its figures.json with
    `load_figures` to build the "What changed" table."""
    if mode is None:
        mode=refresh_mode(company_dir, settle=0)   # caller has already gated on settle
    if mode is None:
        return None
    out=os.path.join(company_dir,"output")
    date=datetime.date.today().isoformat()
    def _stamp_dir(base):
        d=os.path.join(company_dir,base+"-"+date)
        if os.path.exists(d):
            d=os.path.join(company_dir,base+"-"+datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
        return d
    prev=None
    if mode=="replace":
        pend=pending_archive_dirs(company_dir)
        archive=pend[0] if pend else _stamp_dir("_archive")
        os.makedirs(archive,exist_ok=True)
        if os.path.isdir(out):
            dest=os.path.join(archive,"output")
            if os.path.exists(dest):
                dest=os.path.join(archive,"output-"+datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
            shutil.move(out,dest); prev=dest
        consumed=_stamp_dir("_archived")
        os.rename(archive,consumed)
        if prev: prev=os.path.join(consumed, os.path.basename(prev))
        return {"mode":mode,"prev_output":prev,"archive":consumed}
    else:  # supplement — skill-made archive, past-tense so it is never a replace signal
        archive=_stamp_dir("_archived")
        os.makedirs(archive,exist_ok=True)
        if os.path.isdir(out):
            dest=os.path.join(archive,"output")
            shutil.move(out,dest); prev=dest
        return {"mode":mode,"prev_output":prev,"archive":archive}

# ---- "What changed" support (figures persisted per run; diffed on a supplement refresh) ----

def save_figures(output_dir, figures):
    """Persist this run's key figures for future diffing. Writes <output_dir>\\figures.json.
    Call it every run (both first runs and refreshes) so the next refresh has a baseline."""
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir,"figures.json"),"w",encoding="utf-8") as f:
        json.dump(figures, f, indent=2, default=str)

def load_figures(output_dir):
    """Read figures.json from a run's output folder (e.g. prepare_refresh()['prev_output']).
    Returns the dict, or None if absent/unreadable."""
    if not output_dir: return None
    p=os.path.join(output_dir,"figures.json")
    if not os.path.isfile(p): return None
    try:
        with open(p,encoding="utf-8") as f: return json.load(f)
    except Exception:
        return None

def diff_figures(prev, curr):
    """Compare two flat {metric: value} dicts for the "What changed" table. Returns rows
    [(metric, prev, now, delta, pct_str)]: numeric keys get delta + signed %, non-numeric or
    missing sides get blanks, keys only in one side are marked "(new) k" / "(dropped) k"."""
    prev=prev or {}; curr=curr or {}
    def num(v):
        try: return float(v)
        except (TypeError, ValueError): return None
    rows=[]
    for k in curr:
        if k in prev:
            a,b=num(prev[k]),num(curr[k])
            if a is None or b is None:
                rows.append((k, prev[k], curr[k], "", ""))
            else:
                d=b-a
                rows.append((k, a, b, d, (f"{d/a*100:+.1f}%" if a else "n/a")))
    for k in curr:
        if k not in prev: rows.append((f"(new) {k}", "", curr[k], "", ""))
    for k in prev:
        if k not in curr: rows.append((f"(dropped) {k}", prev[k], "", "", ""))
    return rows
