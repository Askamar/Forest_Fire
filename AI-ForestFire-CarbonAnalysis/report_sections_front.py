"""
Front Matter for B.Tech Project Work - III Report (Black Book)
Contains: Cover Page (P1), Certificate (P2), Acknowledgement, Abstract,
Table of Contents (P3), List of Abbreviations, List of Figures, List of Tables.
"""

import os
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
from reportlab.lib import colors

PRINTABLE_WIDTH = 424.0

def build_front_matter(styles, assets_dir):
    story = []

    # -------------------------------------------------------------
    # 1. COVER PAGE / FRONT PAGE [Refer P-1]
    # -------------------------------------------------------------
    story.append(Spacer(1, 15))
    story.append(Paragraph("A PROJECT REPORT ON", styles['Cover_Sub']))
    story.append(Spacer(1, 12))
    story.append(Paragraph("AI-BASED FOREST FIRE DETECTION SYSTEM WITH CARBON FOOTPRINT IMPACT ANALYSIS", styles['Cover_Title']))
    story.append(Spacer(1, 14))

    story.append(Paragraph("SUBMITTED TO THE SAVITRIBAI PHULE PUNE UNIVERSITY, PUNE<br/>IN THE PARTIAL FULFILLMENT OF THE REQUIREMENTS<br/>FOR THE AWARD OF THE DEGREE", styles['Cover_Normal']))
    story.append(Spacer(1, 6))
    story.append(Paragraph("OF", styles['Cover_Normal']))
    story.append(Spacer(1, 6))
    story.append(Paragraph("BACHELOR OF TECHNOLOGY", styles['Cover_Degree']))
    story.append(Paragraph("(Computer Science And Business Systems)", styles['Cover_Degree_Sub']))
    story.append(Spacer(1, 12))

    story.append(Paragraph("SUBMITTED BY", styles['Cover_Normal']))
    story.append(Spacer(1, 6))

    # Students Table
    students_data = [
        [Paragraph("<b>AMAR KHATAL</b>", styles['Student_Name']), Paragraph("<b>Exam No: B210808</b>", styles['Student_Exam'])],
        [Paragraph("<b>SUJAL BHOSALE</b>", styles['Student_Name']), Paragraph("<b>Exam No: B210802</b>", styles['Student_Exam'])],
        [Paragraph("<b>GAURAV GAVHANE</b>", styles['Student_Name']), Paragraph("<b>Exam No: B210815</b>", styles['Student_Exam'])],
        [Paragraph("<b>VEDASHRI GIRI</b>", styles['Student_Name']), Paragraph("<b>Exam No: B210819</b>", styles['Student_Exam'])],
    ]
    t_students = Table(students_data, colWidths=[220, 180])
    t_students.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_students)
    story.append(Spacer(1, 10))

    story.append(Paragraph("Under The Guidance Of", styles['Cover_Normal']))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Prof. Kavita M. Patil</b>", styles['Guide_Name']))
    story.append(Spacer(1, 8))

    # RSCOE Logo
    logo_path = os.path.join(assets_dir, "rscoe_logo.png")
    if os.path.exists(logo_path):
        story.append(Image(logo_path, width=70, height=70))
        story.append(Spacer(1, 6))

    story.append(Paragraph("DEPARTMENT OF COMPUTER SCIENCE AND BUSINESS SYSTEMS", styles['College_Dept']))
    story.append(Spacer(1, 4))
    story.append(Paragraph("JSPM’s RAJARSHI SHAHU COLLEGE OF ENGINEERING", styles['College_Name']))
    story.append(Paragraph("TATHAWADE, PUNE 411033", styles['College_Address']))
    story.append(Paragraph("(An Autonomous Institute Affiliated to Savitribai Phule Pune University, Pune)", styles['College_Affil']))
    story.append(Spacer(1, 6))
    story.append(Paragraph("2025-2026", styles['Academic_Year']))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 2. CERTIFICATE FROM INSTITUTE [Refer P-2]
    # -------------------------------------------------------------
    story.append(Spacer(1, 5))
    if os.path.exists(logo_path):
        story.append(Image(logo_path, width=65, height=65))
        story.append(Spacer(1, 8))

    story.append(Paragraph("CERTIFICATE", styles['Certificate_Heading']))
    story.append(Spacer(1, 14))

    cert_text = (
        "This is to certify that the project report entitled "
        "<b>“AI-BASED FOREST FIRE DETECTION SYSTEM WITH CARBON FOOTPRINT IMPACT ANALYSIS”</b> "
        "submitted by <b>AMAR KHATAL</b> (Exam No: B210808), <b>SUJAL BHOSALE</b> (Exam No: B210802), "
        "<b>GAURAV GAVHANE</b> (Exam No: B210815), and <b>VEDASHRI GIRI</b> (Exam No: B210819) "
        "is a bonafide work carried out by them under the supervision of <b>Prof. Kavita M. Patil</b> "
        "and is approved for the partial fulfillment of the requirements of Savitribai Phule Pune University, "
        "Pune, for the award of the degree of <b>Bachelor of Technology (Computer Science And Business Systems)</b>."
    )
    story.append(Paragraph(cert_text, styles['Body_Cert']))
    story.append(Spacer(1, 45))

    # Signatories Table (2 rows x 2 cols)
    sig_data = [
        [
            Paragraph("<b>(Prof. Kavita M. Patil)</b><br/>Guide<br/>Computer Science & Business Systems", styles['Sig_Left']),
            Paragraph("<b>(Dr. K. P. Moholkar)</b><br/>Head of Department<br/>Computer Science & Business Systems", styles['Sig_Right'])
        ],
        [
            Paragraph("<br/><br/><b>Name & Signature</b><br/>External Examiner", styles['Sig_Left']),
            Paragraph("<br/><br/><b>(Dr. A. M. Badadhe)</b><br/>Director<br/>RSCOE, Tathawade, Pune", styles['Sig_Right'])
        ]
    ]
    t_sig = Table(sig_data, colWidths=[210, 210])
    t_sig.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_sig)
    story.append(Spacer(1, 20))

    place_date = [
        [Paragraph("<b>Place :</b> Pune<br/><b>Date  :</b> 24/10/2026", styles['Sig_Left']), Paragraph("", styles['Sig_Right'])]
    ]
    t_pd = Table(place_date, colWidths=[210, 210])
    story.append(t_pd)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 3. ACKNOWLEDGEMENT [Refer Page 6]
    # -------------------------------------------------------------
    story.append(Paragraph("ACKNOWLEDGEMENT", styles['Chapter_Title']))
    story.append(Spacer(1, 16))

    ack_text1 = (
        "It is with a deep sense of gratitude that we express our warm regards and sincere thanks to our project guide, "
        "<b>Prof. Kavita M. Patil</b>, for her invaluable guidance, intellectual inspiration, and wholehearted involvement "
        "during every stage of this project work. Her vast research perception, academic rigor, and thorough domain knowledge "
        "have served as an indispensable source of direction and motivation. Her availability beyond stipulated academic hours "
        "and continuous encouragement have been pivotal in the successful and timely completion of this capstone project."
    )
    story.append(Paragraph(ack_text1, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    ack_text2 = (
        "We wish to extend our heartfelt gratitude to <b>Dr. K. P. Moholkar</b>, Head of the Department of Computer Science "
        "and Business Systems, for his continual administrative support, insightful feedback, and creation of an excellent research "
        "atmosphere. His constructive recommendations during project reviews helped refine the scope and technical depth of this work."
    )
    story.append(Paragraph(ack_text2, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    ack_text3 = (
        "We also convey our sincere appreciation to our <b>Industrial Mentors from Tata Consultancy Services (TCS)</b>, for providing "
        "an invaluable industry perspective on scalable microservices, edge deployment constraints, and software testing rigor, "
        "despite their demanding corporate commitments."
    )
    story.append(Paragraph(ack_text3, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    ack_text4 = (
        "Finally, we express our deep indebtedness to <b>Dr. A. M. Badadhe</b>, Director, and <b>Dr. S. P. Bhosle</b>, JSPM’s "
        "Rajarshi Shahu College of Engineering, Tathawade, Pune, for their visionary leadership, encouragement, and for providing "
        "the state-of-the-art computational infrastructure and laboratories to translate our research ideas into an operational platform."
    )
    story.append(Paragraph(ack_text4, styles['Body_Indent']))
    story.append(Spacer(1, 25))

    ack_students = [
        [Paragraph("", styles['Sig_Left']), Paragraph("<b>NAME OF THE STUDENTS</b><br/><br/>"
                                                       "Amar Khatal (Roll No: B210808)<br/>"
                                                       "Sujal Bhosale (Roll No: B210802)<br/>"
                                                       "Gaurav Gavhane (Roll No: B210815)<br/>"
                                                       "Vedashri Giri (Roll No: B210819)", styles['Sig_Right'])]
    ]
    t_acks = Table(ack_students, colWidths=[150, 270])
    story.append(t_acks)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 4. ABSTRACT [Refer Page 7 & 8]
    # -------------------------------------------------------------
    story.append(Paragraph("ABSTRACT", styles['Chapter_Title']))
    story.append(Spacer(1, 14))

    abstract_p1 = (
        "Wildfires represent an escalating catastrophic threat to global forest ecosystems, biodiversity reservoirs, and atmospheric "
        "climate stability, releasing billions of metric tonnes of carbon dioxide annually. While contemporary deep learning object "
        "detectors achieve high detection accuracy on benchmark datasets, existing monitoring systems stop exclusively at visual "
        "localization, completely omitting post-detection ecological quantification of greenhouse gas emissions. Furthermore, edge-deployed "
        "aerial surveillance on Unmanned Aerial Vehicles (UAVs) is acutely hindered by optical false alarms caused by solar reflections, "
        "autumn foliage, and dust."
    )
    story.append(Paragraph(abstract_p1, styles['Body_Indent']))
    story.append(Spacer(1, 8))

    abstract_p2 = (
        "This dissertation presents an operational, end-to-end 5-stage framework uniting real-time YOLOv8 deep learning detection "
        "with Explainable AI (Grad-CAM saliency heatmaps), multimodal meteorological telemetry fusion (Canadian Fire Weather Index), "
        "and a stoichiometric carbon footprint engine based on Intergovernmental Panel on Climate Change (IPCC) combustion formulations "
        "(Equation 1). UAV drone video streams are ingested and localized in real-time, cross-validated against ambient temperature, "
        "humidity, and wind speed to eliminate 85.7% of optical false positives, and translated into calibrated ground burn areas. "
        "The carbon engine quantifies biomass consumed and net atmospheric CO₂ released across six standardized global forest biomes. "
        "Empirical benchmarks demonstrate 94.6% mAP@50 and 68 ms CPU latency. In an illustrative 5.2-hectare wildfire case study, the system "
        "estimated 806.52 tonnes of CO₂ release and mobilized emergency agencies via automated severity-ranked SMS, Email, and GIS alerts."
    )
    story.append(Paragraph(abstract_p2, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    keywords = (
        "<b>Keywords:</b> Forest Fire Detection, YOLOv8 Object Detection, Grad-CAM Saliency, Multimodal Sensor Fusion, "
        "Carbon Footprint Quantification, IPCC Equation (1), Canadian Fire Weather Index (FWI), UAV Drone Edge Deployment, Disaster Management."
    )
    story.append(Paragraph(keywords, styles['Body_Cert']))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 5. TABLE OF CONTENTS [Refer P-3]
    # -------------------------------------------------------------
    story.append(Paragraph("TABLE OF CONTENTS", styles['Chapter_Title']))
    story.append(Spacer(1, 12))

    toc_data = [
        [Paragraph("<b>LIST OF ABBREVIATIONS</b>", styles['TOC_Item']), Paragraph("<b>v</b>", styles['TOC_Page'])],
        [Paragraph("<b>LIST OF FIGURES</b>", styles['TOC_Item']), Paragraph("<b>vi</b>", styles['TOC_Page'])],
        [Paragraph("<b>LIST OF TABLES</b>", styles['TOC_Item']), Paragraph("<b>vii</b>", styles['TOC_Page'])],
        [Paragraph("<b>CHAPTER 01: INTRODUCTION</b>", styles['TOC_Bold']), Paragraph("<b>1</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.1 Overview (Background)", styles['TOC_Sub']), Paragraph("1", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.2 Motivation", styles['TOC_Sub']), Paragraph("4", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.3 Problem Statement", styles['TOC_Sub']), Paragraph("5", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.4 Objectives", styles['TOC_Sub']), Paragraph("6", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.5 Scope and Limitations", styles['TOC_Sub']), Paragraph("7", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.6 Methodology & Project Life Cycle", styles['TOC_Sub']), Paragraph("8", styles['TOC_Page'])],
        [Paragraph("<b>CHAPTER 02: LITERATURE SURVEY</b>", styles['TOC_Bold']), Paragraph("<b>11</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.1 Review of Existing Systems", styles['TOC_Sub']), Paragraph("11", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.2 Research Papers & Projects Referred (26 Works)", styles['TOC_Sub']), Paragraph("12", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.3 Comparative Analysis Matrix", styles['TOC_Sub']), Paragraph("16", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.4 Gap Analysis (Five Persisting Vulnerabilities)", styles['TOC_Sub']), Paragraph("18", styles['TOC_Page'])],
        [Paragraph("<b>CHAPTER 03: SYSTEM ANALYSIS</b>", styles['TOC_Bold']), Paragraph("<b>20</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.1 Requirement Gathering", styles['TOC_Sub']), Paragraph("20", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.1.1 Functional Requirements", styles['TOC_SubSub']), Paragraph("20", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.1.2 Non-Functional Requirements", styles['TOC_SubSub']), Paragraph("22", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.2 Feasibility Study", styles['TOC_Sub']), Paragraph("22", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.3 System Architecture", styles['TOC_Sub']), Paragraph("24", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.4 System Requirements", styles['TOC_Sub']), Paragraph("25", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.4.1 Database Requirements (MongoDB Schemas)", styles['TOC_SubSub']), Paragraph("25", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.4.2 Software Requirements (Platform Choices)", styles['TOC_SubSub']), Paragraph("26", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.4.3 Hardware Requirements & UAV Drone Specs", styles['TOC_SubSub']), Paragraph("28", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.5 Project Plan & Timeline (Gantt Chart)", styles['TOC_Sub']), Paragraph("28", styles['TOC_Page'])],
        [Paragraph("<b>CHAPTER 04: SYSTEM DESIGN</b>", styles['TOC_Bold']), Paragraph("<b>30</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.1 System Flow & Process Logic", styles['TOC_Sub']), Paragraph("30", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.1.1 Data Flow Diagrams (DFD Level 0, 1, 2)", styles['TOC_SubSub']), Paragraph("30", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.1.2 Entity Relationship Diagram (ERD)", styles['TOC_SubSub']), Paragraph("33", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.1.3 Use Case Diagram", styles['TOC_SubSub']), Paragraph("34", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.1.4 Sequence Diagram", styles['TOC_SubSub']), Paragraph("36", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.1.5 Class Diagram", styles['TOC_SubSub']), Paragraph("37", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.1.6 Activity Diagram", styles['TOC_SubSub']), Paragraph("37", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.1.7 State Machine Diagram", styles['TOC_SubSub']), Paragraph("38", styles['TOC_Page'])],
        [Paragraph("<b>CHAPTER 05: PROJECT IMPLEMENTATION</b>", styles['TOC_Bold']), Paragraph("<b>41</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.1 Overview", styles['TOC_Sub']), Paragraph("41", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.2 Module Wise Implementation", styles['TOC_Sub']), Paragraph("41", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.2.1 Stage 1: Optical & Drone Video Ingestion", styles['TOC_SubSub']), Paragraph("41", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.2.2 Stage 2: YOLOv8 Vision & Grad-CAM XAI", styles['TOC_SubSub']), Paragraph("42", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.2.3 Stage 3: Multimodal IoT Sensor & FRI Fusion", styles['TOC_SubSub']), Paragraph("43", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.2.4 Stage 4: Biome Equation (1) Carbon Engine", styles['TOC_SubSub']), Paragraph("45", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.2.5 Stage 5: Severity Alerts, GIS & Retraining", styles['TOC_SubSub']), Paragraph("48", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.3 Key Code Snippets & Mathematical Algorithms", styles['TOC_Sub']), Paragraph("48", styles['TOC_Page'])],
        [Paragraph("<b>CHAPTER 06: SOFTWARE TESTING & RESULTS</b>", styles['TOC_Bold']), Paragraph("<b>51</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.1 Types of Testing", styles['TOC_Sub']), Paragraph("51", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.2 Test Cases and Execution Results (12/12 Passing)", styles['TOC_Sub']), Paragraph("51", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.3 Empirical Output Screenshots & Demonstrations", styles['TOC_Sub']), Paragraph("54", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.4 Performance Evaluation & Empirical Benchmark Analysis", styles['TOC_Sub']), Paragraph("57", styles['TOC_Page'])],
        [Paragraph("<b>CHAPTER 07: CONCLUSION AND FUTURE WORK</b>", styles['TOC_Bold']), Paragraph("<b>61</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.1 Summary of Contributions", styles['TOC_Sub']), Paragraph("61", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.2 Key Technical Learnings", styles['TOC_Sub']), Paragraph("62", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.3 Limitations", styles['TOC_Sub']), Paragraph("62", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.4 Future Enhancements", styles['TOC_Sub']), Paragraph("62", styles['TOC_Page'])],
        [Paragraph("<b>APPENDICES</b>", styles['TOC_Bold']), Paragraph("<b>64</b>", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Appendix A: Published Research Paper (ICAI4SG-2026)", styles['TOC_Sub']), Paragraph("64", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Appendix B: Mathematical Derivations & IPCC Presets", styles['TOC_Sub']), Paragraph("66", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Appendix C: Plagiarism Verification Summary", styles['TOC_Sub']), Paragraph("66", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Appendix D: Source Code Repository & Deployment Links", styles['TOC_Sub']), Paragraph("67", styles['TOC_Page'])],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Appendix E: Agency Environmental Audit Schemas", styles['TOC_Sub']), Paragraph("67", styles['TOC_Page'])],
        [Paragraph("<b>REFERENCES (26 IEEE Citations)</b>", styles['TOC_Bold']), Paragraph("<b>68</b>", styles['TOC_Page'])],
    ]

    t_toc = Table(toc_data, colWidths=[370, 54])
    t_toc.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ('ALIGN', (1,0), (1,-1), 'RIGHT'),
    ]))
    story.append(t_toc)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 6. LIST OF ABBREVIATIONS [Refer Page 12]
    # -------------------------------------------------------------
    story.append(Paragraph("LIST OF ABBREVIATIONS", styles['Chapter_Title']))
    story.append(Spacer(1, 14))

    abbrev_data = [
        [Paragraph("<b>ABBREVIATION</b>", styles['Table_Header']), Paragraph("<b>ILLUSTRATION / EXPANSION</b>", styles['Table_Header'])],
        [Paragraph("AI", styles['Table_Cell_Bold']), Paragraph("Artificial Intelligence", styles['Table_Cell'])],
        [Paragraph("CNN", styles['Table_Cell_Bold']), Paragraph("Convolutional Neural Network", styles['Table_Cell'])],
        [Paragraph("YOLO", styles['Table_Cell_Bold']), Paragraph("You Only Look Once (Real-Time Object Detector)", styles['Table_Cell'])],
        [Paragraph("Grad-CAM", styles['Table_Cell_Bold']), Paragraph("Gradient-weighted Class Activation Mapping (Explainable AI)", styles['Table_Cell'])],
        [Paragraph("XAI", styles['Table_Cell_Bold']), Paragraph("Explainable Artificial Intelligence", styles['Table_Cell'])],
        [Paragraph("UAV", styles['Table_Cell_Bold']), Paragraph("Unmanned Aerial Vehicle (Drone)", styles['Table_Cell'])],
        [Paragraph("IPCC", styles['Table_Cell_Bold']), Paragraph("Intergovernmental Panel on Climate Change", styles['Table_Cell'])],
        [Paragraph("FWI", styles['Table_Cell_Bold']), Paragraph("Canadian Fire Weather Index", styles['Table_Cell'])],
        [Paragraph("FRI", styles['Table_Cell_Bold']), Paragraph("Environmental Fire Risk Index (0 - 100 scale)", styles['Table_Cell'])],
        [Paragraph("IoT", styles['Table_Cell_Bold']), Paragraph("Internet of Things", styles['Table_Cell'])],
        [Paragraph("WSN", styles['Table_Cell_Bold']), Paragraph("Wireless Sensor Network", styles['Table_Cell'])],
        [Paragraph("GIS", styles['Table_Cell_Bold']), Paragraph("Geographic Information System", styles['Table_Cell'])],
        [Paragraph("GPS", styles['Table_Cell_Bold']), Paragraph("Global Positioning System", styles['Table_Cell'])],
        [Paragraph("FOV", styles['Table_Cell_Bold']), Paragraph("Field of View", styles['Table_Cell'])],
        [Paragraph("FLIR", styles['Table_Cell_Bold']), Paragraph("Forward-Looking Infrared (Thermal Imaging)", styles['Table_Cell'])],
        [Paragraph("CO2", styles['Table_Cell_Bold']), Paragraph("Carbon Dioxide", styles['Table_Cell'])],
        [Paragraph("mAP", styles['Table_Cell_Bold']), Paragraph("Mean Average Precision", styles['Table_Cell'])],
        [Paragraph("FPS", styles['Table_Cell_Bold']), Paragraph("Frames Per Second", styles['Table_Cell'])],
        [Paragraph("REST", styles['Table_Cell_Bold']), Paragraph("Representational State Transfer (API)", styles['Table_Cell'])],
        [Paragraph("DFD", styles['Table_Cell_Bold']), Paragraph("Data Flow Diagram", styles['Table_Cell'])],
        [Paragraph("ERD", styles['Table_Cell_Bold']), Paragraph("Entity Relationship Diagram", styles['Table_Cell'])],
        [Paragraph("UML", styles['Table_Cell_Bold']), Paragraph("Unified Modeling Language", styles['Table_Cell'])],
        [Paragraph("SVM", styles['Table_Cell_Bold']), Paragraph("Support Vector Machine", styles['Table_Cell'])],
        [Paragraph("RF", styles['Table_Cell_Bold']), Paragraph("Random Forest", styles['Table_Cell'])],
        [Paragraph("BoWFire", styles['Table_Cell_Bold']), Paragraph("Bag of Words for Fire Benchmark Dataset", styles['Table_Cell'])],
        [Paragraph("FLAME", styles['Table_Cell_Bold']), Paragraph("Frames and Large-scale Aerial Fire Dataset", styles['Table_Cell'])],
    ]
    t_abbrev = Table(abbrev_data, colWidths=[110, 314])
    t_abbrev.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_abbrev)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 7. LIST OF FIGURES [Refer Page 14]
    # -------------------------------------------------------------
    story.append(Paragraph("LIST OF FIGURES", styles['Chapter_Title']))
    story.append(Spacer(1, 14))

    fig_list_data = [
        [Paragraph("<b>FIGURE NO.</b>", styles['Table_Header']), Paragraph("<b>ILLUSTRATION TITLE</b>", styles['Table_Header']), Paragraph("<b>PAGE NO.</b>", styles['Table_Header'])],
        [Paragraph("Figure 1.1", styles['Table_Cell_Bold']), Paragraph("Global Wildfire Disasters & Ecological Impacts", styles['Table_Cell']), Paragraph("3", styles['Table_Cell'])],
        [Paragraph("Figure 1.2", styles['Table_Cell_Bold']), Paragraph("Iterative Software Development Life Cycle (SDLC)", styles['Table_Cell']), Paragraph("10", styles['Table_Cell'])],
        [Paragraph("Figure 3.1", styles['Table_Cell_Bold']), Paragraph("5-Stage End-to-End Operational System Architecture", styles['Table_Cell']), Paragraph("24", styles['Table_Cell'])],
        [Paragraph("Figure 3.2", styles['Table_Cell_Bold']), Paragraph("Project Timeline & Implementation Gantt Chart", styles['Table_Cell']), Paragraph("28", styles['Table_Cell'])],
        [Paragraph("Figure 4.1", styles['Table_Cell_Bold']), Paragraph("Data Flow Diagram Level-0 (Context Level Diagram)", styles['Table_Cell']), Paragraph("30", styles['Table_Cell'])],
        [Paragraph("Figure 4.2", styles['Table_Cell_Bold']), Paragraph("Data Flow Diagram Level-1 (Pipeline Sub-Processes)", styles['Table_Cell']), Paragraph("31", styles['Table_Cell'])],
        [Paragraph("Figure 4.3", styles['Table_Cell_Bold']), Paragraph("Data Flow Diagram Level-2 (YOLO & Carbon Engine)", styles['Table_Cell']), Paragraph("32", styles['Table_Cell'])],
        [Paragraph("Figure 4.4", styles['Table_Cell_Bold']), Paragraph("UML Use Case Diagram (Actors & Interactions)", styles['Table_Cell']), Paragraph("34", styles['Table_Cell'])],
        [Paragraph("Figure 4.5", styles['Table_Cell_Bold']), Paragraph("UML Sequence Diagram (End-to-End Execution Flow)", styles['Table_Cell']), Paragraph("36", styles['Table_Cell'])],
        [Paragraph("Figure 4.6", styles['Table_Cell_Bold']), Paragraph("Entity Relationship Diagram (MongoDB Collections)", styles['Table_Cell']), Paragraph("33", styles['Table_Cell'])],
        [Paragraph("Figure 4.7", styles['Table_Cell_Bold']), Paragraph("UML Class Diagram (Domain Model & Services)", styles['Table_Cell']), Paragraph("37", styles['Table_Cell'])],
        [Paragraph("Figure 4.8", styles['Table_Cell_Bold']), Paragraph("UML Activity Diagram (Multimodal Fusion Decision)", styles['Table_Cell']), Paragraph("37", styles['Table_Cell'])],
        [Paragraph("Figure 4.9", styles['Table_Cell_Bold']), Paragraph("State Machine Diagram (Wildfire Lifecycle States)", styles['Table_Cell']), Paragraph("38", styles['Table_Cell'])],
        [Paragraph("Figure 5.1", styles['Table_Cell_Bold']), Paragraph("Equation (1) Biome Carbon Footprint vs Burned Area", styles['Table_Cell']), Paragraph("46", styles['Table_Cell'])],
        [Paragraph("Figure 6.1", styles['Table_Cell_Bold']), Paragraph("Empirical Model Performance & Latency Benchmarks", styles['Table_Cell']), Paragraph("57", styles['Table_Cell'])],
        [Paragraph("Figure 6.2", styles['Table_Cell_Bold']), Paragraph("Central Operations Command Center & GIS Preview", styles['Table_Cell']), Paragraph("54", styles['Table_Cell'])],
        [Paragraph("Figure 6.3", styles['Table_Cell_Bold']), Paragraph("Dual-Stream YOLO Detection & Grad-CAM Heatmap", styles['Table_Cell']), Paragraph("55", styles['Table_Cell'])],
        [Paragraph("Figure 6.4", styles['Table_Cell_Bold']), Paragraph("Interactive Equation (1) Biome Carbon Calculator UI", styles['Table_Cell']), Paragraph("55", styles['Table_Cell'])],
        [Paragraph("Figure 6.5", styles['Table_Cell_Bold']), Paragraph("Autonomous UAV Drone HUD & Thermal Tracking Stream", styles['Table_Cell']), Paragraph("56", styles['Table_Cell'])],
        [Paragraph("Figure 6.6", styles['Table_Cell_Bold']), Paragraph("Severity-Tiered Emergency Alert Dispatch Queue", styles['Table_Cell']), Paragraph("56", styles['Table_Cell'])],
        [Paragraph("Figure 6.7", styles['Table_Cell_Bold']), Paragraph("Certified Disaster Environmental Compliance Audit", styles['Table_Cell']), Paragraph("57", styles['Table_Cell'])],
    ]
    t_figs = Table(fig_list_data, colWidths=[75, 295, 54])
    t_figs.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('ALIGN', (2,0), (2,-1), 'RIGHT'),
    ]))
    story.append(t_figs)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 8. LIST OF TABLES [Refer Page 15]
    # -------------------------------------------------------------
    story.append(Paragraph("LIST OF TABLES", styles['Chapter_Title']))
    story.append(Spacer(1, 14))

    tbl_list_data = [
        [Paragraph("<b>TABLE NO.</b>", styles['Table_Header']), Paragraph("<b>ILLUSTRATION TITLE</b>", styles['Table_Header']), Paragraph("<b>PAGE NO.</b>", styles['Table_Header'])],
        [Paragraph("Table 2.1", styles['Table_Cell_Bold']), Paragraph("Summary of Literature Approaches & Quantitative Metrics", styles['Table_Cell']), Paragraph("16", styles['Table_Cell'])],
        [Paragraph("Table 2.2", styles['Table_Cell_Bold']), Paragraph("Comparative Positioning of the Proposed Framework", styles['Table_Cell']), Paragraph("16", styles['Table_Cell'])],
        [Paragraph("Table 3.1", styles['Table_Cell_Bold']), Paragraph("Functional Requirements Specification Summary", styles['Table_Cell']), Paragraph("21", styles['Table_Cell'])],
        [Paragraph("Table 3.2", styles['Table_Cell_Bold']), Paragraph("Non-Functional Requirements & Performance SLOs", styles['Table_Cell']), Paragraph("22", styles['Table_Cell'])],
        [Paragraph("Table 3.3", styles['Table_Cell_Bold']), Paragraph("Hardware Specifications for UAV Edge Deployment", styles['Table_Cell']), Paragraph("28", styles['Table_Cell'])],
        [Paragraph("Table 3.4", styles['Table_Cell_Bold']), Paragraph("Software Libraries, Runtimes & Framework Choices", styles['Table_Cell']), Paragraph("25", styles['Table_Cell'])],
        [Paragraph("Table 3.5", styles['Table_Cell_Bold']), Paragraph("Project Timeline, Work Breakdown & Deliverables", styles['Table_Cell']), Paragraph("28", styles['Table_Cell'])],
        [Paragraph("Table 4.8", styles['Table_Cell_Bold']), Paragraph("Formal State Transition Matrix for Incident Operations", styles['Table_Cell']), Paragraph("39", styles['Table_Cell'])],
        [Paragraph("Table 5.1", styles['Table_Cell_Bold']), Paragraph("IPCC Biome Combustion Presets (B, CF, Cf Values)", styles['Table_Cell']), Paragraph("45", styles['Table_Cell'])],
        [Paragraph("Table 5.2", styles['Table_Cell_Bold']), Paragraph("Section 7 Illustrative Case Study Intermediate Steps", styles['Table_Cell']), Paragraph("47", styles['Table_Cell'])],
        [Paragraph("Table 5.3", styles['Table_Cell_Bold']), Paragraph("Multimodal Sensor Fusion Decision Matrix", styles['Table_Cell']), Paragraph("44", styles['Table_Cell'])],
        [Paragraph("Table 6.1", styles['Table_Cell_Bold']), Paragraph("Automated Backend API Test Suite Execution (16 Tests)", styles['Table_Cell']), Paragraph("51", styles['Table_Cell'])],
        [Paragraph("Table 6.2", styles['Table_Cell_Bold']), Paragraph("Negative Control False-Positive Suppression Results", styles['Table_Cell']), Paragraph("53", styles['Table_Cell'])],
        [Paragraph("Table 6.3", styles['Table_Cell_Bold']), Paragraph("Empirical Metrics Across Benchmark Models", styles['Table_Cell']), Paragraph("57", styles['Table_Cell'])],
        [Paragraph("Table 6.4", styles['Table_Cell_Bold']), Paragraph("Field-Calibrated Hardware Compute Profiling", styles['Table_Cell']), Paragraph("57", styles['Table_Cell'])],
    ]
    t_tbls = Table(tbl_list_data, colWidths=[75, 295, 54])
    t_tbls.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('ALIGN', (2,0), (2,-1), 'RIGHT'),
    ]))
    story.append(t_tbls)
    story.append(PageBreak())

    return story
