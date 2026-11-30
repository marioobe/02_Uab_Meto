"""Membangun DOCX naskah JTIIK dari Artikel_UabMeto_JTIIK.md.

Jalankan dari akar proyek:
    python docs/Jurnal/buat_docx.py
"""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

BASE = Path(__file__).resolve().parent
MD_PATH = BASE / "Artikel_UabMeto_JTIIK.md"
OUT_PATH = BASE / "Artikel_UabMeto_JTIIK.docx"

TWO_COLUMN = True
COL_WIDTH_CM = 8.2
BODY_FONT = "Times New Roman"
BODY_SIZE = 10

doc = Document()

# ---------------------------------------------------------------- halaman
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)
section.left_margin = Cm(2.2)
section.right_margin = Cm(2.2)

style = doc.styles["Normal"]
style.font.name = BODY_FONT
style.font.size = Pt(BODY_SIZE)
style.paragraph_format.space_after = Pt(0)
style.paragraph_format.line_spacing = 1.0


def set_columns(section_obj, count: int, space_twips: int = 425) -> None:
    cols = section_obj._sectPr.xpath("./w:cols")[0]
    cols.set(qn("w:num"), str(count))
    cols.set(qn("w:space"), str(space_twips))


set_columns(section, 1)


def add_page_number(paragraph) -> None:
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(end)
    run.font.size = Pt(9)
    run.font.name = BODY_FONT


def bottom_border(paragraph) -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "333333")
    pBdr.append(bottom)
    pPr.append(pBdr)


# header
header = section.header
hp = header.paragraphs[0]
hp.paragraph_format.space_after = Pt(0)
r = hp.add_run("Jurnal Teknologi Informasi dan Ilmu Komputer (JTIIK)")
r.bold = True
r.font.size = Pt(8.5)
r.font.name = BODY_FONT

hp2 = header.add_paragraph()
hp2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hp2.paragraph_format.space_after = Pt(0)
r = hp2.add_run("p-ISSN: 2355-7699   e-ISSN: 2528-6579")
r.font.size = Pt(8.5)
r.font.name = BODY_FONT
bottom_border(hp2)

footer = section.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_page_number(fp)


# ---------------------------------------------------------------- inline
def add_runs(paragraph, text: str, size: float = BODY_SIZE,
             italic: bool = False) -> None:
    pattern = re.compile(r"(\*\*.+?\*\*|`.+?`)")
    for part in pattern.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(size - 1)
        else:
            run = paragraph.add_run(part)
        run.font.name = BODY_FONT
        run.font.size = Pt(size)
        run.italic = italic


def add_para(text: str, size: float = BODY_SIZE, indent: bool = True,
             align=WD_ALIGN_PARAGRAPH.JUSTIFY, italic: bool = False,
             space_after: float = 3) -> None:
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.first_line_indent = Cm(0.8) if indent else Cm(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.0
    add_runs(p, text, size=size, italic=italic)


def add_heading(text: str, level: int) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10 if level == 2 else 6)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.name = BODY_FONT
    run.font.size = Pt(10.5 if level == 2 else 10)


