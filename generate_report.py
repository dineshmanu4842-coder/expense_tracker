from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# -------- CONFIG --------
PROJECT_TITLE = "EXPENSE TRACKER"
STUDENT_NAME = "Dinesh Kumar"
ROLL_NO = "BU2023UGBCA077"
DEGREE = "BACHELOR OF COMPUTER APPLICATIONS"
BRANCH = "COMPUTER APPLICATIONS"
UNIVERSITY = "Bahra University"
CAMPUS = "Shimla Hills, Solan"
PINCODE = "Himachal Pradesh - 173234"
MONTH_YEAR = "DECEMBER 2025"
SUPERVISOR = "Priyanka Sharma"
HOD = "Priyanka Sharma"
DEAN = "Dr Abhineet Anand"

# -------- STYLE HELPERS --------
def set_style(doc):
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    style.font.size = Pt(12)

def add_center(doc, text, size=14, bold=False, italic=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    return p

def add_left(doc, text, size=12, bold=False, italic=False, spacing=1.5, justify=True):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.line_spacing = spacing
    if justify:
        p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    return p

def add_break(doc):
    doc.add_page_break()

def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
    for row in rows:
        row_cells = table.add_row().cells
        for j, val in enumerate(row):
            row_cells[j].text = str(val)
    return table

def add_page_numbers(doc):
    section = doc.sections[0]
    footer = section.footer
    paragraph = footer.paragraphs[0]
    run = paragraph.add_run()
    fldChar = OxmlElement('w:fldChar')
    fldChar.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.text = "PAGE"
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar)
    run._r.append(instrText)
    run._r.append(fldChar2)
    paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# -------- REPORT BUILD --------
def build_report():
    doc = Document()
    set_style(doc)

    # Cover Page
    add_center(doc, UNIVERSITY, size=18, bold=True)
    add_center(doc, CAMPUS, size=14)
    add_center(doc, PINCODE, size=12)
    add_break(doc)

    # Title Page
    add_center(doc, PROJECT_TITLE, size=18, bold=True)
    add_center(doc, "A MINI PROJECT REPORT", size=14, bold=True)
    add_center(doc, "Submitted by", size=14)
    add_center(doc, f"{STUDENT_NAME} (Roll No: {ROLL_NO})", size=16, bold=True)
    add_center(doc, "in partial fulfillment for the award of the degree of", size=14, italic=True)
    add_center(doc, DEGREE, size=16, bold=True)
    add_center(doc, "in", size=14)
    add_center(doc, BRANCH, size=14, bold=True)
    add_center(doc, UNIVERSITY, size=12)
    add_center(doc, CAMPUS, size=12)
    add_center(doc, PINCODE, size=12)
    add_center(doc, MONTH_YEAR, size=14)
    add_break(doc)

    # Bonafide Certificate
    add_left(doc, "BONAFIDE CERTIFICATE", size=16, bold=True, justify=False)
    cert = (
        f'Certified that this project report "{PROJECT_TITLE}" is the bonafide work of "{STUDENT_NAME}" '
        "who carried out the project work under my supervision.\n\n"
        "Certified further that to the best of my knowledge the work reported herein does not form part of any other thesis "
        "or dissertation on the basis of which a degree or award was conferred on an earlier occasion on this or any other candidate."
    )
    add_left(doc, cert, size=14, spacing=2.0)
    add_table(doc, ["SUPERVISOR", "HEAD OF THE DEPARTMENT"], [
        [SUPERVISOR, HOD],
        ["Assistant Professor", "Head of Department"],
        ["Department of Computer Applications", "Department of Computer Applications"]
    ])
    add_left(doc, f"Dean, CSE – {DEAN}", size=14)
    add_left(doc, "Submitted for Semester Mini-Project viva-voce examination held on ___________", size=14)
    add_left(doc, "INTERNAL EXAMINER                               EXTERNAL EXAMINER", size=14)
    add_break(doc)

    # Abstract
    add_left(doc, "ABSTRACT", size=16, bold=True, justify=False)
    add_left(doc,
        "Introduction: Expense management is a critical aspect of personal finance. "
        "In today's fast-paced world, individuals often struggle to keep track of their daily spending. "
        "This project aims to provide a simple yet effective solution for recording and analyzing expenses "
        "using Python and PyQt5. The system is designed to be lightweight, offline, and user-friendly.",
        size=12, spacing=1.5)
    add_left(doc,
        "Existing Solutions: Many existing applications are either too complex or require constant internet connectivity. "
        "They often include unnecessary features that confuse non-technical users. Manual methods such as notebooks or spreadsheets "
        "are prone to errors, lack automation, and do not provide instant insights. These drawbacks highlight the need for a tailored solution.",
        size=12, spacing=1.5)
    add_left(doc,
        "Proposed Solution: The Expense Tracker application offers a desktop-based interface with clear modules for adding, viewing, "
        "and exporting expenses. It integrates SQLite for persistent storage, supports CSV export for reporting, and includes features "
        "like budget alerts and dark mode for better usability. This solution ensures accuracy, simplicity, and efficiency in managing expenses.",
        size=12, spacing=1.5)
    add_break(doc)

    # Chapters
    add_left(doc, "CHAPTER 1 INTRODUCTION", size=16, bold=True, justify=False)
    add_left(doc,
        "This chapter introduces the importance of expense management in everyday life. "
        "It explains the motivation behind developing a dedicated application for tracking expenses. "
        "The objectives of the project include simplifying expense entry, providing categorized views, "
        "and generating reports that help users make informed financial decisions.",
        size=12, spacing=1.5)
    add_break(doc)

    add_left(doc, "CHAPTER 2 PROBLEM FORMULATION", size=16, bold=True, justify=False)
    add_left(doc,
        "This chapter discusses the limitations of manual expense tracking and existing mobile applications. "
        "Manual methods are time-consuming and error-prone, while mobile apps often demand internet access and contain distracting advertisements. "
        "The problem is formulated as the need for a minimal, offline, and customizable solution that balances simplicity with functionality.",
        size=12, spacing=1.5)
    add_break(doc)

    add_left(doc, "CHAPTER 3 PROPOSED SOLUTION / METHODOLOGY", size=16, bold=True, justify=False)
    add_left(doc,
        "This chapter details the architecture of the Expense Tracker application. "
        "The frontend is built using PyQt5, offering a clean GUI with modules for adding, viewing, and deleting expenses. "
        "The backend uses SQLite for data persistence, ensuring that records are stored locally and securely. "
        "Additional features include CSV export, budget alerts, and dark mode. "
        "The methodology emphasizes modular design, error handling, and user experience.",
        size=12, spacing=1.5)
    add_break(doc)

    add_left(doc, "CHAPTER 4 RESULTS", size=16, bold=True, justify=False)
    add_left(doc,
    "This chapter presents the results of implementing the Expense Tracker application. "
    "Screenshots of the Add Expense window, View Expenses table, and Summary charts are included to demonstrate functionality. "
    "The application successfully records expenses, categorizes them, and generates CSV reports. "
    "Testing confirmed that the system handles invalid inputs gracefully and provides accurate budget alerts.",
    size=12, spacing=1.5)
           # Add page numbers
    add_page_numbers(doc)

    # Save file
    out_path = r"C:\Users\DELLDN\OneDrive\Desktop\ExpenseTracker_Report.docx"
    doc.save(out_path)
    print("Report generated successfully at:", out_path)

    # Auto-open the file after saving
    import os
    os.startfile(out_path)

# -------- MAIN --------
if __name__ == "__main__":
    build_report()
    