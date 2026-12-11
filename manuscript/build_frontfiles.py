"""Bài 8 (Clinical Radiology): separate submission items required by the Editorial Manager upload step:
  out/Title_page.docx, out/Abstract.docx, out/Declaration_of_interest.docx (from manuscript_filled.md; run fill_values.py first).
usage: PYTHONPATH=../pylib ~/paper_fm/venv/bin/python manuscript/build_frontfiles.py"""
import os, re
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn
H = os.path.dirname(os.path.abspath(__file__)); OUT = f"{H}/out"; FONT = "Times New Roman"
md = open(f"{H}/manuscript_filled.md").read()
title = md.split("\n", 1)[0].lstrip("# ").strip()
abstract = md.split("## Abstract", 1)[1].split("## Introduction", 1)[0].strip()
coi = md.split("## Declaration of competing interests", 1)[1].split("##", 1)[0].strip()

def new():
    d = Document(); st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(12); st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.paragraph_format.line_spacing = 2.0; st.paragraph_format.space_after = Pt(0)
    for s in d.sections: s.page_height, s.page_width = Cm(29.7), Cm(21.0); s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.54)
    return d

def para(d, text, bold=False, size=None):
    p = d.add_paragraph()
    for part in re.split(r"(\^[^^]+\^)", text):  # ^a^ -> superscript
        if not part: continue
        sup = part.startswith("^") and part.endswith("^"); r = p.add_run(part.strip("^") if sup else part)
        r.font.superscript = sup; r.bold = bold
        if size: r.font.size = Pt(size)
    return p

# Title page (Clinical Radiology technical check 11/12/2026: all declarations on the title page; manuscript stays blinded)
def sec(name):
    return md.split(f"## {name}", 1)[1].split("\n## ", 1)[0].split("<!--TABLES-->", 1)[0].strip()
AFF = ("Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering (HCM-UTE), "
       "1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam")
d = new(); para(d, "Title page", bold=True); para(d, title, bold=True, size=14); para(d, "")
para(d, "Quang-Tuyen Lai^a^ (ORCID 0009-0003-9898-9696), Thanh-Nghia Nguyen^a,*^ (ORCID 0000-0001-7366-2257)")
para(d, "^a^ " + AFF)
para(d, ""); para(d, "*Corresponding author", bold=True)
para(d, "Thanh-Nghia Nguyen, " + AFF + ". E-mail: nghiant@hcmute.edu.vn")
para(d, "E-mail of first author: 2612108@student.hcmute.edu.vn")
para(d, ""); para(d, "Declarations", bold=True, size=13)
for head, name in [("Declaration of competing interests", "Declaration of competing interests"), ("Funding", "Funding"),
                   ("Ethics approval statement", "Ethics statement"), ("Data availability statement", "Data availability"),
                   ("CRediT authorship contribution statement", "CRediT authorship contribution statement"),
                   ("Declaration of generative AI and AI-assisted technologies in the manuscript preparation process",
                    "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process")]:
    para(d, head, bold=True); para(d, sec(name))
para(d, "Acknowledgements", bold=True)
para(d, "We would like to thank the Ho Chi Minh City University of Technology and Engineering (HCM-UTE), Vietnam.")
d.save(f"{OUT}/Title_page.docx")

# Abstract
d = new(); para(d, title, bold=True); para(d, "Abstract", bold=True)
for line in [l for l in abstract.split("\n") if l.strip()]:
    m = re.match(r"^([A-Z][A-Z &]+):\s*(.*)$", line)
    if m:
        p = d.add_paragraph(); p.add_run(m.group(1) + ": ").bold = True; p.add_run(m.group(2))
    else:
        para(d, line)
d.save(f"{OUT}/Abstract.docx")

# Declaration of interest (Elsevier template wording)
d = new(); para(d, "Declaration of interests", bold=True); para(d, title)
para(d, "☒ The authors declare that they have no known competing financial interests or personal relationships that could have appeared "
        "to influence the work reported in this paper.")
para(d, "☐ The authors declare the following financial interests/personal relationships which may be considered as potential competing interests:")
para(d, ""); para(d, "Quang-Tuyen Lai, Thanh-Nghia Nguyen")
d.save(f"{OUT}/Declaration_of_interest.docx")
print("abstract words:", len(re.sub(r"Keywords:.*", "", abstract).split()), "| coi:", coi)