def shade(cell, color: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def add_table(table_lines: list[str]) -> None:
    rows: list[list[str]] = []
    for line in table_lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
            continue
        rows.append(cells)
    if not rows:
        return

    ncols = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=ncols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    fractions = {
        2: [0.35, 0.65],
        3: [0.30, 0.20, 0.50],
        4: [0.32, 0.22, 0.26, 0.20],
        5: [0.28, 0.18, 0.18, 0.18, 0.18],
        6: [0.30, 0.14, 0.14, 0.14, 0.14, 0.14],
    }.get(ncols, [1 / ncols] * ncols)
    widths = [Cm(COL_WIDTH_CM * f) for f in fractions]

    tblPr = table._tbl.tblPr
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(int(Cm(COL_WIDTH_CM).twips)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)

    for c_idx in range(ncols):
        table.columns[c_idx].width = widths[c_idx]

    for r_idx, row in enumerate(rows):
        for c_idx in range(ncols):
            cell = table.cell(r_idx, c_idx)
            cell.width = widths[c_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            p.alignment = (WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0
                           else WD_ALIGN_PARAGRAPH.CENTER)
            value = row[c_idx] if c_idx < len(row) else ""
            add_runs(p, value, size=8)
            if r_idx == 0:
                for run in p.runs:
                    run.bold = True
                shade(cell, "E8E3D5")

    # Baris "Nilai keseluruhan" di Tabel 7: gabungkan kolom nilai.
    for r_idx, row in enumerate(rows):
        if row and row[0].startswith("Nilai keseluruhan") and ncols >= 4:
            merged = table.cell(r_idx, 2).merge(table.cell(r_idx, ncols - 1))
            merged.text = ""
            p = merged.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            add_runs(p, row[2] if len(row) > 2 else "", size=8)

    trPr = table.rows[0]._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    trPr.append(tbl_header)


def add_caption(text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text.replace("**", ""))
    run.bold = True
    run.font.name = BODY_FONT
    run.font.size = Pt(8.5)


COLUMN_FIGURES = {
    "fig1_mdlc.png": "fig1_mdlc_col.png",
    "fig2_arsitektur.png": "fig2_arsitektur_col.png",
    "fig4_prepost.png": "fig4_prepost_col.png",
}


def add_image(rel_path: str, caption: str) -> None:
    path = (BASE / rel_path).resolve()
    if path.name in COLUMN_FIGURES:
        path = path.with_name(COLUMN_FIGURES[path.name])
    if not path.exists():
        add_para(f"[Gambar tidak ditemukan: {rel_path}]", indent=False)
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run()
    run.add_picture(str(path), width=Cm(COL_WIDTH_CM))

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(6)
    r = cap.add_run(caption)
    r.italic = True
    r.font.name = BODY_FONT
    r.font.size = Pt(8.5)


# ---------------------------------------------------------------- isi markdown
lines = MD_PATH.read_text(encoding="utf-8").splitlines()
title = lines[0].lstrip("# ").strip()

nonempty = [k for k in range(1, len(lines)) if lines[k].strip()]
authors = lines[nonempty[0]].strip()
affiliation = lines[nonempty[1]].strip()
email = lines[nonempty[2]].strip()
correspondence = lines[nonempty[3]].strip().replace("\\*", "*")
dates = lines[nonempty[4]].strip()
i = nonempty[5]

while i < len(lines) and (not lines[i].strip() or lines[i].startswith(">")):
    i += 1

if lines[i].startswith("## Abstrak"):
    i += 1
abstract_id: list[str] = []
while i < len(lines) and not lines[i].startswith("**Kata kunci:**"):
    if lines[i].strip():
        abstract_id.append(lines[i].strip())
    i += 1
keywords_id = lines[i].replace("**Kata kunci:**", "").strip()
i += 1

while i < len(lines) and not lines[i].strip():
    i += 1
en_title = lines[i].lstrip("# ").strip()
i += 1
while i < len(lines) and not lines[i].strip():
    i += 1
if lines[i].startswith("## Abstract"):
    i += 1
abstract_en: list[str] = []
while i < len(lines) and not lines[i].startswith("**Keywords:**"):
    if lines[i].strip():
        abstract_en.append(lines[i].strip())
    i += 1
keywords_en = lines[i].replace("**Keywords:**", "").strip()
i += 1

# ---------------------------------------------------------------- halaman judul
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(10)
r = p.add_run(title)
r.bold = True
r.font.name = BODY_FONT
r.font.size = Pt(14)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
r = p.add_run(authors.replace("\\*", "*"))
r.font.name = BODY_FONT
r.font.size = Pt(10)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run(affiliation)
r.font.name = BODY_FONT
r.font.size = Pt(9)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run(email)
r.font.name = BODY_FONT
r.font.size = Pt(9)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run(correspondence)
r.font.name = BODY_FONT
r.font.size = Pt(9)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(10)
r = p.add_run(dates)
r.font.name = BODY_FONT
r.font.size = Pt(9)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(6)
r = p.add_run("Abstrak")
r.bold = True
r.font.name = BODY_FONT
r.font.size = Pt(10)

add_para(" ".join(abstract_id), size=9, indent=False)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
r = p.add_run("Kata kunci: ")
r.bold = True
r.font.name = BODY_FONT
r.font.size = Pt(9)
r = p.add_run(keywords_id)
r.italic = True
r.font.name = BODY_FONT
r.font.size = Pt(9)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(6)
p.paragraph_format.space_after = Pt(6)
r = p.add_run(en_title)
r.bold = True
r.italic = True
r.font.name = BODY_FONT
r.font.size = Pt(11)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(6)
r = p.add_run("Abstract")
r.bold = True
r.italic = True
r.font.name = BODY_FONT
r.font.size = Pt(10)

add_para(" ".join(abstract_en), size=9, indent=False, italic=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Keywords: ")
r.bold = True
r.font.name = BODY_FONT
r.font.size = Pt(9)
r = p.add_run(keywords_en)
r.italic = True
r.font.name = BODY_FONT
r.font.size = Pt(9)

rule = doc.add_paragraph()
rule.paragraph_format.space_after = Pt(0)
bottom_border(rule)

# ---------------------------------------------------------------- badan
body_section = doc.add_section(WD_SECTION.NEW_PAGE)
body_section.top_margin = Cm(2.0)
body_section.bottom_margin = Cm(2.0)
body_section.left_margin = Cm(2.2)
body_section.right_margin = Cm(2.2)
set_columns(body_section, 2 if TWO_COLUMN else 1)

body_lines = lines[i:]

j = 0
while j < len(body_lines):
    raw = body_lines[j].rstrip()
    line = raw.strip()

    if not line:
        j += 1
        continue

    if line.startswith("```"):
        j += 1
        code: list[str] = []
        while j < len(body_lines) and not body_lines[j].strip().startswith("```"):
            code.append(body_lines[j].rstrip())
            j += 1
        j += 1
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run("\n".join(code))
        r.font.name = "Consolas"
        r.font.size = Pt(8.5)
        continue

    if line.startswith("### "):
        add_heading(line[4:].strip(), 3)
        j += 1
        continue

    if line.startswith("## "):
        add_heading(line[3:].strip(), 2)
        j += 1
        continue

    if line.startswith("!["):
        match = re.match(r"!\[(.*?)\]\((.*?)\)", line)
        if match:
            add_image(match.group(2), match.group(1))
        j += 1
        continue

    if line.startswith("|"):
        table_lines: list[str] = []
        while j < len(body_lines) and body_lines[j].strip().startswith("|"):
            table_lines.append(body_lines[j].strip())
            j += 1
        add_table(table_lines)
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        continue

    if line.startswith("**Tabel"):
        add_caption(line)
        j += 1
        continue

    if line.startswith("> "):
        j += 1
        continue

    if line.startswith("- "):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        add_runs(p, line[2:].strip(), size=9)
        j += 1
        continue

    if re.match(r"^\d+\.\s", line):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        p.paragraph_format.space_after = Pt(2)
        add_runs(p, line, size=9)
        j += 1
        continue

    paragraph_parts = [line]
    j += 1
    while j < len(body_lines):
        nxt = body_lines[j].strip()
        if not nxt or re.match(r"^(##|###|!\[|\||\*\*Tabel|- |\d+\.\s|```|> )", nxt):
            break
        paragraph_parts.append(nxt)
        j += 1
    add_para(" ".join(paragraph_parts))

doc.save(OUT_PATH)
print("OK", OUT_PATH, OUT_PATH.stat().st_size, "bytes")
