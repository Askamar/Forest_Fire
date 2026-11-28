"""
Master PDF Generator for B.Tech Project Work - III Report (Black Book)
Project: AI-Based Forest Fire Detection System with Carbon Footprint Impact Analysis
Authors: Amar Khatal, Sujal Bhosale, Gaurav Gavhane, Vedashri Giri
Guide: Prof. Kavita M. Patil
College: JSPM's Rajarshi Shahu College of Engineering, Tathawade, Pune-33
Department: Department of Computer Science And Business Systems
Academic Year: 2025-2026
"""

import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image,
    KeepTogether, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

# Dimensions in points
# A4: 595.27 x 841.89 points
# Left: 37 mm = 104.88 pt
# Right: 23.4 mm = 66.33 pt
# Top: 23.4 mm = 66.33 pt
# Bottom: 32 mm = 90.71 pt

MARGIN_LEFT = 37 * 2.83465
MARGIN_RIGHT = 23.4 * 2.83465
MARGIN_TOP = 23.4 * 2.83465
MARGIN_BOTTOM = 32 * 2.83465
PRINTABLE_WIDTH = 595.27 - MARGIN_LEFT - MARGIN_RIGHT # ~424 pt

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas that automatically tracks total pages, inserts:
    - Running footer: 'RSCOE, Department of Computer Science And Business Systems 2025-26'
    - Page numbers: small Roman numerals (i, ii, iii...) for front matter,
                    Arabic numerals (1, 2, 3...) starting from Chapter 1.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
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
        # Page 1 is Cover Page (P1), Page 2 is Title/Front Page, Page 3 is Certificate (P2).
        # We suppress headers/footers on Cover Page (page 1) and Certificate (page 2/3).
        if page_num <= 2:
            return

        self.saveState()
        self.setFont("Times-Roman", 10)

        # Running Footer (Rule 3: 10 pt, Times Roman, Center justified)
        footer_text = "RSCOE, Department of Computer Science And Business Systems 2025-26"
        self.drawCentredString(595.27 / 2.0, 38, footer_text)

        # Page numbering (Rule 12 & 18): Centrally below the footer
        # Front matter pages (Certificate, Ack, Abstract, TOC, Lists): small Roman (i, ii, iii...)
        # Chapter pages (Chapter 1 onwards): Arabic (1, 2, 3...)
        # We start Arabic numbering at page 9 (Chapter 1)
        if page_num < 9:
            roman_numerals = ["", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii"]
            rom_str = roman_numerals[page_num - 2] if (page_num - 2) < len(roman_numerals) else str(page_num)
            self.drawCentredString(595.27 / 2.0, 22, rom_str)
        else:
            arabic_num = page_num - 8
            self.drawCentredString(595.27 / 2.0, 22, str(arabic_num))

        self.restoreState()

print("NumberedCanvas initialized successfully.")
