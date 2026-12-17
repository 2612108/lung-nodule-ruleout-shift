"""Bài 8 (British Journal of Radiology): out/Title_page.docx — the separate title page of a double-anonymised submission
(type, title, authors with degrees, affiliation, corresponding author address, keywords, abstract copy, conflicts, funding,
acknowledgements, ethics, data availability with the repository link, CRediT, AI use). Run fill_values.py first.
usage: PYTHONPATH=../pylib ~/paper_fm/venv/bin/python manuscript/build_frontfiles.py"""
import os, re
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn
H = os.path.dirname(os.path.abspath(__file__)); OUT = f"{H}/out"; FONT = "Times New Roman"
md = open(f"{H}/manuscript_filled.md").read()
title = md.split("\n", 1)[0].lstrip("# ").strip()
abstract = md.split("## Abstract", 1)[1].split("## Introduction", 1)[0].strip()
kw = [l for l in abstract.split("\n") if l.startswith("Keywords")][0]; abstract = abstract.replace(kw, "").strip()
TP = open(f"{H}/titlepage_src.md").read()

def new():
    d = Document(); st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(12); st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.paragraph_format.line_spacing = 1.5; st.paragraph_format.space_after = Pt(4)
    for s in d.sections: s.page_height, s.page_width = Cm(29.7), Cm(21.0); s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.54)
    return d

def para(d, text, bold=False, size=None):
    p = d.add_paragraph()
    for part in re.split(r"(\^[^^]+\^|\*\*[^*]+\*\*)", text):
        if not part: continue
        sup = part.startswith("^") and part.endswith("^"); b = part.startswith("**")
        r = p.add_run(part.strip("^") if sup else (part[2:-2] if b else part)); r.font.superscript = sup; r.bold = bold or b
        if size: r.font.size = Pt(size)
    return p

AFF = ("Department of Biomedical Engineering, Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering, "
       "1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam")
d = new(); para(d, "Title page", bold=True)
sec = dict(re.findall(r"## ([^\n]+)\n\n(.*?)(?=\n## |\Z)", TP, flags=re.S))
para(d, "Type of manuscript", bold=True); para(d, sec["Type of manuscript"].strip())
para(d, "Title", bold=True); para(d, title, bold=True, size=13)
para(d, "Short title", bold=True); para(d, "Artificial intelligence lung nodule rule-out across screening cohorts")
para(d, "Authors", bold=True)
para(d, "Quang-Tuyen Lai, BEng^a^ (ORCID 0009-0003-9898-9696); Thanh-Nghia Nguyen, PhD^a,*^ (ORCID 0000-0001-7366-2257)")
para(d, "^a^ " + AFF)
para(d, "*Corresponding author: Thanh-Nghia Nguyen, PhD, " + AFF + ". Email: nghiant@hcmute.edu.vn")
para(d, "Keywords", bold=True); para(d, kw.replace("Keywords: ", ""))
para(d, "Abstract", bold=True)
for line in [l for l in abstract.split("\n") if l.strip()]: para(d, line)
for name in [k for k in sec if k != "Type of manuscript"]:
    para(d, name, bold=True); para(d, sec[name].strip())
d.save(f"{OUT}/Title_page.docx"); print("title page done; abstract words", len(abstract.split()) - 5)
