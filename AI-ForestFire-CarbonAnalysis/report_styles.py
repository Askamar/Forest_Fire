"""
Standard Stylesheet for B.Tech Project Work - III Report (Black Book)
Strictly adheres to RSCOE & Savitribai Phule Pune University Guidelines:
- Font: Times New Roman
- Body: 12 pt, 1.5 line spacing (18 pt leading), justified, 5-space firstLineIndent (20 pt)
- Chapter Title: 14 pt bold, CAPITAL letters, center aligned
- Section Heading: 12 pt bold, CAPITAL letters, left aligned
- Section Subheading: 12 pt bold, Title Case, left aligned
- Section Sub-subheading: 11 pt bold italic, Title Case, left aligned
"""

import os
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Image, Table, TableStyle, KeepTogether

PRINTABLE_WIDTH = 424.0 # 595.27 - 104.88 (left 37mm) - 66.33 (right 23.4mm)

def get_report_styles():
    styles = getSampleStyleSheet()

    # ---------------------------------------------------------
    # Cover & Certificate Styles
    # ---------------------------------------------------------
    styles.add(ParagraphStyle(
        'Cover_Title',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=15,
        leading=20,
        alignment=1, # Center
        textColor=colors.HexColor('#0B2545'),
        spaceAfter=10
    ))

    styles.add(ParagraphStyle(
        'Cover_Sub',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Cover_Normal',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        leading=15,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Cover_Degree',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=15,
        leading=19,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Cover_Degree_Sub',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=13,
        leading=17,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Student_Name',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11,
        leading=15,
        alignment=0, # Left
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Student_Exam',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11,
        leading=15,
        alignment=2, # Right
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Guide_Name',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'College_Dept',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=13,
        leading=17,
        alignment=1,
        textColor=colors.HexColor('#7B1113') # College maroon
    ))

    styles.add(ParagraphStyle(
        'College_Name',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'College_Address',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11,
        leading=15,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'College_Affil',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10,
        leading=14,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Academic_Year',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Certificate_Heading',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=14,
        leading=18,
        alignment=1,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Body_Cert',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=12,
        leading=20,
        alignment=4, # Justified
        firstLineIndent=0,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Sig_Left',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        leading=15,
        alignment=0,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Sig_Right',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        leading=15,
        alignment=2,
        textColor=colors.black
    ))

    # ---------------------------------------------------------
    # Formal Report Chapter & Body Styles (Rules 3, 4, 6, 7, 8, 9, 10)
    # ---------------------------------------------------------
    styles.add(ParagraphStyle(
        'Chapter_Title',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=14,
        leading=18,
        alignment=1, # Center
        spaceBefore=10,
        spaceAfter=14,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Section_Heading',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=0, # Left
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'SubSection_Heading',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=0, # Left
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'SubSubSection_Heading',
        parent=styles['Normal'],
        fontName='Times-BoldItalic',
        fontSize=11,
        leading=15,
        alignment=0,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Body_Indent',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=12,
        leading=18, # 1.5 line spacing (12 pt * 1.5 = 18 pt leading)
        alignment=4, # Justified
        firstLineIndent=20, # 5-space indentation
        spaceAfter=6,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Body_NoIndent',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=12,
        leading=18,
        alignment=4, # Justified
        firstLineIndent=0,
        spaceAfter=6,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Bullet_Item',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=12,
        leading=17,
        alignment=4,
        leftIndent=24,
        firstLineIndent=-14,
        spaceAfter=4,
        textColor=colors.black
    ))

    # ---------------------------------------------------------
    # Illustrations & Tables Styles (Rules 11)
    # ---------------------------------------------------------
    styles.add(ParagraphStyle(
        'Figure_Title',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11,
        leading=15,
        alignment=1, # Center
        spaceBefore=5,
        spaceAfter=2,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Figure_Legend',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=10,
        leading=14,
        alignment=1, # Center
        spaceAfter=8,
        textColor=colors.HexColor('#333333')
    ))

    styles.add(ParagraphStyle(
        'Table_Caption',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11,
        leading=15,
        alignment=1, # Center
        spaceBefore=6,
        spaceAfter=4,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Table_Header',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=10,
        leading=13,
        alignment=1, # Center
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Table_Cell',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9.5,
        leading=13,
        alignment=0, # Left
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Table_Cell_Bold',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=9.5,
        leading=13,
        alignment=0,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Table_Cell_Center',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9.5,
        leading=13,
        alignment=1,
        textColor=colors.black
    ))

    # TOC Styles
    styles.add(ParagraphStyle(
        'TOC_Bold',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11,
        leading=15,
        alignment=0,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'TOC_Item',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=10.5,
        leading=14,
        alignment=0,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'TOC_Sub',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10,
        leading=14,
        alignment=0,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'TOC_SubSub',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9.5,
        leading=13,
        alignment=0,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'TOC_Page',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10,
        leading=14,
        alignment=2,
        textColor=colors.black
    ))

    # Code / Equation Styles
    styles.add(ParagraphStyle(
        'Equation_Box',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        leading=16,
        alignment=1,
        spaceBefore=6,
        spaceAfter=6,
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        'Code_Snippet',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8.5,
        leading=11.5,
        alignment=0,
        textColor=colors.HexColor('#1A252C')
    ))

    styles.add(ParagraphStyle(
        'Reference_Item',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10.5,
        leading=15,
        alignment=4,
        leftIndent=24,
        firstLineIndent=-24,
        spaceAfter=6,
        textColor=colors.black
    ))

    return styles

def create_figure(image_path, width, height, fig_num_title, legend_text, styles):
    """Helper to cleanly embed a figure with title and legend meeting college guidelines."""
    flowables = []
    if os.path.exists(image_path):
        flowables.append(Spacer(1, 6))
        flowables.append(Image(image_path, width=width, height=height))
        flowables.append(Spacer(1, 4))
        flowables.append(Paragraph(f"<b>Figure {fig_num_title}</b>", styles['Figure_Title']))
        flowables.append(Paragraph(legend_text, styles['Figure_Legend']))
        flowables.append(Spacer(1, 8))
    return KeepTogether(flowables)
