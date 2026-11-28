"""
Generates high-resolution academic diagram figures for the B.Tech Black Book Project Report.
Uses matplotlib and PIL to produce publication-grade 300 DPI figures.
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
# 1. System Architecture Diagram (Figure 3.1)
# -------------------------------------------------------------
def make_system_architecture():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    stages = [
        ("STAGE 1: Ingestion", "UAV Drones / Satellite / Towers\nOptical Frame Normalization\nResolution: 640x640 / 30 FPS", 4, 18),
        ("STAGE 2: Vision & XAI", "YOLOv8 Object Detection\nFlame & Smoke Bounding Boxes\nGrad-CAM Saliency Maps", 23, 18),
        ("STAGE 3: Sensor Fusion", "Satellite / IoT Weather Feed\nTemp (°C), Humidity (%), Wind\nFire Risk Index (FRI 0-100)\nFalse-Positive Suppression", 42, 18),
        ("STAGE 4: Carbon Engine", "GPS FOV Calibrated Area (A)\nBiome Lookup (B, CF, Cf)\nEquation (1) CO2 Derivation\nSeverity Classification", 61, 18),
        ("STAGE 5: Alerting & GIS", "Multi-Channel Emergency Dispatch\nLeaflet GIS Active Tracker\nCertified Audit PDF/JSON\nContinuous Retraining Loop", 80, 18)
    ]

    colors = ['#EBF5FB', '#FEF9E7', '#EAFAF1', '#FDEDEC', '#F4ECF7']
    border_colors = ['#2980B9', '#F39C12', '#27AE60', '#C0392B', '#8E44AD']

    for i, (title, desc, x, w) in enumerate(stages):
        box = patches.FancyBboxPatch((x, 15), w, 70, boxstyle="round,pad=1.5",
                                     fc=colors[i], ec=border_colors[i], lw=2)
        ax.add_patch(box)
        ax.text(x + w/2, 78, title, ha='center', va='center', weight='bold', color=border_colors[i], fontsize=9)
        ax.text(x + w/2, 45, desc, ha='center', va='center', fontsize=8, color='#2C3E50', multialignment='center', linespacing=1.4)

        if i < len(stages) - 1:
            ax.annotate("", xy=(x + w + 1.8, 50), xytext=(x + w - 0.2, 50),
                        arrowprops=dict(arrowstyle="-|>", lw=2, color='#34495E', mutation_scale=15))

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig3_1_system_architecture.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# 2. Project Gantt Chart (Figure 3.2)
# -------------------------------------------------------------
def make_project_gantt():
    fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=300)
    
    tasks = [
        "Phase 1: Problem Formulation & Literature Survey",
        "Phase 2: Dataset Collection & Preprocessing (FLAME/BowFire)",
        "Phase 3: YOLOv8 Fine-tuning & Grad-CAM XAI Integration",
        "Phase 4: Equation (1) Carbon Footprint Engine & Biome Lookup",
        "Phase 5: IoT Weather & Satellite Sensor Fusion Logic",
        "Phase 6: Full-Stack React 18 & FastAPI REST Integration",
        "Phase 7: End-to-End System Testing & Empirical Evaluation",
        "Phase 8: Published Paper & Final Black Book Documentation"
    ]
    starts = [1, 3, 5, 8, 10, 13, 16, 18]
    durations = [3, 3, 4, 3, 4, 4, 3, 3]

    y_pos = np.arange(len(tasks))
    ax.barh(y_pos, durations, left=starts, height=0.55, align='center', color='#1ABC9C', edgecolor='#16A085', lw=1.5)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(tasks, fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlabel("Project Timeline (Weeks: July 2025 – March 2026)", fontsize=9.5, weight='bold')
    ax.set_xlim(0, 22)
    ax.grid(axis='x', linestyle='--', alpha=0.6)

    for i in range(len(tasks)):
        ax.text(starts[i] + durations[i] / 2, i, f"W{starts[i]}-W{starts[i]+durations[i]}",
                ha='center', va='center', color='white', weight='bold', fontsize=7.5)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig3_2_project_gantt.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# 3. DFD Level 0 (Figure 4.1)
# -------------------------------------------------------------
def make_dfd0():
    fig, ax = plt.subplots(figsize=(8.5, 3.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis('off')

    # Central process
    p0 = patches.Circle((50, 25), 11, fc='#E8F8F5', ec='#16A085', lw=2.5)
    ax.add_patch(p0)
    ax.text(50, 27, "0.0", ha='center', va='center', weight='bold', fontsize=10, color='#117A65')
    ax.text(50, 23, "AI Forest Fire Detection\n& Carbon Analysis\nSystem", ha='center', va='center', fontsize=8, weight='bold', multialignment='center')

    # External entities
    # 1. UAV Drone / Optical Feed (Left)
    e1 = patches.Rectangle((6, 20), 18, 10, fc='#EBF5FB', ec='#2980B9', lw=2)
    ax.add_patch(e1)
    ax.text(15, 25, "UAV Drone /\nOptical Camera", ha='center', va='center', weight='bold', fontsize=8)

    # 2. IoT Weather Stations (Top)
    e2 = patches.Rectangle((41, 41), 18, 8, fc='#FEF9E7', ec='#F39C12', lw=2)
    ax.add_patch(e2)
    ax.text(50, 45, "IoT Weather Station /\nSatellite Telemetry", ha='center', va='center', weight='bold', fontsize=8)

    # 3. Forest Rangers / Emergency Responders (Right)
    e3 = patches.Rectangle((76, 20), 18, 10, fc='#FDEDEC', ec='#C0392B', lw=2)
    ax.add_patch(e3)
    ax.text(85, 25, "Emergency Agencies /\nForest Rangers", ha='center', va='center', weight='bold', fontsize=8)

    # 4. Web GIS Dashboard (Bottom)
    e4 = patches.Rectangle((41, 1), 18, 8, fc='#F4ECF7', ec='#8E44AD', lw=2)
    ax.add_patch(e4)
    ax.text(50, 5, "GIS Operations\nDashboard", ha='center', va='center', weight='bold', fontsize=8)

    # Arrows with labels
    ax.annotate("", xy=(39, 25), xytext=(24, 25), arrowprops=dict(arrowstyle="-|>", lw=1.8, color='#2C3E50'))
    ax.text(31, 27, "Video Frames /\nThermal Feed", ha='center', va='bottom', fontsize=7)

    ax.annotate("", xy=(50, 36), xytext=(50, 41), arrowprops=dict(arrowstyle="-|>", lw=1.8, color='#2C3E50'))
    ax.text(52, 38.5, "Temp, Humidity, Wind", ha='left', va='center', fontsize=7)

    ax.annotate("", xy=(76, 25), xytext=(61, 25), arrowprops=dict(arrowstyle="-|>", lw=1.8, color='#C0392B'))
    ax.text(68.5, 27, "Severity Alert /\nCO2 Disaster Report", ha='center', va='bottom', fontsize=7, color='#C0392B', weight='bold')

    ax.annotate("", xy=(50, 9), xytext=(50, 14), arrowprops=dict(arrowstyle="<|-|>", lw=1.8, color='#8E44AD'))
    ax.text(52, 11.5, "Telemetry, Maps & Logs", ha='left', va='center', fontsize=7)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_1_dfd0.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# 4. DFD Level 1 (Figure 4.2)
# -------------------------------------------------------------
def make_dfd1():
    fig, ax = plt.subplots(figsize=(8.5, 5.0), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    processes = [
        ("1.0", "Ingest & Normalize\nVideo Frames", 15, 75),
        ("2.0", "YOLOv8 Detection &\nGrad-CAM Saliency", 45, 75),
        ("3.0", "IoT Weather &\nSensor Fusion", 75, 75),
        ("4.0", "Biome Equation (1)\nCarbon Footprint", 45, 35),
        ("5.0", "Severity Alerting &\nAgency Reporting", 75, 35)
    ]

    for pid, pname, cx, cy in processes:
        circ = patches.Circle((cx, cy), 8, fc='#E8F8F5', ec='#117A65', lw=2)
        ax.add_patch(circ)
        ax.text(cx, cy + 2.5, pid, ha='center', va='center', weight='bold', fontsize=9, color='#0E6251')
        ax.text(cx, cy - 2, pname, ha='center', va='center', fontsize=7.5, multialignment='center')

    # Data store (MongoDB)
    ds = patches.Rectangle((10, 30), 20, 10, fc='#FEF9E7', ec='#B7950B', lw=1.5)
    ax.add_patch(ds)
    ax.plot([10, 30], [40, 40], color='#B7950B', lw=1.5)
    ax.plot([10, 30], [30, 30], color='#B7950B', lw=1.5)
    ax.text(20, 35, "D1: Incident Database\n(MongoDB)", ha='center', va='center', weight='bold', fontsize=7.5)

    # Connections
    ax.annotate("", xy=(37, 75), xytext=(23, 75), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))
    ax.text(30, 77, "Preprocessed Frames", ha='center', va='bottom', fontsize=6.5)

    ax.annotate("", xy=(67, 75), xytext=(53, 75), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))
    ax.text(60, 77, "Flame/Smoke BBoxes", ha='center', va='bottom', fontsize=6.5)

    ax.annotate("", xy=(48, 43), xytext=(72, 70), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))
    ax.text(62, 55, "Corroborated Fire Status", ha='center', va='bottom', fontsize=6.5)

    ax.annotate("", xy=(67, 35), xytext=(53, 35), arrowprops=dict(arrowstyle="-|>", lw=1.5, color='#2C3E50'))
    ax.text(60, 37, "CO2 Tonnes & Severity", ha='center', va='bottom', fontsize=6.5)

    ax.annotate("", xy=(30, 35), xytext=(37, 35), arrowprops=dict(arrowstyle="<|-", lw=1.5, color='#2C3E50'))
    ax.text(34, 37, "Store Incident", ha='center', va='bottom', fontsize=6.5)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_2_dfd1.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# 5. UML Use Case Diagram (Figure 4.4)
# -------------------------------------------------------------
def make_usecase():
    fig, ax = plt.subplots(figsize=(8.5, 5.0), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Boundary box
    sys_box = patches.Rectangle((25, 5), 50, 90, fc='#FBFCFC', ec='#2C3E50', lw=2)
    ax.add_patch(sys_box)
    ax.text(50, 92, "AI Forest Fire & Carbon Analysis System", ha='center', va='center', weight='bold', fontsize=10)

    # Use cases
    use_cases = [
        ("Upload Optical / Drone Imagery", 50, 80),
        ("Inspect YOLOv8 Bounding Boxes", 50, 68),
        ("Analyze Grad-CAM Saliency Heatmap", 50, 56),
        ("Review Multi-Modal Sensor Fusion", 50, 44),
        ("Calculate Biome-Specific CO2 Emissions", 50, 32),
        ("Dispatch Severity-Ranked Alerts", 50, 20),
        ("Export Certified Audit Incident Report", 50, 10)
    ]

    for uc_text, cx, cy in use_cases:
        ellipse = patches.Ellipse((cx, cy), 36, 8, fc='#EBF5FB', ec='#2980B9', lw=1.5)
        ax.add_patch(ellipse)
        ax.text(cx, cy, uc_text, ha='center', va='center', fontsize=7.5, weight='bold')

    # Actors
    # Forest Ranger (Left)
    ax.text(10, 65, "Forest Ranger /\nDrone Pilot", ha='center', va='center', weight='bold', fontsize=8.5)
    # Emergency Agency (Right)
    ax.text(90, 65, "Emergency Agency /\nIncident Commander", ha='center', va='center', weight='bold', fontsize=8.5)

    # Lines connecting actors to use cases
    for i in [0, 1, 2, 3]:
        ax.plot([14, 32], [65, use_cases[i][1]], color='#7F8C8D', lw=1.2, linestyle='-')

    for i in [3, 4, 5, 6]:
        ax.plot([86, 68], [65, use_cases[i][1]], color='#7F8C8D', lw=1.2, linestyle='-')

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_4_usecase.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# 6. Carbon Emissions vs Burn Area Curves (Figure 5.1)
# -------------------------------------------------------------
def make_carbon_curves():
    fig, ax = plt.subplots(figsize=(8.0, 4.4), dpi=300)

    burned_area = np.linspace(0.1, 10.0, 100) # Hectares

    # Presets from Paper Table 1:
    # CO2 = A * B * CF * Cf * (44/12)
    biomes = [
        ("Tropical Rainforest (B=250, CF=0.50)", 250.0, 0.50, '#1E8449', '-'),
        ("Tropical Dry Forest (B=180, CF=0.50) [Benchmark]", 180.0, 0.50, '#C0392B', '-'),
        ("Temperate Forest (B=150, CF=0.45)", 150.0, 0.45, '#2980B9', '--'),
        ("Boreal Forest (B=90, CF=0.40)", 90.0, 0.40, '#8E44AD', '-.'),
        ("Grassland / Low Biomass (B=50, CF=0.70)", 50.0, 0.70, '#D35400', ':'),
        ("Shrubland / Savannah (B=20, CF=0.72)", 20.0, 0.72, '#7F8C8D', '-')
    ]

    cf_dry = 0.47
    mw_ratio = 44.0 / 12.0

    for name, B, CF, color, style in biomes:
        co2_tonnes = burned_area * B * CF * cf_dry * mw_ratio
        ax.plot(burned_area, co2_tonnes, label=name, color=color, linestyle=style, lw=2)

    # Highlight benchmark case study: A=5.2 ha in Tropical Dry Forest -> 806.52 t CO2
    benchmark_co2 = 5.2 * 180.0 * 0.50 * 0.47 * (44.0/12.0)
    ax.plot(5.2, benchmark_co2, marker='o', markersize=8, color='#C0392B')
    ax.annotate(f"Paper Case Study:\nA=5.2 ha ➔ {benchmark_co2:.1f} t CO2\n(>174 Passenger Vehicles)",
                xy=(5.2, benchmark_co2), xytext=(5.6, benchmark_co2 - 250),
                arrowprops=dict(facecolor='#C0392B', shrink=0.05, width=1.5, headwidth=6),
                fontsize=8, weight='bold', color='#922B21',
                bbox=dict(boxstyle="round,pad=0.3", fc="#FDEDEC", ec="#C0392B", lw=1))

    # Severity bands
    ax.axhspan(0, 50, color='#D5F5E3', alpha=0.3, label='Low Severity Tier (<50 t)')
    ax.axhspan(50, 500, color='#FCF3CF', alpha=0.3, label='Medium Severity Tier (50–500 t)')
    ax.axhspan(500, 1800, color='#FADBD8', alpha=0.3, label='Critical Severity Tier (>500 t)')

    ax.set_title("Equation (1) Biome-Aware Atmospheric CO2 Emissions Derivation vs Burned Area", fontsize=10.5, weight='bold')
    ax.set_xlabel("Burned Area A (Hectares, ha)", fontsize=9.5)
    ax.set_ylabel("Atmospheric CO2 Released (Metric Tonnes, t)", fontsize=9.5)
    ax.set_xlim(0, 10.0)
    ax.set_ylim(0, 1800)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend(loc='upper left', fontsize=7.5, framealpha=0.95)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig5_1_carbon_biomes.png"), bbox_inches='tight')
    plt.close()

# -------------------------------------------------------------
# 7. Model Performance Benchmarks (Figure 6.1)
# -------------------------------------------------------------
def make_model_benchmarks():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 3.8), dpi=300)

    models = ['FireNet-CNN', 'YOLOv7', 'YOLOv8 (Ours)', 'YOLOv11n', 'Ensemble']
    precision = [88.5, 83.4, 94.2, 85.0, 91.8]
    recall = [85.0, 95.1, 93.8, 89.4, 94.0]
    map50 = [86.2, 89.0, 94.6, 87.1, 93.2]

    x = np.arange(len(models))
    w = 0.25

    ax1.bar(x - w, precision, width=w, label='Precision (%)', color='#2980B9')
    ax1.bar(x, recall, width=w, label='Recall (%)', color='#27AE60')
    ax1.bar(x + w, map50, width=w, label='mAP@50 (%)', color='#E67E22')

    ax1.set_ylabel("Metric Score (%)", fontsize=9)
    ax1.set_title("Detection Accuracy & Metrics Comparison", fontsize=9.5, weight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(models, rotation=25, ha='right', fontsize=8)
    ax1.set_ylim(70, 100)
    ax1.legend(loc='lower right', fontsize=7.5)
    ax1.grid(axis='y', linestyle='--', alpha=0.5)

    # Latency vs Model Size
    latency_cpu = [145, 92, 68, 42, 280] # ms
    ax2.bar(models, latency_cpu, color=['#5DADE2', '#48C9B0', '#F5B041', '#58D68D', '#EC7063'], edgecolor='#34495E', lw=1)
    ax2.axhline(100, color='red', linestyle='--', label='Real-Time Threshold (100 ms)')
    ax2.set_ylabel("Inference Latency (ms on CPU)", fontsize=9)
    ax2.set_title("Edge Computational Latency (ms)", fontsize=9.5, weight='bold')
    ax2.set_xticklabels(models, rotation=25, ha='right', fontsize=8)
    ax2.legend(loc='upper left', fontsize=7.5)
    ax2.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig6_1_model_performance.png"), bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    print("Generating report figures...")
    make_system_architecture()
    make_project_gantt()
    make_dfd0()
    make_dfd1()
    make_usecase()
    make_carbon_curves()
    make_model_benchmarks()
    print("All report figures successfully generated in:", OUT_DIR)
