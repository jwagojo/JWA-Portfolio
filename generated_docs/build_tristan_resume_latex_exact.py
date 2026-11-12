from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


OUTPUT = "/Users/wesleyagojo/Documents/CS/Projects/Portfolio/JWA-Portfolio/generated_docs/Tristan_Sou_Resume_LaTeX_Exact.docx"
PAGE_IMAGE = "/Users/wesleyagojo/Documents/CS/Projects/Portfolio/JWA-Portfolio/generated_docs/latex_exact/resume_tristan_page-1.png"


def set_page_background(paragraph):
    p_pr = paragraph._p.get_or_add_pPr()
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:before"), "0")
    spacing.set(qn("w:after"), "0")
    p_pr.append(spacing)


def build():
    doc = Document()
    section = doc.sections[0]
    section.start_type = WD_SECTION.NEW_PAGE
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0)
    section.bottom_margin = Inches(0)
    section.left_margin = Inches(0)
    section.right_margin = Inches(0)
    section.header_distance = Inches(0)
    section.footer_distance = Inches(0)

    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(1)
    style._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    style._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1
    set_page_background(paragraph)
    run = paragraph.add_run()
    run.add_picture(PAGE_IMAGE, width=Inches(8.5), height=Inches(11))

    doc.core_properties.title = "Tristan Sou Resume LaTeX Exact"
    doc.core_properties.author = "Tristan Sou"
    doc.save(OUTPUT)


if __name__ == "__main__":
    build()
