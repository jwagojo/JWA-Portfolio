from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


OUTPUT = "/Users/wesleyagojo/Documents/CS/Projects/Portfolio/JWA-Portfolio/generated_docs/Tristan_Sou_Resume.docx"


def set_cell_text(cell, text, *, bold=False, italic=False, size=9.2, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.alignment = align
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")


def set_table_no_borders(table):
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "nil")


def set_table_width(table, width_inches):
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:type"), "dxa")
    tbl_w.set(qn("w:w"), str(int(width_inches * 1440)))


def set_cell_width(cell, width_inches):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:type"), "dxa")
    tc_w.set(qn("w:w"), str(int(width_inches * 1440)))


def set_paragraph_bottom_border(paragraph):
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = p_pr.find(qn("w:pBdr"))
    if p_bdr is None:
        p_bdr = OxmlElement("w:pBdr")
        p_pr.append(p_bdr)
    bottom = p_bdr.find(qn("w:bottom"))
    if bottom is None:
        bottom = OxmlElement("w:bottom")
        p_bdr.append(bottom)
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "000000")


def add_hyperlink(paragraph, text, url, *, bold=False, size=8.8):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    run_el = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    r_style = OxmlElement("w:rStyle")
    r_style.set(qn("w:val"), "Hyperlink")
    r_pr.append(r_style)
    if bold:
        r_pr.append(OxmlElement("w:b"))
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "000000")
    r_pr.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "none")
    r_pr.append(underline)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    r_pr.append(sz)
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Arial")
    fonts.set(qn("w:hAnsi"), "Arial")
    r_pr.append(fonts)
    run_el.append(r_pr)
    text_el = OxmlElement("w:t")
    text_el.text = text
    run_el.append(text_el)
    hyperlink.append(run_el)
    paragraph._p.append(hyperlink)


def add_plain_run(paragraph, text, *, bold=False, italic=False, size=8.8):
    run = paragraph.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    return run


def add_section(doc, title):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(4)
    paragraph.paragraph_format.space_after = Pt(4)
    set_paragraph_bottom_border(paragraph)
    run = add_plain_run(paragraph, title.upper(), bold=True, size=10.8)
    run.font.small_caps = True


