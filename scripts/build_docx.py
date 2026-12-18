# -*- coding: utf-8 -*-
"""
Build Bao_cao_Nhom_9_CH2051.docx directly from REPORT_FINAL.md + 3 PNG figures + BK logo.
Uses pypandoc (Markdown + LaTeX -> native Word OMML equations) + python-docx/lxml styling.
"""
import os
import re
import sys
import pymupdf
import pypandoc
import docx
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

sys.stdout.reconfigure(encoding="utf-8")

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH_DIR = os.path.join(PROJECT_DIR, "output")
os.makedirs(SCRATCH_DIR, exist_ok=True)
SAMPLE_PDF = os.path.join(PROJECT_DIR, "Mẫu format.pdf")
REPORT_MD = os.path.join(PROJECT_DIR, "REPORT_FINAL.md")
OUT_DOCX = os.path.join(PROJECT_DIR, "Bao_cao_Nhom_9_CH2051_v2.docx")

BK_LOGO = os.path.join(SCRATCH_DIR, "bk_logo.png")
BODY_MD = os.path.join(SCRATCH_DIR, "report_body.md")
BASE_DOCX = os.path.join(SCRATCH_DIR, "pandoc_base.docx")


def extract_bk_logo():
    doc = pymupdf.open(SAMPLE_PDF)
    pix = pymupdf.Pixmap(doc, 93)
    if pix.n - pix.alpha > 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    pix.save(BK_LOGO)
    doc.close()
    print(f"Extracted BK logo -> {BK_LOGO} ({pix.width}x{pix.height})")


def preprocess_markdown():
    with open(REPORT_MD, "r", encoding="utf-8") as f:
        text = f.read()

    # Drop top title, formatting note, and leading ---
    text = re.sub(r"^#\s+BÁO CÁO.*?\n---\s*\n", "", text, count=1, flags=re.S)
    # Drop Phụ lục A layout note
    text = text.replace("*(Trình bày gọn trong 1 trang A4 riêng biệt khi dàn trang `.docx`.)*\n\n", "")
    # Remove standalone horizontal rules ---
    text = re.sub(r"\n---\s*\n", "\n\n", text)
    # Strip image alt-text so Pandoc doesn't emit a duplicate caption paragraph above Hình 1/2/3
    text = re.sub(r"!\[[^\]]*\]\((figures/[^)]+)\)", r"![](\1)", text)
    # Shift headings: ## -> #, ### -> ##, #### -> ###
    lines = []
    for line in text.splitlines():
        if line.startswith("#### "):
            lines.append("### " + line[5:])
        elif line.startswith("### "):
            lines.append("## " + line[4:])
        elif line.startswith("## "):
            lines.append("# " + line[3:])
        else:
            lines.append(line)
    out = "\n".join(lines) + "\n"
    with open(BODY_MD, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"Preprocessed Markdown -> {BODY_MD}")


def convert_with_pandoc():
    print("Pandoc version:", pypandoc.get_pandoc_version())
    pypandoc.convert_file(
        BODY_MD,
        to="docx",
        format="markdown+tex_math_dollars+pipe_tables+raw_html",
        outputfile=BASE_DOCX,
        extra_args=[
            "--standalone",
            f"--resource-path={PROJECT_DIR}",
        ],
    )
    print(f"Pandoc base docx -> {BASE_DOCX}")


# ==============================================================================
# OOXML HELPERS
# ==============================================================================
def set_run_font(run, name="Times New Roman", size_pt=None, bold=None, italic=None, color_hex=None):
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color_hex is not None:
        run.font.color.rgb = RGBColor.from_string(color_hex)
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), name)


