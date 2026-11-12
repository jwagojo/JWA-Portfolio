from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


OUTPUT = "/Users/wesleyagojo/Documents/CS/Projects/Portfolio/JWA-Portfolio/generated_docs/Tristan_Sou_Resume_Editable_LaTeX_Style.docx"
BODY_FONT = "Times New Roman"
ICON_FONT = "Times New Roman"


def set_font(run, *, name=BODY_FONT, size=10.5, bold=False, italic=False, small_caps=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.small_caps = small_caps
    if run._element.rPr is None:
        run._element.get_or_add_rPr()
    run._element.rPr.rFonts.set(qn("w:ascii"), name)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), name)
    run._element.rPr.rFonts.set(qn("w:cs"), name)


def add_run(paragraph, text, **kwargs):
    run = paragraph.add_run(text)
    set_font(run, **kwargs)
    return run


def paragraph(doc, *, left=0, before=0, after=0, line=11.7, align=WD_ALIGN_PARAGRAPH.LEFT):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.left_indent = Inches(left)
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = Pt(line)
    return p


def set_bottom_border(p, size=6):
    p_pr = p._p.get_or_add_pPr()
    p_bdr = p_pr.find(qn("w:pBdr"))
    if p_bdr is None:
        p_bdr = OxmlElement("w:pBdr")
        p_pr.append(p_bdr)
    bottom = p_bdr.find(qn("w:bottom"))
    if bottom is None:
        bottom = OxmlElement("w:bottom")
        p_bdr.append(bottom)
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "000000")


def add_link(paragraph, text, url, *, size=10.3, bold=True):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    r = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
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
    fonts.set(qn("w:ascii"), BODY_FONT)
    fonts.set(qn("w:hAnsi"), BODY_FONT)
    fonts.set(qn("w:cs"), BODY_FONT)
    r_pr.append(fonts)
    r.append(r_pr)
    text_node = OxmlElement("w:t")
    text_node.text = text
    r.append(text_node)
    hyperlink.append(r)
    paragraph._p.append(hyperlink)


def add_section(doc, title, before=8, after=5):
    p = paragraph(doc, before=before, after=after, line=13.5)
    set_bottom_border(p)
    add_run(p, title, size=14.2, small_caps=True)


def add_twocol(paragraph, left_parts, right_parts=None, tab=7.72):
    paragraph.paragraph_format.tab_stops.add_tab_stop(Inches(tab), WD_TAB_ALIGNMENT.RIGHT)
    for text, opts in left_parts:
        add_run(paragraph, text, **opts)
    if right_parts:
        add_run(paragraph, "\t", size=1)
        for text, opts in right_parts:
            add_run(paragraph, text, **opts)


def add_entry(doc, title, location, subtitle, date):
    p = paragraph(doc, left=0.15, after=0, line=13.0)
    add_twocol(
        p,
        [(title, {"size": 11.5, "bold": True})],
        [(location, {"size": 11.0})],
    )
    p = paragraph(doc, left=0.15, after=0, line=12.9)
    add_twocol(
        p,
        [(subtitle, {"size": 10.6, "italic": True})],
        [(date, {"size": 10.6, "italic": True})],
    )


def add_project(doc, title, detail="", date="", before=2):
    p = paragraph(doc, left=0.15, before=before, after=0, line=13.1)
    left = [(title, {"size": 11.1, "bold": True})]
    if detail:
        left.append((" | ", {"size": 10.8}))
        left.append((detail, {"size": 10.8, "italic": True}))
    right = [(date, {"size": 10.6})] if date else None
    add_twocol(p, left, right)


def add_bullets(doc, items):
    for item in items:
        p = paragraph(doc, left=0.48, after=0, line=13.0)
        p.paragraph_format.first_line_indent = Inches(-0.18)
        add_run(p, "•", size=9.7)
        add_run(p, "  " + item, size=10.55)


def add_contact_icon(p, symbol):
    add_run(p, symbol, name=ICON_FONT, size=11.3, bold=True)
    add_run(p, " ", size=10.2)


