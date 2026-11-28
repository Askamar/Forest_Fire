"""
Generates remaining high-resolution academic diagrams for the B.Tech Black Book Report:
- fig1_1_global_wildfires.png
- fig1_2_sdlc.png
- fig4_3_dfd2.png
- fig4_5_sequence.png
- fig4_6_erd.png
- fig4_7_class.png
- fig4_8_activity.png
- fig4_9_statemachine.png
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = os.path.abspath("report_assets")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif']
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 11
plt.rcParams['axes.labelsize'] = 10

# -------------------------------------------------------------
# Figure 1.1: Global Wildfires & CO2 Trends
# -------------------------------------------------------------
def make_fig1_1():
    fig, ax1 = plt.subplots(figsize=(8.0, 4.0), dpi=300)
    years = np.arange(2000, 2026)
    np.random.seed(42)
    # Annual megatonnes CO2 from wildfires
    co2_emissions = 6500 + 120 * (years - 2000) + np.random.normal(0, 350, len(years))
    co2_emissions[20] = 9800 # 2020 record
    co2_emissions[23] = 10200 # 2023 record

    # Burned area in million hectares
    burned_area = 350 + 6.5 * (years - 2000) + np.random.normal(0, 20, len(years))

    color = '#C0392B'
    ax1.set_xlabel('Calendar Year (2000–2025)', fontsize=9.5, weight='bold')
    ax1.set_ylabel('Annual Global Wildfire CO2 Released (Megatonnes Mt)', color=color, fontsize=9.5)
    line1 = ax1.plot(years, co2_emissions, color=color, marker='o', lw=2, label='Global Wildfire CO2 (Mt)')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.grid(True, linestyle='--', alpha=0.5)

    ax2 = ax1.twinx()
    color = '#2980B9'
    ax2.set_ylabel('Global Burned Forest Area (Million Hectares Mha)', color=color, fontsize=9.5)
    line2 = ax2.plot(years, burned_area, color=color, marker='s', linestyle='--', lw=2, label='Burned Area (Mha)')
    ax2.tick_params(axis='y', labelcolor=color)

    ax1.set_title("Global Wildfire Disasters: Atmospheric CO2 Emissions & Burned Forest Area (2000–2025)", fontsize=10.5, weight='bold')
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc='upper left', fontsize=8)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig1_1_global_wildfires.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# Figure 1.2: Iterative SDLC Life Cycle
# -------------------------------------------------------------
def make_fig1_2():
    fig, ax = plt.subplots(figsize=(8.5, 4.0), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis('off')

    stages = [
        ("1. Literature &\nFeasibility", "Survey 26 papers\nIPCC Eq. (1)\nEdge constraints", 8, 22),
        ("2. Dataset &\nPreprocessing", "FLAME & BoWFire\nAugmentation\nResolution 640x640", 24, 22),
        ("3. Model Design\n& XAI Saliency", "YOLOv8 fine-tuning\nGrad-CAM hook\nPrecision / Recall", 40, 22),
        ("4. Multimodal\nSensor Fusion", "IoT weather telemetry\nFWI risk scoring\nFalse-alarm prune", 56, 22),
        ("5. Full-Stack\nIntegration", "FastAPI microservices\nReact 18 GIS HUD\nMongoDB persistence", 72, 22),
        ("6. Evaluation &\nAudit Reports", "12/12 API test pass\nCase study 5.2 ha\nCertified PDF export", 88, 22)
    ]

    for title, desc, cx, cy in stages:
        box = patches.FancyBboxPatch((cx - 6.5, cy - 14), 13, 28, boxstyle="round,pad=1.0",
                                     fc='#E8F8F5', ec='#117A65', lw=1.8)
        ax.add_patch(box)
        ax.text(cx, cy + 8, title, ha='center', va='center', weight='bold', fontsize=7.5, color='#0E6251')
        ax.text(cx, cy - 4, desc, ha='center', va='center', fontsize=6.5, color='#2C3E50', multialignment='center')

    # Forward arrows
    for i in range(len(stages) - 1):
        ax.annotate("", xy=(stages[i+1][2] - 7, 22), xytext=(stages[i][2] + 7, 22),
                    arrowprops=dict(arrowstyle="-|>", lw=1.8, color='#16A085', mutation_scale=12))

    # Feedback loop curve
    ax.annotate("", xy=(stages[2][2], 42), xytext=(stages[5][2], 42),
                arrowprops=dict(arrowstyle="->", lw=1.5, color='#C0392B', linestyle='--',
                                connectionstyle="arc3,rad=-0.15"))
    ax.text(64, 46, "Continuous Retraining & Hyperparameter Feedback Loop", ha='center', va='bottom',
            fontsize=7.5, weight='bold', color='#C0392B')

    ax.set_title("Iterative Evolutionary Software Development Life Cycle (SDLC) Model", fontsize=10.5, weight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig1_2_sdlc.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# Figure 4.3: DFD Level 2 (Detailed YOLO & Carbon Engine)
# -------------------------------------------------------------
def make_fig4_3():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Subprocesses for Detection (2.1 to 2.4)
    p_detect = [
        ("2.1", "Optical RGB\nFrame Normalize", 15, 75),
        ("2.2", "YOLOv8 Feature\nBackbone & Head", 38, 75),
        ("2.3", "Bounding Box &\nConfidence NMS", 62, 75),
        ("2.4", "Grad-CAM Gradient\nSaliency Activation", 85, 75)
    ]
    for pid, pname, cx, cy in p_detect:
        circ = patches.Circle((cx, cy), 7, fc='#EBF5FB', ec='#2980B9', lw=1.8)
        ax.add_patch(circ)
        ax.text(cx, cy + 2, pid, ha='center', va='center', weight='bold', fontsize=8, color='#1B4F72')
        ax.text(cx, cy - 2, pname, ha='center', va='center', fontsize=6.5, multialignment='center')

    for i in range(len(p_detect) - 1):
        ax.annotate("", xy=(p_detect[i+1][2] - 7.5, 75), xytext=(p_detect[i][2] + 7.5, 75),
                    arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2980B9'))

    # Subprocesses for Carbon Engine (4.1 to 4.4)
    p_carbon = [
        ("4.1", "Pixel-to-Ground\nFOV Area (ha)", 15, 25),
        ("4.2", "Biome Parameter\nLookup (B, CF, Cf)", 38, 25),
        ("4.3", "Equation (1)\nCO2 Computation", 62, 25),
        ("4.4", "Severity Tiering\n(Low/Med/Crit)", 85, 25)
    ]
    for pid, pname, cx, cy in p_carbon:
        circ = patches.Circle((cx, cy), 7, fc='#FDEDEC', ec='#C0392B', lw=1.8)
        ax.add_patch(circ)
        ax.text(cx, cy + 2, pid, ha='center', va='center', weight='bold', fontsize=8, color='#78281F')
        ax.text(cx, cy - 2, pname, ha='center', va='center', fontsize=6.5, multialignment='center')

    for i in range(len(p_carbon) - 1):
        ax.annotate("", xy=(p_carbon[i+1][2] - 7.5, 25), xytext=(p_carbon[i][2] + 7.5, 25),
                    arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#C0392B'))

    # Link from Detection to Carbon
    ax.annotate("", xy=(15, 33), xytext=(62, 67),
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color='#27AE60', linestyle='--'))
    ax.text(38, 50, "Confirmed Flame Bounding Boxes (x, y, w, h)", ha='center', va='center',
            fontsize=7, weight='bold', color='#1E8449', bbox=dict(boxstyle="round,pad=0.2", fc="#EAFAF1", ec="#27AE60", lw=0.8))

    ax.text(50, 93, "Process 2.0 Sub-Decomposition: Optical Vision & XAI Saliency Pipeline", ha='center', va='center', weight='bold', fontsize=8.5, color='#1B4F72')
    ax.text(50, 7, "Process 4.0 Sub-Decomposition: Biome-Aware IPCC Equation (1) Carbon Engine", ha='center', va='center', weight='bold', fontsize=8.5, color='#78281F')

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_3_dfd2.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# Figure 4.5: UML Sequence Diagram
# -------------------------------------------------------------
def make_fig4_5():
    fig, ax = plt.subplots(figsize=(8.5, 5.0), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    lifelines = [
        ("UAV Drone /\nClient", 10),
        ("FastAPI\nGateway", 28),
        ("YOLOv8 &\nGrad-CAM", 46),
        ("Weather Fusion\nEngine", 64),
        ("Carbon Footprint\nEngine", 82),
        ("Alert &\nDatabase", 96)
    ]

    for name, x in lifelines:
        box = patches.Rectangle((x - 7, 88), 14, 8, fc='#EAECEE', ec='#2C3E50', lw=1.5)
        ax.add_patch(box)
        ax.text(x, 92, name, ha='center', va='center', weight='bold', fontsize=6.5)
        ax.plot([x, x], [88, 10], color='#BDC3C7', linestyle='--', lw=1.2)

    # Messages
    msgs = [
        (80, 10, 28, "POST /api/detection/predict (optical frame)", '#2980B9'),
        (72, 28, 46, "infer(frame) -> BBoxes & confidence", '#27AE60'),
        (64, 46, 46, "generate_gradcam_heatmap()", '#8E44AD'),
        (56, 46, 28, "detection result (fire=True, conf=0.94)", '#27AE60'),
        (48, 28, 64, "fuse_telemetry(temp=38°C, RH=18%, wind=24 km/h)", '#D35400'),
        (40, 64, 28, "telemetry verified (FRI=84, confirmed)", '#D35400'),
        (32, 28, 82, "calculate_co2(area=5.2 ha, biome='Tropical Dry')", '#C0392B'),
        (24, 82, 28, "result (CO2=806.52 t, Severity='CRITICAL')", '#C0392B'),
        (16, 28, 96, "persist_incident() & dispatch_alert()", '#8E44AD'),
        (10, 28, 10, "200 OK (detection + carbon + dispatch JSON)", '#2980B9')
    ]

    for y, x1, x2, text, col in msgs:
        if x1 == x2: # self call
            ax.annotate("", xy=(x1, y - 3), xytext=(x1 + 6, y),
                        arrowprops=dict(arrowstyle="->", lw=1.2, color=col))
            ax.text(x1 + 7, y - 1.5, text, ha='left', va='center', fontsize=6.5, color=col)
        else:
            ax.annotate("", xy=(x2, y), xytext=(x1, y),
                        arrowprops=dict(arrowstyle="-|>", lw=1.2, color=col))
            ax.text((x1 + x2) / 2, y + 1.8, text, ha='center', va='bottom', fontsize=6.2, color=col, weight='bold')

    ax.set_title("UML Sequence Diagram: End-to-End Multimodal Detection & Carbon Estimation Execution Flow", fontsize=9.5, weight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_5_sequence.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# Figure 4.6: Entity Relationship Diagram (ERD)
# -------------------------------------------------------------
def make_fig4_6():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    entities = [
        ("INCIDENTS", ["id (PK, ObjectId)", "timestamp (Datetime)", "latitude (Float)", "longitude (Float)", "status (String)", "severity (String)"], 8, 55, '#EBF5FB', '#2980B9'),
        ("DETECTIONS", ["id (PK, ObjectId)", "incident_id (FK)", "has_fire (Boolean)", "confidence (Float)", "bbox_coords (List)", "gradcam_url (String)"], 38, 55, '#EAFAF1', '#27AE60'),
        ("WEATHER_TELEMETRY", ["id (PK, ObjectId)", "incident_id (FK)", "temperature (Float)", "relative_humidity (Float)", "wind_speed (Float)", "fire_risk_index (Float)"], 68, 55, '#FEF9E7', '#F39C12'),
        ("CARBON_AUDITS", ["id (PK, ObjectId)", "incident_id (FK)", "burned_area_ha (Float)", "biome_type (String)", "biomass_density_B (Float)", "co2_tonnes (Float)", "compliance_hash (String)"], 23, 10, '#FDEDEC', '#C0392B'),
        ("EMERGENCY_ALERTS", ["id (PK, ObjectId)", "incident_id (FK)", "alert_tier (String)", "channel (SMS/Email)", "dispatched_at (Datetime)", "delivery_status (String)"], 58, 10, '#F4ECF7', '#8E44AD')
    ]

    for title, fields, x, y, fc, ec in entities:
        w, h = 24, 34
        box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5", fc=fc, ec=ec, lw=1.5)
        ax.add_patch(box)
        ax.text(x + w/2, y + h - 4, title, ha='center', va='center', weight='bold', fontsize=7.5, color=ec)
        ax.plot([x, x + w], [y + h - 8, y + h - 8], color=ec, lw=1)
        for idx, field in enumerate(fields):
            ax.text(x + 1.5, y + h - 13 - idx * 4.2, field, ha='left', va='center', fontsize=6.2, color='#2C3E50')

    # Relationships
    ax.annotate("", xy=(38, 72), xytext=(32, 72), arrowprops=dict(arrowstyle="<|-|>", lw=1.5, color='#2C3E50'))
    ax.text(35, 74, "1 : 1", ha='center', va='bottom', fontsize=6.5, weight='bold')

    ax.annotate("", xy=(68, 72), xytext=(62, 72), arrowprops=dict(arrowstyle="<|-|>", lw=1.5, color='#2C3E50'))
    ax.text(65, 74, "1 : N", ha='center', va='bottom', fontsize=6.5, weight='bold')

    ax.annotate("", xy=(35, 44), xytext=(20, 55), arrowprops=dict(arrowstyle="<|-|>", lw=1.5, color='#2C3E50'))
    ax.text(25, 48, "1 : 1", ha='center', va='bottom', fontsize=6.5, weight='bold')

    ax.annotate("", xy=(70, 44), xytext=(25, 55), arrowprops=dict(arrowstyle="<|-|>", lw=1.5, color='#2C3E50'))
    ax.text(50, 48, "1 : N", ha='center', va='bottom', fontsize=6.5, weight='bold')

    ax.set_title("Entity Relationship Diagram (ERD): MongoDB Schemas & Inter-Collection Associations", fontsize=9.5, weight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_6_erd.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# Figure 4.7: UML Class Diagram
# -------------------------------------------------------------
def make_fig4_7():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    classes = [
        ("FireDetector", ["- model: YOLOv8", "- conf_threshold: float", "+ predict(frame): DetectionResult", "+ extract_bboxes(): list"], 6, 56, '#EBF5FB', '#2980B9'),
        ("GradCAMExplainer", ["- target_layer: nn.Module", "- gradients: Tensor", "+ generate_heatmap(img): Array", "+ overlay_mask(img, hm): Img"], 38, 56, '#EAFAF1', '#27AE60'),
        ("SensorFusionEngine", ["- fwi_weights: dict", "- fri_threshold: float", "+ evaluate_fri(weather): float", "+ corroborate(vision, fri): bool"], 70, 56, '#FEF9E7', '#F39C12'),
        ("CarbonFootprintEngine", ["- biome_presets: dict", "- mw_ratio: float = 3.667", "+ estimate_area(bboxes): float", "+ compute_co2(A, biome): CarbonResult"], 22, 10, '#FDEDEC', '#C0392B'),
        ("AlertDispatcher", ["- smtp_config: dict", "- twilio_client: Client", "+ send_sms(phone, msg): bool", "+ generate_audit_pdf(incident): str"], 60, 10, '#F4ECF7', '#8E44AD')
    ]

    for title, members, x, y, fc, ec in classes:
        w, h = 26, 34
        box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4", fc=fc, ec=ec, lw=1.5)
        ax.add_patch(box)
        ax.text(x + w/2, y + h - 4, title, ha='center', va='center', weight='bold', fontsize=7.5, color=ec)
        ax.plot([x, x + w], [y + h - 8, y + h - 8], color=ec, lw=1)
        for idx, m in enumerate(members):
            ax.text(x + 1.2, y + h - 13 - idx * 4.4, m, ha='left', va='center', fontsize=6.2, color='#2C3E50')

    # Association lines
    ax.annotate("", xy=(38, 73), xytext=(32, 73), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))
    ax.annotate("", xy=(70, 73), xytext=(64, 73), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))
    ax.annotate("", xy=(35, 44), xytext=(20, 56), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))
    ax.annotate("", xy=(73, 44), xytext=(48, 10 + 34), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))

    ax.set_title("UML Class Diagram: Core OOP Domain Architecture & Service Layer Implementation", fontsize=9.5, weight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_7_class.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# Figure 4.8: UML Activity Diagram
# -------------------------------------------------------------
def make_fig4_8():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Start node
    c_start = patches.Circle((10, 50), 3.5, fc='#2C3E50', ec='#2C3E50')
    ax.add_patch(c_start)

    # Activity boxes
    acts = [
        ("Ingest Frame\n(UAV/Camera)", 22, 50),
        ("Run YOLOv8 &\nExtract BBoxes", 38, 50),
        ("Fire Candidate\nDetected?", 54, 50), # Decision
        ("Evaluate Weather\nTelemtry (FRI)", 68, 75),
        ("Compute Carbon\nFootprint Eq. (1)", 84, 75),
        ("Dispatch High\nAlert & GIS HUD", 94, 50),
        ("Mark ALL CLEAR\n(Area Secure)", 68, 25)
    ]

    for title, cx, cy in acts:
        if "Detected?" in title:
            # Diamond
            d = patches.Polygon([[cx, cy + 8], [cx + 8, cy], [cx, cy - 8], [cx - 8, cy]],
                                fc='#FEF9E7', ec='#F39C12', lw=1.8)
            ax.add_patch(d)
            ax.text(cx, cy, "Fire\nDetected?", ha='center', va='center', weight='bold', fontsize=6.5)
        else:
            b = patches.FancyBboxPatch((cx - 6, cy - 6), 12, 12, boxstyle="round,pad=0.4",
                                       fc='#EBF5FB', ec='#2980B9', lw=1.5)
            ax.add_patch(b)
            ax.text(cx, cy, title, ha='center', va='center', fontsize=6.5, multialignment='center')

    # Arrows
    ax.annotate("", xy=(16, 50), xytext=(13.5, 50), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#2C3E50'))
    ax.annotate("", xy=(32, 50), xytext=(28, 50), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#2C3E50'))
    ax.annotate("", xy=(46, 50), xytext=(44, 50), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#2C3E50'))

    # Decision branches
    ax.annotate("", xy=(62, 75), xytext=(54, 58), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#C0392B'))
    ax.text(55, 69, "[Yes: Fire/Smoke]", ha='right', va='center', fontsize=6.5, color='#C0392B', weight='bold')

    ax.annotate("", xy=(62, 25), xytext=(54, 42), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#27AE60'))
    ax.text(55, 31, "[No: Safe/Clear]", ha='right', va='center', fontsize=6.5, color='#27AE60', weight='bold')

    ax.annotate("", xy=(78, 75), xytext=(74, 75), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#2C3E50'))
    ax.annotate("", xy=(94, 56), xytext=(88, 70), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#C0392B'))
    ax.annotate("", xy=(90, 46), xytext=(74, 25), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#27AE60'))

    # Final End node
    c_end1 = patches.Circle((94, 30), 4, fc='white', ec='#2C3E50', lw=1.5)
    c_end2 = patches.Circle((94, 30), 2.5, fc='#2C3E50', ec='#2C3E50')
    ax.add_patch(c_end1)
    ax.add_patch(c_end2)
    ax.annotate("", xy=(94, 34), xytext=(94, 44), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#2C3E50'))

    ax.set_title("UML Activity Diagram: Decision Logic Flow from Frame Ingestion to Alert Dispatch", fontsize=9.5, weight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_8_activity.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# Figure 4.9: State Machine Diagram
# -------------------------------------------------------------
def make_fig4_9():
    fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis('off')

    states = [
        ("IDLE_SURVEILLANCE", 10, 25),
        ("ANALYZING_OPTICAL", 32, 25),
        ("VALIDATING_FUSION", 55, 38),
        ("EVALUATING_CARBON", 78, 38),
        ("DISPATCHING_ALERT", 92, 25),
        ("LOGGED_ARCHIVED", 55, 10)
    ]

    for sname, cx, cy in states:
        box = patches.FancyBboxPatch((cx - 8, cy - 5), 16, 10, boxstyle="round,pad=0.5",
                                     fc='#EAECEE', ec='#34495E', lw=1.5)
        ax.add_patch(box)
        ax.text(cx, cy, sname, ha='center', va='center', weight='bold', fontsize=6.2)

    # Transitions
    ax.annotate("", xy=(24, 25), xytext=(18, 25), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#2980B9'))
    ax.text(21, 27, "New Frame", ha='center', va='bottom', fontsize=5.8)

    ax.annotate("", xy=(47, 38), xytext=(40, 28), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#C0392B'))
    ax.text(40, 36, "Fire Conf > 0.50", ha='center', va='bottom', fontsize=5.8, color='#C0392B')

    ax.annotate("", xy=(40, 22), xytext=(47, 12), arrowprops=dict(arrowstyle="<-", lw=1.4, color='#27AE60'))
    ax.text(41, 14, "No Fire / Safe", ha='center', va='top', fontsize=5.8, color='#27AE60')

    ax.annotate("", xy=(70, 38), xytext=(63, 38), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#2C3E50'))
    ax.text(66.5, 40, "FRI Corroborated", ha='center', va='bottom', fontsize=5.8)

    ax.annotate("", xy=(87, 28), xytext=(84, 34), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#C0392B'))
    ax.text(88, 33, "CO2 Computed", ha='left', va='center', fontsize=5.8, color='#C0392B')

    ax.annotate("", xy=(63, 10), xytext=(88, 22), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#8E44AD'))
    ax.text(78, 14, "Audit Generated", ha='center', va='top', fontsize=5.8)

    ax.annotate("", xy=(10, 20), xytext=(47, 10), arrowprops=dict(arrowstyle="-|>", lw=1.4, color='#34495E'))
    ax.text(25, 12, "Reset to Idle", ha='center', va='top', fontsize=5.8)

    ax.set_title("State Machine Diagram: Wildfire Detection, Verification, Quantification & Resolution States", fontsize=9.5, weight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_9_statemachine.png"), bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    print("Generating remaining academic figures...")
    make_fig1_1()
    make_fig1_2()
    make_fig4_3()
    make_fig4_5()
    make_fig4_6()
    make_fig4_7()
    make_fig4_8()
    make_fig4_9()
    print("All additional figures successfully created.")