def set_para_runs_font(para, name="Times New Roman", size_pt=None, bold=None, italic=None, color_hex=None):
    # Only touch direct w:r children (leave m:oMath / m:r untouched so Cambria Math stays intact)
    for child in para._p:
        if child.tag == qn("w:r"):
            rPr = child.find(qn("w:rPr"))
            if rPr is None:
                rPr = OxmlElement("w:rPr")
                child.insert(0, rPr)
            rFonts = rPr.find(qn("w:rFonts"))
            if rFonts is None:
                rFonts = OxmlElement("w:rFonts")
                rPr.insert(0, rFonts)
            for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                rFonts.set(qn(attr), name)
            if size_pt is not None:
                val = str(int(round(size_pt * 2)))
                for t in ("w:sz", "w:szCs"):
                    el = rPr.find(qn(t))
                    if el is None:
                        el = OxmlElement(t)
                        rPr.append(el)
                    el.set(qn("w:val"), val)
            if bold is not None:
                for t in ("w:b", "w:bCs"):
                    el = rPr.find(qn(t))
                    if bold and el is None:
                        rPr.append(OxmlElement(t))
                    elif not bold and el is not None:
                        rPr.remove(el)
            if italic is not None:
                for t in ("w:i", "w:iCs"):
                    el = rPr.find(qn(t))
                    if italic and el is None:
                        rPr.append(OxmlElement(t))
                    elif not italic and el is not None:
                        rPr.remove(el)
            if color_hex is not None:
                el = rPr.find(qn("w:color"))
                if el is None:
                    el = OxmlElement("w:color")
                    rPr.append(el)
                el.set(qn("w:val"), color_hex)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for side, spec in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        if spec is None:
            continue
        el = tcBorders.find(qn(f"w:{side}"))
        if el is None:
            el = OxmlElement(f"w:{side}")
            tcBorders.append(el)
        if spec == "none":
            el.set(qn("w:val"), "none")
        else:
            val, sz, color = spec
            el.set(qn("w:val"), val)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), color)


def set_cell_margins(cell, top=45, bottom=45, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = tcPr.find(qn("w:tcMar"))
    if tcMar is None:
        tcMar = OxmlElement("w:tcMar")
        tcPr.append(tcMar)
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        el = tcMar.find(qn(f"w:{side}"))
        if el is None:
            el = OxmlElement(f"w:{side}")
            tcMar.append(el)
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tcPr.append(shd)
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)


def set_table_borders(table, sz=4, color="000000", inside=True):
    tblPr = table._tbl.tblPr
    tblBorders = tblPr.find(qn("w:tblBorders"))
    if tblBorders is None:
        tblBorders = OxmlElement("w:tblBorders")
        tblPr.append(tblBorders)
    sides = ["top", "left", "bottom", "right"] + (["insideH", "insideV"] if inside else [])
    for s in sides:
        el = tblBorders.find(qn(f"w:{s}"))
        if el is None:
            el = OxmlElement(f"w:{s}")
            tblBorders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
    if not inside:
        for s in ("insideH", "insideV"):
            el = tblBorders.find(qn(f"w:{s}"))
            if el is None:
                el = OxmlElement(f"w:{s}")
                tblBorders.append(el)
            el.set(qn("w:val"), "none")


def clear_table_borders(table):
    tblPr = table._tbl.tblPr
    tblBorders = tblPr.find(qn("w:tblBorders"))
    if tblBorders is None:
        tblBorders = OxmlElement("w:tblBorders")
        tblPr.append(tblBorders)
    for s in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = tblBorders.find(qn(f"w:{s}"))
        if el is None:
            el = OxmlElement(f"w:{s}")
            tblBorders.append(el)
        el.set(qn("w:val"), "none")


def add_field(para, field_text, font_name="Consolas", size_pt=8.5):
    def _mk_r():
        r = OxmlElement("w:r")
        rPr = OxmlElement("w:rPr")
        rFonts = OxmlElement("w:rFonts")
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            rFonts.set(qn(a), font_name)
        rPr.append(rFonts)
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(int(size_pt * 2)))
        rPr.append(sz)
        r.append(rPr)
        return r

    r1 = _mk_r()
    fc1 = OxmlElement("w:fldChar")
    fc1.set(qn("w:fldCharType"), "begin")
    fc1.set(qn("w:dirty"), "true")
    r1.append(fc1)
    para._p.append(r1)

    r2 = _mk_r()
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {field_text} "
    r2.append(instr)
    para._p.append(r2)

    r3 = _mk_r()
    fc2 = OxmlElement("w:fldChar")
    fc2.set(qn("w:fldCharType"), "separate")
    r3.append(fc2)
    para._p.append(r3)

    r4 = _mk_r()
    t = OxmlElement("w:t")
    t.text = "1"
    r4.append(t)
    para._p.append(r4)

    r5 = _mk_r()
    fc3 = OxmlElement("w:fldChar")
    fc3.set(qn("w:fldCharType"), "end")
    r5.append(fc3)
    para._p.append(r5)


