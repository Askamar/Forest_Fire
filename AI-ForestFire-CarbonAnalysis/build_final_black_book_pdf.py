"""
Master Build Script for the B.Tech Black Book Project Report PDF
College: JSPM's Rajarshi Shahu College of Engineering, Tathawade, Pune-33
Department of Computer Science And Business Systems (2025-2026)
Project: AI-Based Forest Fire Detection System with Carbon Footprint Impact Analysis
"""

import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak, Flowable
from reportlab.pdfgen import canvas

from report_styles import get_report_styles, PRINTABLE_WIDTH
from report_sections_front import build_front_matter
from report_sections_ch1_to_ch3 import build_chapters_1_to_3
from report_sections_ch4_to_ch7 import build_chapters_4_to_7

# A4: 595.27 x 841.89 points
# Left: 37 mm = 104.88 pt
# Right: 23.4 mm = 66.33 pt
# Top: 23.4 mm = 66.33 pt
# Bottom: 32 mm = 90.71 pt
MARGIN_LEFT = 37 * 2.83465
MARGIN_RIGHT = 23.4 * 2.83465
MARGIN_TOP = 23.4 * 2.83465
MARGIN_BOTTOM = 32 * 2.83465

class Chapter1Marker(Flowable):
    """Marker flowable placed right before Chapter 1 to record its start page."""
    def __init__(self):
        super().__init__()
        self.width = 0
        self.height = 0

    def draw(self):
        self.canv.chapter1_start_page = self.canv._pageNumber

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas that automatically tracks total pages, inserts:
    - Running footer: 'RSCOE, Department of Computer Science And Business Systems 2025-26'
    - Page numbers: small Roman numerals (i, ii, iii...) for front matter,
                    Arabic numerals (1, 2, 3...) starting from Chapter 1.
    """
    chapter1_page = 9 # fallback default

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []
        self.chapter1_start_page = None

    def showPage(self):
        if self.chapter1_start_page is not None:
            NumberedCanvas.chapter1_page = self.chapter1_start_page
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, total_pages):
        page_num = self._pageNumber
        # Page 1 is Cover Page (P1), Page 2 is Certificate (P2).
        # Rule 3: Footer on all pages except Cover and Certificate.
        if page_num <= 2:
            return

        self.saveState()
        self.setFont("Times-Roman", 10)

        # Running Footer (Rule 3: 10 pt, Times Roman, Center justified)
        footer_text = "RSCOE, Department of Computer Science And Business Systems 2025-26"
        self.drawCentredString(595.27 / 2.0, 36, footer_text)

        # Page numbering (Rule 12 & 18): Centrally below the footer
        # Front matter pages (Ack, Abstract, TOC, Lists): small Roman (i, ii, iii...)
        # Chapter pages (Chapter 1 onwards): Arabic (1, 2, 3...)
        ch1_p = NumberedCanvas.chapter1_page
        if page_num < ch1_p:
            roman_numerals = ["", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"]
            idx = page_num - 2 # Page 3 is 'i', Page 4 is 'ii', etc.
            rom_str = roman_numerals[idx] if 0 < idx < len(roman_numerals) else str(page_num)
            self.drawCentredString(595.27 / 2.0, 20, rom_str)
        else:
            arabic_num = page_num - ch1_p + 1
            self.drawCentredString(595.27 / 2.0, 20, str(arabic_num))

        self.restoreState()

def build_pdf(output_filename="B_Tech_Project_Work_III_Black_Book_Report.pdf"):
    print("=" * 70)
    print("Compiling B.Tech Black Book Project Report PDF...")
    print("=" * 70)

    assets_dir = os.path.abspath("report_assets")
    styles = get_report_styles()

    doc = SimpleDocTemplate(
        output_filename,
        pagesize=A4,
        leftMargin=MARGIN_LEFT,
        rightMargin=MARGIN_RIGHT,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM
    )

    story = []

    # 1. Front Matter (Cover, Certificate, Ack, Abstract, TOC, Lists)
    print("Building Front Matter (P-1, P-2, Ack, Abstract, P-3 TOC, Lists)...")
    story.extend(build_front_matter(styles, assets_dir))

    # Marker before Chapter 1
    story.append(Chapter1Marker())

    # 2. Chapters 1 to 3
    print("Building Chapter 01 (Introduction), Chapter 02 (Literature Survey), Chapter 03 (System Analysis)...")
    story.extend(build_chapters_1_to_3(styles, assets_dir))

    # 3. Chapters 4 to 7, Appendices, References
    print("Building Chapter 04 (Design), Chapter 05 (Implementation), Chapter 06 (Testing), Chapter 07 (Conclusion), Appendices, References...")
    story.extend(build_chapters_4_to_7(styles, assets_dir))

    print(f"Total Flowables generated: {len(story)}")
    print("Rendering PDF document with NumberedCanvas...")
    doc.build(story, canvasmaker=NumberedCanvas)

    file_size_mb = os.path.getsize(output_filename) / (1024 * 1024)
    print("=" * 70)
    print(f"SUCCESS: Report PDF successfully generated!")
    print(f"File Path: {os.path.abspath(output_filename)}")
    print(f"File Size: {file_size_mb:.2f} MB")
    print("=" * 70)

if __name__ == '__main__':
    out_name = sys.argv[1] if len(sys.argv) > 1 else "B_Tech_Project_Work_III_Black_Book_Report.pdf"
    build_pdf(out_name)
