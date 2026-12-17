"""Bài 8 (British Journal of Radiology; Clinical Radiology until 17/12/2026). Build the submission Word files from the filled Markdown (run fill_values.py first):
  out/Manuscript.docx   title and author block, abstract, main text, declarations, references; each table and figure is placed
                        after the paragraph that first cites it (figures also saved as separate files in out/figures)
  out/Supplementary_material.docx, out/Cover_letter.docx, out/STARD_checklist.docx
Times New Roman 12 pt, double spacing, continuous line numbers, page numbers. out/ is git-ignored.
usage: PYTHONPATH=../pylib ~/paper_fm/venv/bin/python manuscript/build_docx.py"""
import os, re
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from omml import eq_paragraph
from eqs_p8 import EQS
H = os.path.dirname(os.path.abspath(__file__)); OUT = f"{H}/out"; os.makedirs(OUT, exist_ok=True); FONT = "Times New Roman"


def base(doc, spacing=2.0, line_numbers=True):
    st = doc.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(12); st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = st.paragraph_format; pf.line_spacing = spacing; pf.space_after = Pt(0); pf.space_before = Pt(0)
    for s in doc.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21.0); s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.54)  # A4
        if line_numbers:
            ln = OxmlElement("w:lnNumType"); ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous"); ln.set(qn("w:distance"), "283")
            s._sectPr.find(qn("w:pgMar")).addnext(ln)
        fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = fp.add_run()
        f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); it = OxmlElement("w:instrText"); it.text = "PAGE"
        f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end"); r._r.extend([f1, it, f2])
    cp = doc.core_properties; cp.author = ""; cp.last_modified_by = ""; cp.comments = ""


TOK = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|\^[^^\s]+\^|~[^~\s]+~)")
def runs(p, text, size=None, bold=False):
    for part in TOK.split(text):
        if not part: continue
        if part.startswith("**"): r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*") and len(part) > 2: r = p.add_run(part[1:-1]); r.italic = True; r.bold = bold
        elif part.startswith("^"): r = p.add_run(part[1:-1]); r.font.superscript = True
        elif part.startswith("~"): r = p.add_run(part[1:-1]); r.font.subscript = True
        else: r = p.add_run(part); r.bold = bold
        if size: r.font.size = Pt(size)


def para(doc, text, bold=False, size=None, align=None, keep=False, indent=False):
    p = doc.add_paragraph(); runs(p, text, size, bold)
    if align is not None: p.alignment = align
    if keep: p.paragraph_format.keep_with_next = True
    if indent: p.paragraph_format.first_line_indent = Cm(0.75)
    return p


def heading(doc, text, level):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = True; r.italic = level == 3; r.font.size = Pt(14 if level == 1 else 12)
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.keep_with_next = True; return p


def page_break(doc): doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def table(doc, rows, notes, size=9):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows if not re.match(r"^\|\s*:?-", r)]
    nc = len(cells[0]); tb = doc.add_table(rows=len(cells), cols=nc); tb.alignment = WD_TABLE_ALIGNMENT.CENTER; tb.autofit = False
    for i, row in enumerate(cells):
        for j in range(nc):
            p = tb.cell(i, j).paragraphs[0]; p.paragraph_format.line_spacing = 1.0; runs(p, row[j] if j < len(row) else "", size, bold=i == 0)
    tot = 16.0; L = [max(len(re.sub(r"[*^]", "", r[j])) if j < len(r) else 1 for r in cells) ** 0.6 + 1 for j in range(nc)]; ws = [tot * x / sum(L) for x in L]
    for row in tb.rows:
        for c, w in zip(row.cells, ws): c.width = Cm(w)
    for gc, w in zip(tb._tbl.tblGrid.findall(qn("w:gridCol")), ws): gc.set(qn("w:w"), str(int(w / 2.54 * 1440)))
    b = OxmlElement("w:tblBorders")
    for edge, val in (("top", "single"), ("bottom", "single"), ("insideH", "nil"), ("insideV", "nil"), ("left", "nil"), ("right", "nil")):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), val); e.set(qn("w:sz"), "6"); b.append(e)
    tb._tbl.tblPr.append(b)
    for c in tb.rows[0].cells:
        tcPr = c._tc.get_or_add_tcPr(); bb = OxmlElement("w:tcBorders"); e = OxmlElement("w:bottom"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "6"); bb.append(e); tcPr.append(bb)
    for ri, row in enumerate(tb.rows):  # keep each table on one page where it fits; repeat the header row
        trPr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); trPr.append(cs)
        if ri == 0: h = OxmlElement("w:tblHeader"); trPr.append(h)
        for c in row.cells:
            for q in c.paragraphs: q.paragraph_format.keep_with_next = ri < len(tb.rows) - 1 and len(tb.rows) <= 15
    for n in notes:
        p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.0; runs(p, n, 10)


def blocks(lines):
    i = 0
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l.strip() == "---": i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append(lines[i]); i += 1
            notes = []
            while i + 1 < len(lines) and not lines[i].strip() and lines[i + 1].strip() and not lines[i + 1].startswith(("#", "|", "**Table", "**Figure", "**Fig ", "---")):
                notes.append(lines[i + 1]); i += 2
            yield "table", (rows, notes); continue
        yield "line", l; i += 1


FIGS = {"1": "figures/Figure_1.png", "2": "figures/Figure_2.png", "3": "figures/Figure_3.png"}