def scale_drawing_in_para(para, target_w_cm=None, target_h_cm=None):
    EMU_PER_CM = 360000
    for drawing in para._p.findall(f".//{qn('w:drawing')}"):
        extent = drawing.find(f".//{qn('wp:extent')}")
        if extent is None:
            continue
        cx = int(extent.get("cx"))
        cy = int(extent.get("cy"))
        if target_w_cm is not None:
            new_cx = int(target_w_cm * EMU_PER_CM)
            new_cy = int(cy * (new_cx / cx))
        elif target_h_cm is not None:
            new_cy = int(target_h_cm * EMU_PER_CM)
            new_cx = int(cx * (new_cy / cy))
        else:
            continue
        extent.set("cx", str(new_cx))
        extent.set("cy", str(new_cy))
        for ext in drawing.findall(f".//{qn('a:ext')}"):
            ext.set("cx", str(new_cx))
            ext.set("cy", str(new_cy))


def build_final_docx():
    doc = Document(BASE_DOCX)

    # Enable updateFields on open
    settings_el = doc.settings.element
    if settings_el.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings_el.append(uf)

    # Configure body section (currently sections[0])
    body_sec = doc.sections[0]
    body_sec.page_width = Cm(21.0)
    body_sec.page_height = Cm(29.7)
    body_sec.top_margin = Cm(2.4)
    body_sec.bottom_margin = Cm(2.0)
    body_sec.left_margin = Cm(2.5)
    body_sec.right_margin = Cm(2.0)
    body_sec.header_distance = Cm(1.0)
    body_sec.footer_distance = Cm(0.9)

    # Start page numbering at 1 on body section (Mục lục = Trang 1)
    sectPr_body = body_sec._sectPr
    pgNumType = sectPr_body.find(qn("w:pgNumType"))
    if pgNumType is None:
        pgNumType = OxmlElement("w:pgNumType")
        sectPr_body.append(pgNumType)
    pgNumType.set(qn("w:start"), "1")

    # Header on body section
    hdr = body_sec.header
    hdr.is_linked_to_previous = False
    for p in list(hdr.paragraphs):
        p._element.getparent().remove(p._element)
    htbl = hdr.add_table(rows=1, cols=2, width=Cm(16.5))
    clear_table_borders(htbl)
    htbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c0, c1 = htbl.rows[0].cells[0], htbl.rows[0].cells[1]
    c0.width = Cm(11.2)
    c1.width = Cm(5.3)
    c0.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    c1.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
    set_cell_borders(c0, bottom=("single", 4, "000000"))
    set_cell_borders(c1, bottom=("single", 4, "000000"))
    set_cell_margins(c0, top=0, bottom=40, left=0, right=0)
    set_cell_margins(c1, top=0, bottom=40, left=0, right=0)
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(0)
    r_logo = p0.add_run()
    r_logo.add_picture(BK_LOGO, width=Cm(0.68))
    r_uni = p0.add_run("  Trường Đại Học Bách Khoa - ĐHQG TP.HCM")
    set_run_font(r_uni, "Times New Roman", 11, bold=False, color_hex="000000")
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(0)
    r_fac = p1.add_run("Khoa Kỹ thuật hóa học")
    set_run_font(r_fac, "Times New Roman", 11, bold=False, color_hex="000000")

    # Footer on body section
    ftr = body_sec.footer
    ftr.is_linked_to_previous = False
    for p in list(ftr.paragraphs):
        p._element.getparent().remove(p._element)
    ftbl = ftr.add_table(rows=1, cols=2, width=Cm(16.5))
    clear_table_borders(ftbl)
    ftbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    fc0, fc1 = ftbl.rows[0].cells[0], ftbl.rows[0].cells[1]
    fc0.width = Cm(12.5)
    fc1.width = Cm(4.0)
    fc0.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    fc1.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    set_cell_borders(fc0, top=("single", 4, "000000"))
    set_cell_borders(fc1, top=("single", 4, "000000"))
    set_cell_margins(fc0, top=40, bottom=0, left=0, right=0)
    set_cell_margins(fc1, top=40, bottom=0, left=0, right=0)
    fp0 = fc0.paragraphs[0]
    fp0.paragraph_format.space_before = Pt(0)
    fp0.paragraph_format.space_after = Pt(0)
    fp0.paragraph_format.line_spacing = 1.05
    rf1 = fp0.add_run("Báo cáo bài tập extra Truyền khối - CH2051\nNiên khóa 2026 - 2027")
    set_run_font(rf1, "Consolas", 8.5, color_hex="000000")
    fp1 = fc1.paragraphs[0]
    fp1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp1.paragraph_format.space_before = Pt(0)
    fp1.paragraph_format.space_after = Pt(0)
    rf2 = fp1.add_run("Trang ")
    set_run_font(rf2, "Consolas", 8.5, color_hex="000000")
    add_field(fp1, "PAGE", "Consolas", 8.5)

    # ==========================================================================
    # STYLE BODY PARAGRAPHS, HEADINGS, EQUATIONS, IMAGES, TABLES
    # ==========================================================================
    in_appendix_a = False
    in_appendix_b = False

    # Identify table positions relative to Phụ lục A
    body_el = doc.element.body
    app_a_idx = None
    app_b_idx = None
    for idx, child in enumerate(body_el):
        if child.tag == qn("w:p"):
            txt = "".join(t.text or "" for t in child.findall(f".//{qn('w:t')}")).strip()
            if txt.startswith("PHỤ LỤC A"):
                app_a_idx = idx
            elif txt.startswith("PHỤ LỤC B"):
                app_b_idx = idx

    # Style paragraphs
    img_counter = 0
    for para in doc.paragraphs:
        sname = para.style.name if para.style else "Normal"
        txt = para.text.strip()
        has_omath_para = para._p.find(f".//{qn('m:oMathPara')}") is not None
        has_drawing = para._p.find(f".//{qn('w:drawing')}") is not None
        has_num = para._p.find(f".//{qn('w:numPr')}") is not None

        if sname == "Heading 1":
            set_para_runs_font(para, "Times New Roman", 15, bold=True, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.space_before = Pt(12)
            para.paragraph_format.space_after = Pt(6)
            para.paragraph_format.line_spacing = 1.25
            para.paragraph_format.keep_with_next = True
            if txt.startswith("PHỤ LỤC A") or txt.startswith("PHỤ LỤC B"):
                para.paragraph_format.page_break_before = True
                if txt.startswith("PHỤ LỤC A"):
                    set_para_runs_font(para, "Times New Roman", 13, bold=True, color_hex="000000")
                    para.paragraph_format.space_before = Pt(0)
                    para.paragraph_format.space_after = Pt(2)
        elif sname == "Heading 2":
            set_para_runs_font(para, "Times New Roman", 13, bold=True, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.space_before = Pt(10)
            para.paragraph_format.space_after = Pt(4)
            para.paragraph_format.line_spacing = 1.25
            para.paragraph_format.keep_with_next = True
        elif sname == "Heading 3":
            set_para_runs_font(para, "Times New Roman", 12, bold=True, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.space_before = Pt(6)
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.line_spacing = 1.25
            para.paragraph_format.keep_with_next = True
        elif has_drawing:
            img_counter += 1
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.space_before = Pt(6)
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.keep_with_next = True
            # Order in REPORT_FINAL: 1=Hình 1 (can_bang), 2=Hình 2 (cau_tao), 3=Hình 3 (pfd)
            if img_counter == 1:
                scale_drawing_in_para(para, target_w_cm=14.2)
            elif img_counter == 2:
                scale_drawing_in_para(para, target_h_cm=13.2)
            elif img_counter == 3:
                scale_drawing_in_para(para, target_w_cm=16.0)
        elif has_omath_para and not txt:
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.space_before = Pt(4)
            para.paragraph_format.space_after = Pt(4)
            para.paragraph_format.line_spacing = 1.15
        elif txt.startswith("Bảng ") and len(txt) < 160:
            set_para_runs_font(para, "Times New Roman", 10.5, italic=True, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.space_before = Pt(6)
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.line_spacing = 1.15
            para.paragraph_format.keep_with_next = True
            # Check if inside Phụ lục A
            p_idx = list(body_el).index(para._p)
            if app_a_idx is not None and p_idx > app_a_idx and (app_b_idx is None or p_idx < app_b_idx):
                set_para_runs_font(para, "Times New Roman", 9.5, italic=True, color_hex="000000")
                para.paragraph_format.space_before = Pt(2)
                para.paragraph_format.space_after = Pt(1)
        elif txt.startswith("Hình ") and len(txt) < 180:
            set_para_runs_font(para, "Times New Roman", 10.5, italic=True, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.space_before = Pt(2)
            para.paragraph_format.space_after = Pt(8)
            para.paragraph_format.line_spacing = 1.15
        elif sname == "Block Text":
            set_para_runs_font(para, "Times New Roman", 10.5, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.left_indent = Cm(0.4)
            para.paragraph_format.space_before = Pt(4)
            para.paragraph_format.space_after = Pt(6)
            para.paragraph_format.line_spacing = 1.25
            pPr = para._p.get_or_add_pPr()
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:left w:val="single" w:sz="18" w:space="8" w:color="0000B3"/></w:pBdr>')
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F4F6F9"/>')
            pPr.append(pBdr)
            pPr.append(shd)
        elif has_num or "List" in sname:
            set_para_runs_font(para, "Times New Roman", 12, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.line_spacing = 1.35
            para.paragraph_format.space_before = Pt(1)
            para.paragraph_format.space_after = Pt(3)
        else:
            set_para_runs_font(para, "Times New Roman", 12, color_hex="000000")
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.line_spacing = 1.45
            para.paragraph_format.first_line_indent = Cm(0.65)
            para.paragraph_format.space_before = Pt(0)
            para.paragraph_format.space_after = Pt(3)
            if txt.startswith("["):  # Tài liệu tham khảo
                para.paragraph_format.first_line_indent = Cm(0)
                para.paragraph_format.left_indent = Cm(0.75)
                para.paragraph_format.first_line_indent = Cm(-0.75)
                para.paragraph_format.line_spacing = 1.3

    # Style all body tables
    for tbl in doc.tables:
        t_idx = list(body_el).index(tbl._tbl)
        is_app_a = app_a_idx is not None and t_idx > app_a_idx and (app_b_idx is None or t_idx < app_b_idx)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        set_table_borders(tbl, sz=4, color="000000", inside=True)

        ncols = len(tbl.columns)
        if is_app_a:
            font_sz = 6.5 if ncols == 4 else 6.8
            pad_tb = 2
            pad_lr = 40
            widths = [Cm(2.5), Cm(9.5), Cm(2.8), Cm(1.7)] if ncols == 4 else [Cm(2.6), Cm(13.9)]
        else:
            font_sz = 9.8 if ncols >= 6 else 10.2
            pad_tb = 42
            pad_lr = 65
            w_each = 16.5 / ncols
            widths = [Cm(w_each)] * ncols

        # Update tblGrid so Word honors exact column widths instead of Pandoc's equal gridCols
        tblGrid = tbl._tbl.find(qn("w:tblGrid"))
        if tblGrid is not None:
            for gc, w_cm in zip(tblGrid.findall(qn("w:gridCol")), widths):
                gc.set(qn("w:w"), str(int(round(w_cm.cm * 567))))

        for r_i, row in enumerate(tbl.rows):
            trPr = row._tr.get_or_add_trPr()
            if trPr.find(qn("w:cantSplit")) is None:
                trPr.append(OxmlElement("w:cantSplit"))
            if r_i == 0 and trPr.find(qn("w:tblHeader")) is None:
                trPr.append(OxmlElement("w:tblHeader"))

            for c_i, cell in enumerate(row.cells):
                cell.width = widths[c_i]
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                set_cell_margins(cell, top=pad_tb, bottom=pad_tb, left=pad_lr, right=pad_lr)
                if r_i == 0:
                    set_cell_shading(cell, "EEF2FF")
                for cp in cell.paragraphs:
                    cp.paragraph_format.first_line_indent = Cm(0)
                    cp.paragraph_format.space_before = Pt(0)
                    cp.paragraph_format.space_after = Pt(0)
                    cp.paragraph_format.line_spacing = 1.0 if is_app_a else 1.12
                    if r_i == 0:
                        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        set_para_runs_font(cp, "Times New Roman", font_sz, bold=True, color_hex="000000")
                    else:
                        if is_app_a:
                            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i in (0, 2, 3) and ncols == 4 else WD_ALIGN_PARAGRAPH.LEFT
                        else:
                            cp.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_i == 0 and ncols <= 4 else WD_ALIGN_PARAGRAPH.CENTER
                        set_para_runs_font(cp, "Times New Roman", font_sz, color_hex="000000")
                    if is_app_a:
                        # Also shrink math runs (m:r) inside Phụ lục A tables so rows stay compact
                        sz_val = str(int(round(font_sz * 2)))
                        for mr in cp._p.findall(f".//{qn('m:r')}"):
                            wrPr = mr.find(qn("w:rPr"))
                            if wrPr is None:
                                wrPr = OxmlElement("w:rPr")
                                mr.insert(0, wrPr)
                            for t in ("w:sz", "w:szCs"):
                                el = wrPr.find(qn(t))
                                if el is None:
                                    el = OxmlElement(t)
                                    wrPr.append(el)
                                el.set(qn("w:val"), sz_val)

    # ==========================================================================
    # BUILD COVER PAGE + SECTION BREAK + TOC, THEN MOVE TO TOP OF DOCUMENT
    # ==========================================================================
    cover_elements = []

    def add_cover_p(text, size_pt, bold=False, italic=False, color="000000", sb=0, sa=4):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(sb)
        p.paragraph_format.space_after = Pt(sa)
        p.paragraph_format.line_spacing = 1.25
        r = p.add_run(text)
        set_run_font(r, "Times New Roman", size_pt, bold=bold, italic=italic, color_hex=color)
        cover_elements.append(p._p)
        return p

    add_cover_p("ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH", 13, bold=True, sb=6, sa=3)
    add_cover_p("TRƯỜNG ĐẠI HỌC BÁCH KHOA", 13, bold=True, sb=0, sa=3)
    add_cover_p("KHOA KỸ THUẬT HÓA HỌC", 13, bold=True, sb=0, sa=3)
    add_cover_p("BỘ MÔN QUÁ TRÌNH VÀ THIẾT BỊ", 13, bold=True, sb=0, sa=22)

    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.first_line_indent = Cm(0)
    p_logo.paragraph_format.space_before = Pt(4)
    p_logo.paragraph_format.space_after = Pt(22)
    p_logo.add_run().add_picture(BK_LOGO, width=Cm(3.5))
    cover_elements.append(p_logo._p)

    add_cover_p("BÁO CÁO BÀI TẬP EXTRA", 16, bold=True, sb=4, sa=5)
    add_cover_p("TRUYỀN KHỐI", 16, bold=True, sb=0, sa=5)
    add_cover_p("(CH2051)", 14, bold=True, sb=0, sa=8)
    add_cover_p("Đề tài: Thiết kế tháp hấp thu Methanol bằng nước", 13, bold=True, sb=0, sa=22)

    add_cover_p("Lớp A01 - HK261", 12, bold=True, sb=0, sa=4)
    add_cover_p("Nhóm 9 - GVHD: PGS.TS. Trần Tấn Việt", 12, bold=True, sb=0, sa=20)

    # Centered 3-column member table (plain white, thin black borders)
    members = [
        ("1", "Dương Trung Tín", "2413499"),
        ("2", "Trần Trí Khôi Nguyên", "2412382"),
        ("3", "Phạm Đình Khiêm", "2411574"),
        ("4", "Nguyễn Minh Nhân", "2412420"),
        ("5", "Trịnh Quốc Thái", "2413137"),
    ]
    mem_tbl = doc.add_table(rows=len(members) + 1, cols=3)
    mem_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    mem_tbl.autofit = False
    set_table_borders(mem_tbl, sz=4, color="000000", inside=True)
    m_widths = [Cm(2.2), Cm(7.2), Cm(3.8)]
    tblGrid_m = mem_tbl._tbl.find(qn("w:tblGrid"))
    if tblGrid_m is not None:
        for gc, w_cm in zip(tblGrid_m.findall(qn("w:gridCol")), m_widths):
            gc.set(qn("w:w"), str(int(round(w_cm.cm * 567))))

    headers = ["STT", "Họ và tên", "MSSV"]
    for ci, htxt in enumerate(headers):
        cell = mem_tbl.rows[0].cells[ci]
        cell.width = m_widths[ci]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_margins(cell, top=95, bottom=95, left=80, right=80)
        cp = cell.paragraphs[0]
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.first_line_indent = Cm(0)
        cp.paragraph_format.space_before = Pt(0)
        cp.paragraph_format.space_after = Pt(0)
        set_run_font(cp.add_run(htxt), "Times New Roman", 12, bold=True)
    for ri, row_vals in enumerate(members, start=1):
        for ci, val in enumerate(row_vals):
            cell = mem_tbl.rows[ri].cells[ci]
            cell.width = m_widths[ci]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=80, bottom=80, left=80, right=80)
            cp = cell.paragraphs[0]
            cp.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 1 else WD_ALIGN_PARAGRAPH.CENTER
            cp.paragraph_format.first_line_indent = Cm(0)
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            set_run_font(cp.add_run(val), "Times New Roman", 12, bold=(ci == 0))
    cover_elements.append(mem_tbl._tbl)

    add_cover_p("Thành phố Hồ Chí Minh, tháng 12 năm 2026", 12, bold=False, italic=True, sb=42, sa=0)

    # Section break paragraph ending Cover Section (with #000080 double page border)
    p_sect = doc.add_paragraph()
    p_sect.paragraph_format.space_before = Pt(0)
    p_sect.paragraph_format.space_after = Pt(0)
    sect_xml = parse_xml(
        f'<w:sectPr {nsdecls("w")}>'
        f'  <w:type w:val="nextPage"/>'
        f'  <w:pgSz w:w="11906" w:h="16838"/>'
        f'  <w:pgMar w:top="1400" w:right="1400" w:bottom="1100" w:left="1400" w:header="567" w:footer="567" w:gutter="0"/>'
        f'  <w:pgBorders w:offsetFrom="page">'
        f'    <w:top w:val="double" w:sz="12" w:space="24" w:color="000080"/>'
        f'    <w:left w:val="double" w:sz="12" w:space="24" w:color="000080"/>'
        f'    <w:bottom w:val="double" w:sz="12" w:space="24" w:color="000080"/>'
        f'    <w:right w:val="double" w:sz="12" w:space="24" w:color="000080"/>'
        f'  </w:pgBorders>'
        f'</w:sectPr>'
    )
    p_sect._p.get_or_add_pPr().append(sect_xml)
    cover_elements.append(p_sect._p)

    # MỤC LỤC title + native TOC field (Level 1-2) + page break (starts on Trang 1)
    p_toc_title = doc.add_paragraph()
    p_toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc_title.paragraph_format.space_before = Pt(4)
    p_toc_title.paragraph_format.space_after = Pt(12)
    p_toc_title.paragraph_format.keep_with_next = True
    set_run_font(p_toc_title.add_run("MỤC LỤC"), "Times New Roman", 16, bold=True, color_hex="000000")
    cover_elements.append(p_toc_title._p)

    p_toc_field = doc.add_paragraph()
    p_toc_field.paragraph_format.space_before = Pt(0)
    p_toc_field.paragraph_format.space_after = Pt(6)
    add_field(p_toc_field, 'TOC \\o "1-2" \\h \\z \\u', "Times New Roman", 11.5)
    cover_elements.append(p_toc_field._p)

    p_toc_brk = doc.add_paragraph()
    p_toc_brk.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
    cover_elements.append(p_toc_brk._p)

    # Move cover + TOC elements to the very beginning of body
    for el in cover_elements:
        body_el.remove(el)
    for idx, el in enumerate(cover_elements):
        body_el.insert(idx, el)

    doc.save(OUT_DOCX)
    print(f"Saved final DOCX -> {OUT_DOCX}")

    # ==========================================================================
    # AUTOMATED XML AUDIT
    # ==========================================================================
    audit_doc = Document(OUT_DOCX)
    root = audit_doc.element.body
    omath_count = len(root.findall(f".//{qn('m:oMath')}"))
    omath_para_count = len(root.findall(f".//{qn('m:oMathPara')}"))
    drawing_count = len(root.findall(f".//{qn('w:drawing')}"))
    raw_hits = []
    slide_hits = []
    for t_el in root.findall(f".//{qn('w:t')}"):
        txt = t_el.text or ""
        if any(pat in txt for pat in ["$", "\\frac", "\\text", "\\int", "\\begin{", "\\end{", "\\cdot", "\\times", "\\Longrightarrow"]):
            raw_hits.append(txt[:100])
        if any(pat in txt.lower() for pat in ["slide", "bài giảng", "trần tấn việt", "minh chứng"]):
            slide_hits.append(txt[:100])
    print(f"XML Audit: m:oMath={omath_count}, m:oMathPara={omath_para_count}, drawings={drawing_count}, raw_latex_hits={len(raw_hits)}, slide_hits={len(slide_hits)}")
    for h in raw_hits[:10]:
        print("  RAW:", h)


if __name__ == "__main__":
    extract_bk_logo()
    preprocess_markdown()
    convert_with_pandoc()
    build_final_docx()