def build():
    doc = Document()
    section = doc.sections[0]
    section.start_type = WD_SECTION.NEW_PAGE
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.20)
    section.bottom_margin = Inches(0.25)
    section.left_margin = Inches(0.35)
    section.right_margin = Inches(0.35)
    section.header_distance = Inches(0)
    section.footer_distance = Inches(0)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(10.5)
    normal._element.rPr.rFonts.set(qn("w:ascii"), BODY_FONT)
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), BODY_FONT)

    title = paragraph(doc, after=0, line=27, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(title, "Tristan Sou", size=27.5, bold=True)

    contact = paragraph(doc, after=13, line=13, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_contact_icon(contact, "☎")
    add_link(contact, "978-999-8889", "tel:9789998889")
    add_run(contact, " | ", size=10.3)
    add_contact_icon(contact, "✉")
    add_link(contact, "tristan_sou@student.uml.edu", "mailto:tristan_sou@student.uml.edu")
    add_run(contact, " | ", size=10.3)
    add_run(contact, "in", size=10.8, bold=True)
    add_run(contact, " ", size=10.3)
    add_link(contact, "linkedin.com/in/tristansou", "https://www.linkedin.com/in/tristansou")
    add_run(contact, " | ", size=10.3)
    add_contact_icon(contact, "●")
    add_run(contact, "Dracut, MA", size=10.3, bold=True)

    add_section(doc, "Education", before=0, after=6)
    add_entry(
        doc,
        "University of Massachusetts Lowell",
        "Lowell, MA",
        "Bachelor of Science in Business Administration",
        "Anticipated May 2028",
    )
    p = paragraph(doc, left=0.15, after=0, line=12.9)
    add_twocol(
        p,
        [("Concentration: Accounting", {"size": 10.6, "italic": True})],
        [("3.84 GPA", {"size": 10.6})],
    )
    add_bullets(
        doc,
        [
            "Awards: Chancellor's list, Dean's list, UML scholarship, Dean's scholarship",
            "Organizations: River Hawks Scholars Academy, UMass Lowell Men's Club Volleyball",
        ],
    )

    add_section(doc, "Academic Projects", before=9, after=6)
    add_project(doc, "Managerial Accounting Analysis", "ACCT 2020 Acctng/Managerial", before=0)
    add_bullets(
        doc,
        [
            "Conducted data-driven financial analysis using Tableau dashboards, including revenue/expense evaluation, cost variance analysis, and contribution margins.",
            "Developed production and materials budgets, improving understanding of cost behavior and operational efficiency.",
            "Applied analytical reasoning to identify profitability drivers and support strategic decision-making.",
        ],
    )
    add_project(doc, "Accounting Cycle Project", "HONORS READY-FINANCIAL ACCOUNTING", "Dec 2025")
    add_bullets(
        doc,
        [
            "Completed the comprehensive accounting cycle for a simulated corporate entity, recording complex day-to-day financial transactions.",
            "Posted journal entries to general ledger T-accounts, calculated trial balances, and prepared adjusting and closing entries at period end.",
            "Reconciled ending balances to ensure accuracy and compliance with core financial accounting principles.",
            "Prepared and formatted presentation-ready financial statements, including the Income Statement, Statement of Stockholders' Equity, and Balance Sheet.",
        ],
    )
    add_project(doc, "Entrepreneurship Project - Healthy Campus Vending", "Intro Entrepreneurship & Bus", "Dec 2024")
    add_bullets(
        doc,
        [
            "Designed a scalable business model to improve student and faculty access to affordable, healthy snacks across campus facilities.",
            "Analyzed primary market demand, evaluated the competitor landscape, and projected initial startup costs and break-even points.",
            "Proposed operational features, including ID card swipe integration and data-driven product selection to maximize adoption.",
        ],
    )

    add_section(doc, "Certifications", before=11, after=6)
    add_project(doc, "Bloomberg Finance Fundamentals (BFF) Certification", "Bloomberg for Education", "2026", before=0)
    add_bullets(
        doc,
        [
            "Completed training on financial markets, investment strategies, and economic fundamentals.",
            "Applied real-world data analysis using Bloomberg Terminal tools.",
            "Developed skills in financial research, risk analysis, and data-driven decision-making.",
        ],
    )

    add_section(doc, "Experience", before=10, after=6)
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

    add_section(doc, "Skills", before=10, after=6)
    p = paragraph(doc, left=0.15, after=0, line=13.0)
    add_run(p, "Accounting", size=10.5, bold=True)
    add_run(p, ": Journal Entries, Adjusting & Closing Entries, T-Accounts, Financial Statements", size=10.5)
    p = paragraph(doc, left=0.15, after=0, line=13.0)
    add_run(p, "Software", size=10.5, bold=True)
    add_run(p, ": Microsoft Excel (formulas, basic data analysis), Word, PowerPoint, Tableau, Bloomberg Terminal", size=10.5)

    doc.core_properties.title = "Tristan Sou Resume Editable LaTeX Style"
    doc.core_properties.author = "Tristan Sou"
    doc.save(OUTPUT)


if __name__ == "__main__":
    build()