def add_entry(doc, left_top, right_top="", left_bottom="", right_bottom=""):
    table = doc.add_table(rows=2, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_no_borders(table)
    set_table_width(table, 7.2)
    for row in table.rows:
        row.cells[0].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        row.cells[1].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_width(row.cells[0], 5.0)
        set_cell_width(row.cells[1], 2.2)
    set_cell_text(table.cell(0, 0), left_top, bold=True, size=9.4)
    set_cell_text(table.cell(0, 1), right_top, size=9.2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    set_cell_text(table.cell(1, 0), left_bottom, italic=True, size=8.7)
    set_cell_text(table.cell(1, 1), right_bottom, italic=True, size=8.7, align=WD_ALIGN_PARAGRAPH.RIGHT)
    for row in table.rows:
        for cell in row.cells:
            tc_pr = cell._tc.get_or_add_tcPr()
            margins = OxmlElement("w:tcMar")
            for side in ("top", "left", "bottom", "right"):
                node = OxmlElement(f"w:{side}")
                node.set(qn("w:w"), "0")
                node.set(qn("w:type"), "dxa")
                margins.append(node)
            tc_pr.append(margins)
    return table


def add_project_heading(doc, name, detail="", date=""):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.left_indent = Inches(0.04)
    paragraph.paragraph_format.space_before = Pt(2)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.tab_stops.add_tab_stop(Inches(7.2), WD_ALIGN_PARAGRAPH.RIGHT)
    if name:
        add_plain_run(paragraph, name, bold=True, size=9.3)
    if name and detail:
        add_plain_run(paragraph, " | ", size=9.3)
    if detail:
        add_plain_run(paragraph, detail, italic=True, size=9.0)
    if date:
        add_plain_run(paragraph, "\t" + date, size=9.0)


def add_bullets(doc, items):
    for item in items:
        paragraph = doc.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.left_indent = Inches(0.22)
        paragraph.paragraph_format.first_line_indent = Inches(-0.12)
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(1)
        paragraph.paragraph_format.line_spacing = 0.9
        add_plain_run(paragraph, item, size=8.55)


def build():
    doc = Document()
    section = doc.sections[0]
    section.start_type = WD_SECTION.NEW_PAGE
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.42)
    section.bottom_margin = Inches(0.42)
    section.left_margin = Inches(0.55)
    section.right_margin = Inches(0.55)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(8.8)
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    bullet = styles["List Bullet"]
    bullet.font.name = "Arial"
    bullet.font.size = Pt(8.55)
    bullet._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    bullet._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(1)
    title.paragraph_format.line_spacing = 0.9
    add_plain_run(title, "Tristan Sou", bold=True, size=19)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.paragraph_format.space_before = Pt(0)
    contact.paragraph_format.space_after = Pt(7)
    add_hyperlink(contact, "978-999-8889", "tel:9789998889", bold=True, size=8.6)
    add_plain_run(contact, " | ", size=8.6)
    add_hyperlink(contact, "tristan_sou@student.uml.edu", "mailto:tristan_sou@student.uml.edu", bold=True, size=8.6)
    add_plain_run(contact, " | ", size=8.6)
    add_hyperlink(contact, "linkedin.com/in/tristansou", "https://www.linkedin.com/in/tristansou", bold=True, size=8.6)
    add_plain_run(contact, " | Dracut, MA", bold=True, size=8.6)

    add_section(doc, "Education")
    add_entry(
        doc,
        "University of Massachusetts Lowell",
        "Lowell, MA",
        "Bachelor of Science in Business Administration",
        "Anticipated May 2028",
    )
    add_project_heading(doc, "", "Concentration: Accounting", "3.84 GPA")
    add_bullets(
        doc,
        [
            "Awards: Chancellor's list, Dean's list, UML scholarship, Dean's scholarship",
            "Organizations: River Hawks Scholars Academy, UMass Lowell Men's Club Volleyball",
        ],
    )

    add_section(doc, "Academic Projects")
    add_project_heading(doc, "Managerial Accounting Analysis", "ACCT 2020 Acctng/Managerial")
    add_bullets(
        doc,
        [
            "Conducted data-driven financial analysis using Tableau dashboards, including revenue/expense evaluation, cost variance analysis, and contribution margins.",
            "Developed production and materials budgets, improving understanding of cost behavior and operational efficiency.",
            "Applied analytical reasoning to identify profitability drivers and support strategic decision-making.",
        ],
    )
    add_project_heading(doc, "Accounting Cycle Project", "HONORS READY-FINANCIAL ACCOUNTING", "Dec 2025")
    add_bullets(
        doc,
        [
            "Completed the comprehensive accounting cycle for a simulated corporate entity, recording complex day-to-day financial transactions.",
            "Posted journal entries to general ledger T-accounts, calculated trial balances, and prepared adjusting and closing entries at period end.",
            "Reconciled ending balances to ensure accuracy and compliance with core financial accounting principles.",
            "Prepared and formatted presentation-ready financial statements, including the Income Statement, Statement of Stockholders' Equity, and Balance Sheet.",
        ],
    )
    add_project_heading(doc, "Entrepreneurship Project - Healthy Campus Vending", "Intro Entrepreneurship & Bus", "Dec 2024")
    add_bullets(
        doc,
        [
            "Designed a scalable business model to improve student and faculty access to affordable, healthy snacks across campus facilities.",
            "Analyzed primary market demand, evaluated the competitor landscape, and projected initial startup costs and break-even points.",
            "Proposed operational features, including ID card swipe integration and data-driven product selection to maximize adoption.",
        ],
    )

    add_section(doc, "Certifications")
    add_project_heading(doc, "Bloomberg Finance Fundamentals (BFF) Certification", "Bloomberg for Education", "2026")
    add_bullets(
        doc,
        [
            "Completed training on financial markets, investment strategies, and economic fundamentals.",
            "Applied real-world data analysis using Bloomberg Terminal tools.",
            "Developed skills in financial research, risk analysis, and data-driven decision-making.",
        ],
    )

    add_section(doc, "Experience")
    add_entry(doc, "Gong Cha", "Lowell, MA", "Team Member", "Aug 2025 - Present")
    add_bullets(
        doc,
        [
            "Delivered consistent, high-quality customer service in a high-volume environment, ensuring positive guest experiences.",
            "Processed over 50 transactions per shift using POS systems with high accuracy and efficiency.",
            "Collaborated with team members to manage peak hours, resolve inquiries, and proactively maintain a clean workspace.",
        ],
    )
    add_entry(
        doc,
        "PROPEL University of Massachusetts Lowell",
        "Lowell, MA",
        "Research Intern, Biomanufacturing & Electromagnetics",
        "July 2023 - Aug 2023",
    )
    add_bullets(
        doc,
        [
            "Aided in literature reviews and data analysis to support ongoing biomanufacturing and electromagnetics research.",
            "Conducted computer-aided drafting (CAD) tasks and assisted in executing electrical and Radio Frequency (RF) hardware tests.",
            "Worked closely with researchers to build a foundational understanding of applied electrical engineering principles.",
            "Assisted with technical documentation and data entry, significantly strengthening attention to detail.",
        ],
    )

    add_section(doc, "Skills")
    skills = doc.add_paragraph()
    skills.paragraph_format.left_indent = Inches(0.04)
    skills.paragraph_format.space_before = Pt(0)
    skills.paragraph_format.space_after = Pt(0)
    add_plain_run(skills, "Accounting", bold=True, size=8.8)
    add_plain_run(skills, ": Journal Entries, Adjusting & Closing Entries, T-Accounts, Financial Statements", size=8.8)
    skills2 = doc.add_paragraph()
    skills2.paragraph_format.left_indent = Inches(0.04)
    skills2.paragraph_format.space_before = Pt(0)
    skills2.paragraph_format.space_after = Pt(0)
    add_plain_run(skills2, "Software", bold=True, size=8.8)
    add_plain_run(skills2, ": Microsoft Excel (formulas, basic data analysis), Word, PowerPoint, Tableau, Bloomberg Terminal", size=8.8)

    doc.core_properties.title = "Tristan Sou Resume"
    doc.core_properties.author = "Tristan Sou"
    doc.save(OUTPUT)


if __name__ == "__main__":
    build()