def manuscript():
    md = open(f"{H}/manuscript_filled.md").read(); body, _, refs = md.partition("<!--REFERENCES-->")
    main, _, rest = body.partition("<!--TABLES-->"); tables, _, legends = rest.partition("<!--FIGURES-->")
    tab = {}; cur = None  # table number -> (caption, rows, notes)
    for kind, x in blocks(tables.split("\n")):
        if kind == "line" and x.startswith("**Table"): cur = re.match(r"\*\*Table (\d+)", x).group(1); tab[cur] = [x, None]
        elif kind == "table": tab[cur][1] = x
    fig = {}; cur = None  # BJR: caption + "Alt text:" line per figure
    for k, x in blocks(legends.split("\n")):
        if k != "line": continue
        if x.startswith("**Figure "): cur = re.match(r"\*\*Figure (\d+)", x).group(1); fig[cur] = [x]
        elif cur: fig[cur].append(x)
    done = set()
    def place(d, text):
        for m in re.finditer(r"(Table|Figure)s? (\d+)", text):
            key = m.group(1)[0] + m.group(2)
            if key in done: continue
            done.add(key)
    d = Document(); base(d, spacing=2.0); first = True; in_body = False
    TOP = ("Abstract", "Introduction", "Methods", "Data availability", "Materials and methods", "Results", "Discussion", "Declaration of competing interests", "Funding", "Ethics statement", "Data availability", "CRediT authorship contribution statement", "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process")
    eq_i = 0
    pre_abs = True; skip_decl = False  # Clinical Radiology: blinded manuscript (author block + declarations go to the title page)
    for kind, x in blocks(main.split("\n")):
        if kind == "table": table(d, *x); continue
        l = x
        if l.startswith("## Abstract"): pre_abs = False
        if l.startswith("## Declaration of competing"): skip_decl = True
        if skip_decl or (pre_abs and not l.startswith("# ")): continue
        if l.startswith("# "):
            if first: para(d, l[2:], bold=True, size=14); first = False
            else: heading(d, l[2:], 1)
            continue
        if l.startswith("## "):
            if l[3:] == "Abstract": pass
            if l[3:] == "Introduction": in_body = True
            if l[3:].startswith("Declaration of competing"): in_body = False
            heading(d, l[3:], 1 if (l[3:] in TOP or re.match(r"^\d+ ", l[3:])) else 2); continue
        if l.startswith("### "): heading(d, l[4:], 3); continue
        if l.strip() == "@EQ": eq_i += 1; eq_paragraph(d, EQS[eq_i - 1], str(eq_i), width_cm=16.0); continue
        para(d, l)
        if in_body: place(d, l)
    missing = [k for k in [f"T{t}" for t in tab] + [f"F{f}" for f in fig] if k not in done]
    assert not missing, f"never cited in the body: {missing}"
    page_break(d); heading(d, "References", 1)
    for r in [x for x in refs.strip().split("\n") if x.strip()]:
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.75); p.paragraph_format.first_line_indent = Cm(-0.75); runs(p, r)
    # BJR: tables at the end of the main text, each on its own page, then figure captions with figures (also supplied as separate files)
    for t in sorted(tab, key=int):
        page_break(d); cap, (rows, notes) = tab[t]; para(d, cap, keep=True); table(d, rows, notes)
    page_break(d); heading(d, "Figure legends", 1)  # BJR: legends + alt text in the manuscript; image files uploaded separately (fig1.tiff ...)
    for k in sorted(fig, key=int):
        for x in fig[k]: para(d, x)
        para(d, "")
    if os.path.exists(f"{H}/biographies_src.md"):
        page_break(d)
        for kind, x in blocks(open(f"{H}/biographies_src.md").read().split("\n")):
            if x.startswith("## "): heading(d, x[3:], 1)
            else: para(d, x).paragraph_format.space_after = Pt(6)
    d.save(f"{OUT}/Manuscript.docx")
    os.makedirs(f"{OUT}/figures", exist_ok=True)
    import shutil
    for k, f in FIGS.items(): shutil.copy(f"{H}/figures/fig{k}.tiff", f"{OUT}/figures/fig{k}.tiff"); shutil.copy(f"{H}/{f}", f"{OUT}/figures/fig{k}_preview.png")


def simple(src, dst, spacing=1.5, size=None):
    if not os.path.exists(f"{H}/{src}"): return
    d = Document(); base(d, spacing, line_numbers=False)
    for kind, x in blocks(open(f"{H}/{src}").read().split("\n")):
        if kind == "table": table(d, *x, size=size or 9); continue
        if x.startswith("# "): para(d, x[2:], bold=True, size=14); continue
        if x.startswith("## "): heading(d, x[3:], 2); continue
        if x.startswith("**Table"): para(d, x, keep=True); continue
        if x.startswith("![") and "](" in x:  # embedded figure (local file; dataset-derived images are never committed)
            f = x[x.index("](") + 2:x.rindex(")")]; f = f if f.startswith("/") else f"{H}/{f}"
            if os.path.exists(f): d.add_picture(f, width=Cm(15)); continue
        para(d, x).paragraph_format.space_after = Pt(6)
    d.save(f"{OUT}/{dst}")


if __name__ == "__main__":
    manuscript(); simple("supplement_filled.md", "Supplementary_material.docx")
    simple("cover_letter_filled.md", "Cover_letter.docx", 1.15); simple("stard_src.md", "STARD_checklist.docx", 1.15, size=9); print("built", sorted(os.listdir(OUT)))
