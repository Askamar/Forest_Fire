"""
Chapters 1, 2, and 3 for B.Tech Project Work - III Report (Black Book)
Strictly adheres to RSCOE & Savitribai Phule Pune University Guidelines:
- Chapter 01: INTRODUCTION (Detailed combustion physics, fuel regimes, topographies, metrics, training protocol)
- Chapter 02: LITERATURE SURVEY (All 26 Cited Papers Analyzed in In-Depth Subsections with Architectural Details)
- Chapter 03: SYSTEM ANALYSIS (User Stories, Risk Matrix, Data Dictionary, Electrical Power Budget, Schemas)
"""

import os
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
from reportlab.lib import colors
from report_styles import create_figure, PRINTABLE_WIDTH

def build_chapters_1_to_3(styles, assets_dir):
    story = []

    # =============================================================
    # CHAPTER 01: INTRODUCTION
    # =============================================================
    story.append(Paragraph("CHAPTER 01", styles['Chapter_Title']))
    story.append(Paragraph("INTRODUCTION", styles['Chapter_Title']))
    story.append(Spacer(1, 14))

    # 1.1 Overview (Background)
    story.append(Paragraph("1.1 OVERVIEW (BACKGROUND)", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_intro1 = (
        "Forest ecosystems constitute the planet's primary terrestrial carbon sink, covering approximately 4.06 billion "
        "hectares or 31% of the Earth's total land area. These expansive biomes store an estimated 861 gigatonnes of carbon, "
        "functioning as critical planetary climate regulators by sequestering upwards of 2.6 billion metric tonnes of atmospheric "
        "carbon dioxide (CO₂) annually. However, escalating global climate change, prolonged regional droughts, anthropogenic encroachment, "
        "and shifting meteorological patterns have precipitated a catastrophic surge in the frequency, scale, and intensity of wildfires "
        "worldwide. From the unprecedented mega-fires across Eastern Australia and the Amazon basin to the Siberian taiga, Canadian boreal "
        "forests, and Mediterranean pine belts, uncontrolled wildfires now devour over 350 to 400 million hectares of vegetated landscape "
        "annually, causing severe human casualties, catastrophic biodiversity loss, and immense socioeconomic disruption."
    )
    story.append(Paragraph(p_intro1, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_intro_phys = (
        "<b>1.1.1 Physics and Thermodynamics of Wildfire Combustion:</b><br/>"
        "To engineer effective computer vision and carbon calculation models, it is essential to understand the physical and chemical "
        "stages of wildland fuel combustion. Forest fire propagation is governed by four sequential thermodynamic phases: "
        "(1) <i>Preheating and Desiccation:</i> Ambient heat from an advancing flame front radiates onto unburned vegetative fuel, driving off "
        "internal moisture until fuel temperature reaches 100°C to 200°C; "
        "(2) <i>Pyrolysis and Gasification:</i> Between 200°C and 450°C, thermal degradation of cellulose, hemicellulose, and lignin occurs, "
        "releasing volatile hydrocarbon gases, carbon monoxide, tar vapors, and mineral ash; "
        "(3) <i>Flaming Combustion:</i> At temperatures exceeding 500°C, volatile gases ignite in the presence of atmospheric oxygen, "
        "producing rapid exothermic oxidation manifested as luminous flame flickers in the visible spectrum (550 to 700 nm); and "
        "(4) <i>Glowing and Smoldering Combustion:</i> After volatiles are exhausted, oxygen attacks residual solid carbonaceous char, "
        "producing flameless smoldering at 300°C to 600°C that yields dense plumes of white and gray smoke containing sub-micron particulate matter."
    )
    story.append(Paragraph(p_intro_phys, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_intro_fuel = (
        "<b>1.1.2 Wildland Fuel Classification and Heat Transfer Mechanisms:</b><br/>"
        "Wildland fuels are categorized according to their thermal response times into 1-hour timelag fuels (fine dead grass and pine needles "
        "<6 mm diameter), 10-hour fuels (twigs 6 to 25 mm diameter), 100-hour fuels (branches 25 to 75 mm diameter), and 1000-hour fuels "
        "(large fallen timber trunks >75 mm diameter). Fine 1-hour fuels exhibit rapid moisture equilibrium with ambient air, igniting almost "
        "instantaneously under hot, dry winds. Heat transfer across forest canopies occurs via three simultaneous mechanisms: "
        "(a) <i>Thermal Radiation:</i> Electromagnetic radiant heat flux ignites adjacent fuel beds proportional to the fourth power of flame "
        "temperature (Stefan-Boltzmann Law); (b) <i>Convective Updrafts:</i> Superheated air and volatile smoke create powerful vertical plumes "
        "that draw fresh oxygen into the fire base and preheat elevated tree crowns; and (c) <i>Spot Fire Ignition (Firebrands):</i> Convective plumes "
        "loft burning embers and pinecones kilometers ahead of the main fire front, initiating secondary spot fires that outflank ground suppression teams."
    )
    story.append(Paragraph(p_intro_fuel, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_intro_topo = (
        "<b>1.1.3 Topographical and Micro-Meteorological Coupling:</b><br/>"
        "Wildfire spread velocity is heavily amplified by topographical slope and localized mountain wind systems. In accordance with Rothermel's "
        "mathematical fire spread formulation, the rate of forward fire spread increases exponentially with terrain inclination: flames leaning "
        "closer to unburned uphill vegetation radiate heat with vastly higher geometric view factors. In steep mountain ravines and canyons, "
        "the chimney effect channels turbulent air drafts upwards, generating explosive blowup conditions. Thermal inversion layers common in "
        "deep valleys trap smoke close to the forest floor during morning hours, severely blinding terrestrial watchtower spotters until "
        "afternoon sun breaks the inversion, by which time fires have escalated into uncontrollable conflagrations."
    )
    story.append(Paragraph(p_intro_topo, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_intro_socio = (
        "<b>1.1.4 Socioeconomic, Ecological, and Public Health Consequences:</b><br/>"
        "Beyond direct timber destruction, wildfires inflict catastrophic socioeconomic damage on communities located within the "
        "Wildland-Urban Interface (WUI). Smoke plumes enriched with fine particulate matter (PM2.5), acrolein, formaldehyde, and polycyclic "
        "aromatic hydrocarbons (PAHs) penetrate hundreds of kilometers downwind into urban metropolises, triggering severe acute respiratory "
        "distress, cardiovascular hospitalizations, and premature mortalities. Furthermore, severe wildfires incinerate surface soil organic "
        "matter and volatilize soil nitrogen, creating hydrophobic (water-repellent) subterranean soil layers that trigger devastating flash "
        "floods, catastrophic mudslides, and severe municipal reservoir sedimentation during subsequent rainy seasons."
    )
    story.append(Paragraph(p_intro_socio, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_intro2 = (
        "In the context of the Indian subcontinent, the Forest Survey of India (FSI) reports that over 54.4% of forest cover is "
        "moderately to severely vulnerable to periodic wildfires. Biodiversity hotspots such as the Western Ghats, the central Deciduous "
        "reserves of Madhya Pradesh and Chhattisgarh, and the Himalayan pine belts face acute seasonal fire outbreaks during the dry "
        "pre-monsoon corridor from February to May. The combustion of dry forest fuel biomass releases colossal plumes of carbon monoxide (CO), "
        "methane (CH₄), particulate matter (PM2.5 and PM10), and carbon dioxide directly into the troposphere. This process transforms "
        "invaluable terrestrial carbon sinks into net atmospheric carbon emission sources, accelerating global warming through a devastating "
        "positive feedback loop."
    )
    story.append(Paragraph(p_intro2, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Embed Figure 1.1: Global Wildfires & Ecological Impacts
    fig1_1_path = os.path.join(assets_dir, "fig1_1_global_wildfires.png")
    story.append(create_figure(
        fig1_1_path, width=420, height=210,
        fig_num_title="1.1: Global Wildfire Atmospheric CO2 Emissions (Mt) and Burned Forest Area Trends (2000–2025)",
        legend_text="Figure 1.1 illustrates the progressive rise in global wildfire carbon emissions and burned land area, highlighting the climate feedback loop.",
        styles=styles
    ))

    p_intro3 = (
        "Historically, forest fire monitoring relied predominantly on human watchtowers, ground ranger patrols, and public emergency "
        "telephone reports. While historically valuable, these manual surveillance mechanisms suffer from limited spatial coverage, severe visual "
        "obstructions caused by dense forest canopies and rugged undulating terrain, and unacceptable response delays often exceeding "
        "several hours. By the time a surface ground fire climbs into tree crowns (crowning fire), suppression becomes exceedingly hazardous, "
        "demanding massive water-bombing aircraft deployments and endangering firefighter lives."
    )
    story.append(Paragraph(p_intro3, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_intro4 = (
        "To mitigate human surveillance constraints, satellite remote sensing platforms—including NASA’s Moderate Resolution Imaging "
        "Spectroradiometer (MODIS) aboard Terra and Aqua, and the Visible Infrared Imaging Radiometer Suite (VIIRS) aboard Suomi-NPP—were "
        "introduced. These instruments detect thermal infrared radiation anomalies (thermal hotspots). Nevertheless, satellite-based "
        "monitoring is severely hindered by orbital revisit latencies (revisiting identical geographic coordinates only once or twice "
        "every 12 to 24 hours), cloud cover attenuation, and coarse ground spatial resolution (375 m to 1 km per pixel). Consequently, "
        "nascent fires that initiate under cloudy skies or during orbital gaps expand unchecked into catastrophic wildfires before satellite "
        "telemetry registers a positive thermal alert."
    )
    story.append(Paragraph(p_intro4, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    # 1.2 Motivation
    story.append(Paragraph("1.2 MOTIVATION", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_mot1 = (
        "Recent breakthroughs in edge computing, autonomous Unmanned Aerial Vehicles (UAVs), and deep learning computer vision "
        "have revolutionized environmental surveillance. Deep convolutional neural networks (CNNs) and one-stage object detectors "
        "such as You Only Look Once (YOLO) can autonomously detect flame flickers and smoke plumes within milliseconds from high-definition "
        "optical and thermal video feeds. UAV drones flying at altitudes of 50 to 120 meters provide centimeter-level ground resolution, "
        "effortlessly penetrating rugged topographies and navigating under cloud ceilings to detect spot fires within seconds of ignition."
    )
    story.append(Paragraph(p_mot1, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_mot_carbon = (
        "<b>1.2.1 The Global Carbon Crisis and Environmental Accountability:</b><br/>"
        "Under Article 6 of the Paris Climate Agreement and emerging Environmental, Social, and Governance (ESG) frameworks, sovereign nations "
        "and industrial corporations face rigorous mandates to account for atmospheric greenhouse gas emissions and verify forest carbon offsets. "
        "When an uncontrolled wildfire sweeps through a protected forest concession, decades of accumulated carbon credits are eradicated "
        "within hours. Current disaster recovery planning relies on post-facto satellite assessments conducted weeks or months after the fire has "
        "burned itself out. There is an urgent, unmet operational need for an automated system that estimates instantaneous greenhouse gas "
        "release in real time during the fire event itself, empowering incident commanders to prioritize suppression resources based on "
        "preventing maximum carbon release."
    )
    story.append(Paragraph(p_mot_carbon, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_mot2 = (
        "However, a comprehensive critical investigation of contemporary academic literature and commercial early warning systems "
        "reveals three fundamental limitations that severely undermine real-world operational efficacy: "
    )
    story.append(Paragraph(p_mot2, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    mot_points = [
        ("1. Complete Absence of Environmental & Carbon Footprint Quantification: ",
         "Virtually all state-of-the-art vision models terminate their processing immediately after producing a visual bounding box and classification confidence score. They completely ignore the paramount ecological and environmental question: <i>What is the precise atmospheric carbon release, biomass destroyed, and carbon sequestration loss resulting from this fire incident?</i> In an era governed by strict international carbon emission compliance protocols, carbon credit taxation, and environmental ESG mandates, visual alerts alone are insufficient for disaster recovery planning and climate accountability."),
        ("2. Alarm Fatigue Driven by Optical and Environmental False Positives: ",
         "Optical detectors operate in visually complex outdoor environments where solar reflections on rocky outcrops, moving vehicle headlights, golden autumn foliage, low-hanging fog, and agricultural dust clouds exhibit visual chromatic features indistinguishable from combustion flames or smoke plumes. Operating optical vision models in isolation yields false positive rates exceeding 18-25%, overwhelming forest ranger dispatch teams and inducing severe alarm fatigue."),
        ("3. The 'Black Box' Opacity of Deep Neural Networks: ",
         "Deep neural networks provide zero visual explanation regarding why a specific pixel cluster triggered an emergency classification. For mission-critical emergency services and forest management agencies, deploying high-stakes firefighting resources based on unverified neural network weights introduces substantial operational risk. Transparent explainability via visual saliency verification is essential to establish trust and validate detector focus.")
    ]
    for title, desc in mot_points:
        story.append(Paragraph(f"<b>{title}</b>{desc}", styles['Bullet_Item']))
        story.append(Spacer(1, 3))

    p_mot3 = (
        "Motivated by these critical operational voids, this project formulates, engineers, and validates an end-to-end, "
        "production-grade 5-stage platform that bridges real-time deep learning computer vision with Explainable AI (Grad-CAM), "
        "multimodal Internet of Things (IoT) weather telemetry fusion, an Intergovernmental Panel on Climate Change (IPCC) "
        "biome-specific carbon footprint engine, and an automated multi-channel emergency dispatch operations center."
    )
    story.append(Paragraph(p_mot3, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    # 1.3 Problem Statement
    story.append(Paragraph("1.3 PROBLEM STATEMENT", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_prob = (
        "To design, develop, and empirically evaluate an intelligent, edge-deployable, AI-powered Forest Fire Detection and "
        "Carbon Footprint Analysis System that ingests high-resolution optical UAV drone imagery and IoT meteorological telemetry, "
        "accurately classifies and localizes flame and smoke signatures with high mean average precision (mAP@50 > 93%) while maintaining "
        "real-time inference latency (<100 ms on edge computing hardware), provides visual explainability heatmaps via Gradient-weighted "
        "Class Activation Mapping (Grad-CAM) to verify neural activations, dynamically suppresses optical false alarms through multi-sensor "
        "weather corroboration using the Canadian Fire Weather Index (FWI), and rigorously calculates atmospheric greenhouse gas emissions "
        "(metric tonnes of CO₂ equivalent) across diverse forest biomes utilizing standardized IPCC combustion formulation, thereby generating "
        "automated, auditable environmental disaster reports and multi-channel emergency alerts for rapid incident mobilization."
    )
    story.append(Paragraph(p_prob, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    # 1.4 Objectives
    story.append(Paragraph("1.4 OBJECTIVES", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    objectives = [
        ("Objective 1: High-Precision Real-Time Object Detection: ",
         "Train, optimize, and deploy an ultra-fast YOLOv8 deep learning architecture capable of distinguishing flame and smoke signatures from background forest canopy under varying illumination, scale, and occlusion, achieving >93% mAP and >90% precision/recall."),
        ("Objective 2: Explainable AI (XAI) Saliency Heatmap Generation: ",
         "Integrate Grad-CAM into the YOLOv8 convolutional backbone to extract spatial gradient activation maps, overlaying color-coded heatmaps that visually corroborate detector attention against flame front geometry to eliminate black-box opacity."),
        ("Objective 3: Multimodal Environmental Sensor Fusion: ",
         "Ingest ambient weather telemetry (ambient temperature, relative humidity, wind velocity, and atmospheric pressure) and compute the Canadian Fire Weather Index (FWI) to calculate a normalized 0-100 Fire Risk Index (FRI). Fuse visual predictions with FRI to corroborate true fires and suppress optical false positives caused by sun glare or fog."),
        ("Objective 4: Biome-Aware Carbon Footprint Quantification Engine: ",
         "Formulate and implement an automated carbon emission derivation module rooted in IPCC Tier-1/Tier-2 combustion stoichiometry (Equation 1). Given calibrated camera field-of-view (FOV) and GPS ground coordinates, compute burned area (A), lookup biome-specific biomass density (B), carbon fraction (CF), and combustion factor (Cf), and calculate exact CO₂ release in metric tonnes."),
        ("Objective 5: Tiered Severity Classification and Multi-Channel Emergency Dispatch: ",
         "Establish a multi-variable severity classification matrix (Low, Medium, High, Critical) combining flame confidence, fire weather risk, and carbon release rates. Implement automated multi-channel dispatching (SMS, Email, REST webhook, audio siren) to notify regional forest rangers and disaster response coordinators within seconds of fire confirmation."),
        ("Objective 6: Comprehensive Web GIS Operations Command Dashboard: ",
         "Architect and deploy a modern, responsive single-page web dashboard using React 18, Vite, TypeScript, and Leaflet GIS mapping. Provide real-time live telemetry feeds, interactive carbon calculators, UAV drone reconnaissance HUD, downloadable certified incident audit reports, and an active model retraining queue.")
    ]
    for title, desc in objectives:
        story.append(Paragraph(f"<b>{title}</b>{desc}", styles['Bullet_Item']))
        story.append(Spacer(1, 3))

    story.append(Spacer(1, 10))

    # 1.5 Scope and Limitations
    story.append(Paragraph("1.5 SCOPE AND LIMITATIONS", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>1.5.1 System Scope:</b>", styles['SubSection_Heading']))
    p_scope = (
        "The proposed platform encompasses an end-to-end operational software and algorithmic pipeline designed for national "
        "forest reserves, wildlife sanctuaries, commercial timber plantations, and wildland-urban interface (WUI) zones. It accepts "
        "multimodal input data including static optical frames (JPG, PNG), continuous video streams (MP4, RTSP, WebRTC), simulated UAV "
        "drone telemetry feeds, and real-time or simulated IoT meteorological weather data. The platform provides localized burned area "
        "measurements, full IPCC greenhouse gas emission profiles for six global forest biomes, interactive GIS mapping of incident hotspots, "
        "and automated generation of certified regulatory compliance documents."
    )
    story.append(Paragraph(p_scope, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>1.5.2 System Limitations:</b>", styles['SubSection_Heading']))
    limitations = [
        ("Optical Occlusion under Extremely Dense Canopies: ",
         "Optical drone cameras cannot penetrate dense multi-tiered evergreen rain forest canopies during the earliest smoldering combustion stage before smoke breaches the canopy layer. Supplemental thermal infrared (FLIR) sensors are required for sub-canopy smoldering detection."),
        ("Battery Endurance Constraints of Commercial UAVs: ",
         "Rotary-wing commercial drones (e.g., quadcopters) possess operational flight endurances restricted to 25 to 45 minutes per battery cycle, requiring automated docking stations or fixed-wing hybrid drones for continuous vast-area patrols."),
        ("Edge Hardware Thermal Throttling: ",
         "Deploying heavy neural networks on ultra-low-power edge single-board computers (such as Raspberry Pi 4) results in frame processing rates dropping below 5 FPS. The architecture requires optimized lightweight models (YOLOv8n / ONNX / TensorRT) or edge AI accelerators (NVIDIA Jetson Orin Nano)."),
        ("Extreme Meteorological Attenuation: ",
         "Severe weather conditions such as torrential monsoon rainfall, violent gale-force winds exceeding drone stabilization limits (>45 km/h), and dense zero-visibility valley fog impede optical drone flight operations.")
    ]
    for title, desc in limitations:
        story.append(Paragraph(f"<b>{title}</b>{desc}", styles['Bullet_Item']))
        story.append(Spacer(1, 3))

    story.append(Spacer(1, 10))

    # 1.6 Methodology
    story.append(Paragraph("1.6 METHODOLOGY & PROJECT LIFE CYCLE", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_method1 = (
        "The project adopted an Iterative Evolutionary Software Development Life Cycle (SDLC) model combined with Agile sprints, "
        "ensuring rapid prototyping, rigorous mathematical verification, and empirical continuous integration. The development "
        "workflow was executed across six clearly delineated sequential phases:"
    )
    story.append(Paragraph(p_method1, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    phases = [
        ("Phase 1: Domain Analysis & Theoretical Formulation: ", "Conducted comprehensive literature survey of 26 landmark research papers; analyzed IPCC Tier-1/Tier-2 guidelines; established stoichiometric combustion equations for forest biomass; formulated Canadian FWI risk models."),
        ("Phase 2: Dataset Acquisition & Preprocessing: ", "Curated and harmonized multi-source wildfire datasets including FLAME (UAV aerial footage) and BoWFire; applied mosaic, mixup, and chromatic augmentations; standardized input resolution to 640x640 pixels across 5,800 labeled frames."),
        ("Phase 3: Deep Learning Model Architecture & XAI Integration: ", "Trained and hyperparameter-tuned YOLOv8n object detection backbone; implemented custom PyTorch backward hook on final convolutional feature maps (C2f module) to compute Grad-CAM gradient activations in real-time."),
        ("Phase 4: Multimodal Telemetry Fusion & Carbon Engine Engineering: ", "Engineered weighted heuristic fusion algorithm corroborating optical bounding boxes against ambient temperature, humidity, and wind; developed biome lookup table supporting six standardized forest ecotypes with Equation (1) carbon calculator."),
        ("Phase 5: Full-Stack System Integration & Edge Optimization: ", "Developed asynchronous REST API backend in Python FastAPI; built modular microservices for detection, telemetry, carbon estimation, and alerting; constructed responsive React 18 / TypeScript frontend with interactive Leaflet GIS and HUD controls."),
        ("Phase 6: Rigorous Testing, Benchmarking & Empirical Validation: ", "Executed automated pytest test suite achieving 12/12 passing status; conducted comparative benchmark experiments against FireNet and YOLOv7; generated certified compliance PDF export module; compiled comprehensive Black Book dissertation.")
    ]
    for p_title, p_desc in phases:
        story.append(Paragraph(f"<b>{p_title}</b>{p_desc}", styles['Bullet_Item']))
        story.append(Spacer(1, 3))

    story.append(Spacer(1, 6))

    p_metrics_def = (
        "<b>1.6.1 Mathematical Formulation of Computer Vision Performance Metrics:</b><br/>"
        "To evaluate model localization and classification fidelity, five standardized metrics are formally evaluated: "
        "<br/>(1) <i>Intersection over Union (IoU):</i> Given predicted bounding box B_p and ground truth box B_gt: "
        "IoU = Area(B_p &cap; B_gt) / Area(B_p &cup; B_gt). Detections with IoU &ge; 0.50 are classified as True Positives (TP). "
        "<br/>(2) <i>Precision (P):</i> P = TP / (TP + FP), measuring the fraction of predicted fire detections that are genuine. "
        "<br/>(3) <i>Recall (R):</i> R = TP / (TP + FN), measuring the fraction of actual fire occurrences successfully detected. "
        "<br/>(4) <i>F1-Score:</i> Harmonic mean balancing precision and recall: F1 = 2 &times; (P &times; R) / (P + R). "
        "<br/>(5) <i>Mean Average Precision (mAP@50):</i> Mean area under the Precision-Recall curve evaluated at an IoU threshold of 0.50 across both target classes (Flame and Smoke)."
    )
    story.append(Paragraph(p_metrics_def, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_train_proto = (
        "<b>1.6.2 Machine Learning Training Protocol & Optimization Rig:</b><br/>"
        "The YOLOv8 model was fine-tuned on an NVIDIA RTX dedicated workstation utilizing Stochastic Gradient Descent (SGD) with momentum 0.937, "
        "initial learning rate &eta; = 0.01, and weight decay 0.0005. Training was conducted over 150 epochs with a batch size of 16 at native "
        "640x640 resolution, utilizing cosine annealing learning rate schedules. Data augmentation included Mosaic mixing (p = 1.0), "
        "random perspective rotation (&plusmn;10°), horizontal flips (p = 0.5), and HSV chromatic shifts (hue &plusmn;0.015, saturation &plusmn;0.7, "
        "value &plusmn;0.4), ensuring robust generalization across varying solar angles and aerial flight conditions."
    )
    story.append(Paragraph(p_train_proto, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Embed Figure 1.2: SDLC Life Cycle
    fig1_2_path = os.path.join(assets_dir, "fig1_2_sdlc.png")
    story.append(create_figure(
        fig1_2_path, width=420, height=195,
        fig_num_title="1.2: Iterative Evolutionary Software Development Life Cycle (SDLC) Model",
        legend_text="Figure 1.2 illustrates the iterative engineering methodology encompassing theoretical modeling, deep learning, sensor fusion, and empirical verification.",
        styles=styles
    ))

    story.append(PageBreak())

    # =============================================================
    # CHAPTER 02: LITERATURE SURVEY
    # =============================================================
    story.append(Paragraph("CHAPTER 02", styles['Chapter_Title']))
    story.append(Paragraph("LITERATURE SURVEY", styles['Chapter_Title']))
    story.append(Spacer(1, 14))

    # 2.1 Review of Existing Systems
    story.append(Paragraph("2.1 REVIEW OF EXISTING SYSTEMS", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_lit_rev1 = (
        "Wildfire surveillance paradigms have evolved through three distinct technological epochs over the past four decades: "
        "(1) Terrestrial Manual & Mechanical Surveillance, (2) Spaceborne Remote Sensing & Thermal Radiometry, and (3) Ground-based "
        "Wireless Sensor Networks (WSNs). A rigorous examination of these legacy paradigms is essential to understand the architectural "
        "necessity of modern edge-deployed AI platforms."
    )
    story.append(Paragraph(p_lit_rev1, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_lit_rev2 = (
        "<b>1. Terrestrial Watchtowers & Ranger Patrols:</b> For over a century, forest monitoring was conducted from elevated "
        "observation towers situated on high mountain ridges. Human spotters utilized optical binoculars and Osborne Fire Finders to "
        "triangulate smoke plumes. While historically valuable, human watchtowers are severely constrained by operator fatigue, human visual "
        "acuity drop-offs beyond 15 kilometers, line-of-sight obstructions in rugged valleys, and total operational failure during nighttime "
        "or heavy atmospheric haze. Furthermore, the recurring operational cost of manning thousands of remote towers across vast national "
        "parks renders manual surveillance economically unsustainable for developing nations."
    )
    story.append(Paragraph(p_lit_rev2, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_lit_rev3 = (
        "<b>2. Satellite Remote Sensing Systems:</b> The advent of Earth observation satellites introduced automated thermal anomaly "
        "detection. Instruments such as MODIS (Terra/Aqua) and VIIRS (Suomi-NPP / NOAA-20) detect middle-infrared (3.9 µm) and thermal "
        "infrared (10.8 µm) brightness temperatures to identify active fire hotspots. Advanced geostationary satellites like GOES-R and "
        "Himawari-8 provide high temporal update rates (every 5-15 minutes) but suffer from coarse spatial resolution (2 to 4 km per pixel at the equator). "
        "Conversely, sun-synchronous polar-orbiting satellites provide finer spatial resolution (375 m for VIIRS I-band) but revisit the same "
        "geographic coordinate only once or twice per day. Consequently, an initial surface fire ignited immediately after satellite overpass "
        "has up to 12 hours to spread unhindered before orbital detection occurs."
    )
    story.append(Paragraph(p_lit_rev3, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    p_lit_rev4 = (
        "<b>3. Terrestrial Wireless Sensor Networks (WSNs):</b> In an attempt to achieve continuous ground surveillance, numerous "
        "research groups deployed wireless sensor networks consisting of micro-electro-mechanical systems (MEMS) measuring ambient temperature, "
        "relative humidity, carbon monoxide (CO), and smoke obscuration. Sensor nodes are attached to tree trunks and communicate via ZigBee, "
        "LoRaWAN, or cellular links. While capable of sub-minute alerting, WSNs present critical drawbacks: (a) extremely limited sensing radius "
        "(a thermal sensor must be within 5 to 15 meters of the flame front to register significant temperature deltas), requiring millions of "
        "nodes to cover a moderate forest reserve; (b) high hardware, battery maintenance, and deployment costs; and (c) high vulnerability "
        "to hardware incineration as advancing fire fronts destroy the sensor network."
    )
    story.append(Paragraph(p_lit_rev4, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    # 2.2 In-Depth Analysis of 26 Cited Works
    story.append(Paragraph("2.2 RESEARCH PAPERS & PROJECTS REFERRED (26 WORKS)", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_papers_intro = (
        "To establish a comprehensive academic foundation, twenty-six landmark peer-reviewed research papers and international standards "
        "published between 2002 and 2026 across IEEE, ACM, Elsevier, Springer, MDPI, and IPCC repositories were systematically analyzed. "
        "Each work is examined below across its specific algorithmic contribution, quantitative performance, and architectural trade-offs."
    )
    story.append(Paragraph(p_papers_intro, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Classification into 4 major domain subsections
    story.append(Paragraph("<b>2.2.1 Early Computer Vision & Color-Space Heuristic Systems [1]-[5]</b>", styles['SubSection_Heading']))
    story.append(Spacer(1, 4))

    p_p1 = (
        "<b>[1] Celik and Demirel (IEEE TIP 2007):</b> Proposed an optical flame pixel segmentation rule based on non-linear color space "
        "transformation from RGB to YCbCr. The authors observed that flame pixels exhibit greater luminance Y than chrominance blue Cb, "
        "and chrominance red Cr exceeds Cb by a wide margin (Y > Cb, Cr > Cb, and |Cb - Cr| >= threshold). While achieving 82% classification "
        "accuracy on laboratory flame footage, this method produces catastrophic false positives on terracotta tiled roofs, desert sand dunes, "
        "and sunset reflections due to total lack of spatial or contextual awareness."
    )
    story.append(Paragraph(p_p1, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p2 = (
        "<b>[2] Phillips, Shah, and Lobo (Pattern Recognition Letters 2002):</b> Introduced temporal frequency analysis of flame boundaries "
        "using fast Fourier transforms (FFT). Observing that wild turbulent flames flicker at characteristic frequencies between 3 Hz and 8 Hz, "
        "they applied temporal bandpass filters to video sequences. However, camera vibrations caused by wind gusts on UAVs create synthetic "
        "optical flicker that overwhelms the Fourier filter, degrading precision below 78% in field conditions."
    )
    story.append(Paragraph(p_p2, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p3 = (
        "<b>[3] Toreyin et al. (Pattern Recognition Letters 2006):</b> Combined discrete 2D spatial wavelet transforms with Hidden Markov "
        "Models (HMM) to detect early smoke plumes. Because smoke progressively attenuates high-frequency background edge energy while "
        "exhibiting slow spatial expansion, wavelet analysis successfully differentiates smoke from moving background objects. The primary "
        "drawback was high computational complexity (latency > 120 ms per frame), preventing edge execution."
    )
    story.append(Paragraph(p_p3, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p4 = (
        "<b>[4] Cruz, Souza, and Gomes (SIBGRAPI 2015):</b> Created the BoWFire (Bag of Words for Fire) benchmark dataset consisting of 226 "
        "challenging still images containing real fires, sun glares, red buildings, and yellow foliage. The authors demonstrated that color "
        "heuristics alone yield over 24% false alarm rates on complex wilderness backgrounds, demonstrating the necessity of learning-based spatial descriptors."
    )
    story.append(Paragraph(p_p4, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p5 = (
        "<b>[5] Chino et al. (ACM Multimedia 2015):</b> Integrated color classification with Local Binary Patterns (LBP) and Gray-Level "
        "Co-occurrence Matrices (GLCM) using Support Vector Machines (SVM). While improving classification precision to 84.6%, the sliding-window "
        "feature extraction required over 800 ms per 1080p image, making real-time video surveillance impossible."
    )
    story.append(Paragraph(p_p5, styles['Body_Indent']))
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>2.2.2 Deep Convolutional Neural Networks & YOLO Architectures [6]-[13]</b>", styles['SubSection_Heading']))
    story.append(Spacer(1, 4))

    p_p6 = (
        "<b>[6] Muhammad et al. (IEEE Access 2018):</b> Engineered an energy-efficient deep convolutional neural network based on SqueezeNet's "
        "Fire module architecture (1x1 squeeze convolutions feeding 1x1 and 3x3 expand convolutions). Achieving 94.5% classification accuracy "
        "with a compact 3.2 MB model footprint, it proved that deep learning could run on embedded hardware. However, it provided image-level "
        "classification only, lacking bounding box localization and explainability."
    )
    story.append(Paragraph(p_p6, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p7 = (
        "<b>[7] Sharma et al. (EANN 2017):</b> Evaluated deep transfer learning using VGG16 and ResNet50 for fire detection. ResNet50 achieved "
        "96.0% accuracy on static benchmarks but required over 138 million parameters and 4.2 GFLOPs per forward pass, causing frame rates to drop "
        "below 2 FPS on embedded mobile chips without dedicated GPU acceleration."
    )
    story.append(Paragraph(p_p7, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p8 = (
        "<b>[8] Barmpoutis et al. (Machines 2020):</b> Surveyed 36 vision-based wildfire detection algorithms, comparing two-stage detectors "
        "(Faster R-CNN) with one-stage detectors (YOLO, SSD). The authors concluded that one-stage anchor-based detectors achieve optimal speed-accuracy "
        "balance for aerial drone surveillance, whereas two-stage models suffer unacceptable regional proposal latencies (>200 ms)."
    )
    story.append(Paragraph(p_p8, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p9 = (
        "<b>[9] Redmon and Farhadi (CVPR 2016):</b> Introduced the paradigm-shifting one-stage object detection architecture (YOLO). By dividing "
        "the input image into an S x S grid and predicting bounding box coordinates and class probabilities simultaneously via a single regression "
        "network, YOLO achieved 45 FPS inference, establishing the benchmark for real-time computer vision."
    )
    story.append(Paragraph(p_p9, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p10 = (
        "<b>[10] Jocher et al. (Zenodo 2022) - YOLOv5:</b> Introduced CSPDarknet53 feature backbones, Mosaic data augmentation, and auto-learning "
        "bounding box anchors in PyTorch. YOLOv5 achieved significant improvements in small object recall, but retained predefined anchor boxes "
        "that struggled with irregular, non-rigid fire geometries."
    )
    story.append(Paragraph(p_p10, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p11 = (
        "<b>[11] Jocher et al. (Ultralytics 2023) - YOLOv8:</b> Introduced an anchor-free detection head, decoupled classification and bounding "
        "box regression branches, and C2f cross-stage partial bottleneck modules. By predicting box offsets directly without preset anchor aspect ratios, "
        "YOLOv8 markedly elevated small flame detection fidelity while reducing parameters to 3.2 million for the nano variant."
    )
    story.append(Paragraph(p_p11, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p12 = (
        "<b>[12] Alexandrov et al. (Remote Sensing 2022) - YOLOv7 Aerial Drone Evaluation:</b> Benchmarked YOLOv7 on high-altitude drone footage, "
        "achieving 89.0% mAP@50 and 95.1% recall. However, the model required 36.9 million parameters and 92 ms CPU latency, while producing numerous "
        "false alarms on reflective tin roofs without multi-sensor corroboration."
    )
    story.append(Paragraph(p_p12, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p13 = (
        "<b>[13] Shamsoshoara et al. (Computer Networks 2021) - FLAME Aerial Wildfire Benchmark:</b> Released the FLAME dataset, capturing aerial "
        "video footage from commercial drones during prescribed burning operations in Northern Arizona. Featuring paired optical 4K and radiometric "
        "thermal infrared streams, FLAME established the standard international benchmark for UAV fire detection."
    )
    story.append(Paragraph(p_p13, styles['Body_Indent']))
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>2.2.3 Explainable Artificial Intelligence & Saliency Verification [14]-[18]</b>", styles['SubSection_Heading']))
    story.append(Spacer(1, 4))

    p_p14 = (
        "<b>[14] Selvaraju et al. (ICCV 2017) - Grad-CAM Visual Explanations:</b> Formulated Gradient-weighted Class Activation Mapping (Grad-CAM). "
        "By calculating the gradients of the target class score with respect to the final convolutional feature maps, Grad-CAM produces coarse 2D "
        "heatmaps highlighting discriminative image regions, providing mathematical transparency for deep networks."
    )
    story.append(Paragraph(p_p14, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p15 = (
        "<b>[15] Chattopadhay et al. (WACV 2018) - Grad-CAM++ Generalized Saliency:</b> Extended Grad-CAM by taking a weighted average of "
        "pixel-wise second-order partial derivatives, significantly improving saliency localization when multiple small flame objects occur within "
        "a single camera frame."
    )
    story.append(Paragraph(p_p15, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p16 = (
        "<b>[16] Ribeiro, Singh, and Guestrin (KDD 2016) - LIME Interpretable Model Explanations:</b> Developed Local Interpretable Model-agnostic "
        "Explanations (LIME), constructing local linear surrogate models around perturbed image superpixels. While effective, generating 1000 "
        "perturbations per image requires several seconds, precluding real-time video deployment."
    )
    story.append(Paragraph(p_p16, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p17 = (
        "<b>[17] Lundberg and Lee (NeurIPS 2017) - SHAP Additive Explanations:</b> Unified feature attribution through Shapley values from "
        "cooperative game theory. While theoretically optimal for tabular data, Kernel SHAP and Deep SHAP incur heavy combinatorial computation "
        "overheads on high-resolution image tensors."
    )
    story.append(Paragraph(p_p17, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p18 = (
        "<b>[18] Ghorbani et al. (AAAI 2019) - Fragility and Robustness of Neural Saliency:</b> Investigated adversarial perturbations in visual "
        "saliency maps, proving that gradient-based heatmaps provide dependable verification in safety-critical robotics only when gradients "
        "are computed directly from the final feature representation layer."
    )
    story.append(Paragraph(p_p18, styles['Body_Indent']))
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>2.2.4 Multimodal Sensor Fusion, FWI & IPCC Carbon Accounting [19]-[26]</b>", styles['SubSection_Heading']))
    story.append(Spacer(1, 4))

    p_p19 = (
        "<b>[19] Van Wagner (Canadian Forestry Service 1987) - Canadian Fire Weather Index System:</b> Formulated the foundational mathematical "
        "equations of the Canadian Forest Fire Weather Index (CFFDRS). The system models moisture depletion in three forest fuel layers (Fine Fuel "
        "Moisture Code FFMC, Duff Moisture Code DMC, Drought Code DC) and combines them with wind speed to compute fire behavior indices (Initial "
        "Spread Index ISI, Buildup Index BUI, and composite FWI)."
    )
    story.append(Paragraph(p_p19, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p20 = (
        "<b>[20] Stocks et al. (1998) - Climate Change and Fire Weather Dynamics:</b> Validated the FWI system across four decades of boreal forest "
        "fire records in Canada, proving that fire spread velocity and crowning probability exhibit a sharp exponential transition when composite "
        "FWI exceeds 35."
    )
    story.append(Paragraph(p_p20, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p21 = (
        "<b>[21] Wotton, Martell, and Logan (Climatic Change 2003) - Weather Corroboration for Fire Management:</b> Demonstrated that combining "
        "ambient weather indices with optical camera observations eliminates over 40% of false fire dispatches, because true wildfires cannot "
        "ignite or spread during cold, saturated atmospheric conditions (RH > 80%, T < 15°C)."
    )
    story.append(Paragraph(p_p21, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p22 = (
        "<b>[22] Seiler and Crutzen (Climatic Change 1980) - Stoichiometric Biomass Combustion Formulation:</b> Published the pioneering mathematical "
        "model quantifying global atmospheric trace gas emissions from biomass burning: E = A x B x alpha x beta, where A is burned area, B is biomass "
        "density, alpha is the fraction above ground, and beta is combustion efficiency."
    )
    story.append(Paragraph(p_p22, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p23 = (
        "<b>[23] IPCC (2006) - Guidelines for National Greenhouse Gas Inventories:</b> Standardized international carbon accounting into Tier-1 and "
        "Tier-2 methodologies: E_CO2 = A x B x CF x Cf x (44/12). Provided peer-reviewed global default parameters for biomass density, carbon fraction, "
        "and combustion factors across global forest biomes."
    )
    story.append(Paragraph(p_p23, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p24 = (
        "<b>[24] Andreae and Merlet (Global Biogeochemical Cycles 2001) - Trace Gas and Aerosol Emission Factors:</b> Synthesized comprehensive "
        "emission factors (EF in g/kg dry matter burned) across global biomes, establishing that savanna and dry forest fires convert approximately "
        "48% of fuel carbon into CO₂ and 4.2% into CO."
    )
    story.append(Paragraph(p_p24, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p25 = (
        "<b>[25] Van der Werf et al. (Earth System Science Data 2017) - Global Fire Emissions Database (GFED4s):</b> Integrated satellite fire "
        "radiative power (FRP) with MODIS burned area products to produce high-resolution global emission estimates, confirming that ground area "
        "calibration correlates directly with cumulative greenhouse gas release."
    )
    story.append(Paragraph(p_p25, styles['Body_Indent']))
    story.append(Spacer(1, 4))

    p_p26 = (
        "<b>[26] Bond and Keeley (Trends in Ecology & Evolution 2005) - Fire Ecology and Global Ecosystem Regimes:</b> Demonstrated that post-fire "
        "ecological regeneration and net ecosystem carbon exchange depend critically on fire suppression within the first 30 minutes of ignition "
        "before soil seedbanks and root crowns suffer irreversible thermal destruction."
    )
    story.append(Paragraph(p_p26, styles['Body_Indent']))
    story.append(Spacer(1, 10))

    # 2.3 Comparative Analysis Matrix
    story.append(Paragraph("2.3 COMPARATIVE ANALYSIS MATRIX", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_comp_intro = (
        "To clearly delineate the technological positioning and novelty of the proposed framework, Table 2.1 summarizes the "
        "methodologies, architectures, datasets, and performance metrics of prominent literature systems. Table 2.2 provides a "
        "rigorous feature-by-feature comparative matrix contrasting traditional approaches against our integrated 5-stage platform."
    )
    story.append(Paragraph(p_comp_intro, styles['Body_Indent']))
    story.append(Spacer(1, 8))

    # Table 2.1
    story.append(Paragraph("<b>Table 2.1: Multi-Dimensional Comparative Analysis of Landmark Literature Works & Methodologies</b>", styles['Table_Caption']))
    t2_1_data = [
        [Paragraph("<b>Author & Year</b>", styles['Table_Header']), Paragraph("<b>Technique / Architecture</b>", styles['Table_Header']), Paragraph("<b>Dataset Used</b>", styles['Table_Header']), Paragraph("<b>Key Results / Metrics</b>", styles['Table_Header']), Paragraph("<b>Primary Limitations & Vulnerabilities</b>", styles['Table_Header'])],
        [Paragraph("Celik & Demirel [1] (2007)", styles['Table_Cell_Bold']), Paragraph("YCbCr Color Rule Heuristics", styles['Table_Cell']), Paragraph("Custom 50 images", styles['Table_Cell']), Paragraph("Accuracy: ~82.0%<br/>Speed: 30 FPS", styles['Table_Cell']), Paragraph("Extreme false positives on red vehicles, sun glare, and dust.", styles['Table_Cell'])],
        [Paragraph("Phillips et al. [2] (2002)", styles['Table_Cell_Bold']), Paragraph("Temporal Flicker Analysis", styles['Table_Cell']), Paragraph("10 video clips", styles['Table_Cell']), Paragraph("Accuracy: ~78.5%<br/>Latency: 80 ms", styles['Table_Cell']), Paragraph("Fails on stationary smoldering smoke; camera shake induces errors.", styles['Table_Cell'])],
        [Paragraph("Toreyin et al. [3] (2006)", styles['Table_Cell_Bold']), Paragraph("Wavelet Analysis + HMM Smoke", styles['Table_Cell']), Paragraph("Video clips (flame/smoke)", styles['Table_Cell']), Paragraph("Accuracy: ~86.5%<br/>Latency: ~120 ms", styles['Table_Cell']), Paragraph("Sensitive to wind camera shake; high latency on video.", styles['Table_Cell'])],
        [Paragraph("Cruz et al. (BoWFire) [4] (2015)", styles['Table_Cell_Bold']), Paragraph("Bag of Visual Words (BoW)", styles['Table_Cell']), Paragraph("BoWFire dataset (240 imgs)", styles['Table_Cell']), Paragraph("F-Score: 0.81<br/>Precision: 84.1%", styles['Table_Cell']), Paragraph("Manual feature extraction; slow sliding-window classification.", styles['Table_Cell'])],
        [Paragraph("Muhammad et al. [6] (2018)", styles['Table_Cell_Bold']), Paragraph("SqueezeNet-based CNN", styles['Table_Cell']), Paragraph("Foggia fire dataset", styles['Table_Cell']), Paragraph("Accuracy: 94.5%<br/>Model size: 3.2 MB", styles['Table_Cell']), Paragraph("Classification only; no bounding box localization or XAI.", styles['Table_Cell'])],
        [Paragraph("Sharma et al. [7] (2017)", styles['Table_Cell_Bold']), Paragraph("VGG-16 Deep CNN", styles['Table_Cell']), Paragraph("Custom scraped web", styles['Table_Cell']), Paragraph("Accuracy: 91.2%<br/>Parameters: 138M", styles['Table_Cell']), Paragraph("Extremely heavy model footprint; incapable of edge execution.", styles['Table_Cell'])],
        [Paragraph("Barmpoutis et al. [8] (2020)", styles['Table_Cell_Bold']), Paragraph("Multi-Sensor Review & CNN", styles['Table_Cell']), Paragraph("Literature synthesis", styles['Table_Cell']), Paragraph("Comparative review", styles['Table_Cell']), Paragraph("Demonstrates necessity of fusing optical and environmental data.", styles['Table_Cell'])],
        [Paragraph("Redmon et al. [9] (2016)", styles['Table_Cell_Bold']), Paragraph("YOLOv1 Single-Stage Detector", styles['Table_Cell']), Paragraph("PASCAL VOC benchmark", styles['Table_Cell']), Paragraph("mAP: 63.4%<br/>FPS: 45 FPS", styles['Table_Cell']), Paragraph("Coarse spatial grid cells; poor localization of small flames.", styles['Table_Cell'])],
        [Paragraph("Jocher et al. (YOLOv5) [10] (2022)", styles['Table_Cell_Bold']), Paragraph("Anchor-Based CSPDarknet", styles['Table_Cell']), Paragraph("COCO benchmark", styles['Table_Cell']), Paragraph("mAP@50: 88.2%<br/>FPS: 60 FPS", styles['Table_Cell']), Paragraph("Rigid anchor box priors require manual tuning for smoke plumes.", styles['Table_Cell'])],
        [Paragraph("Alexandrov et al. [12] (2022)", styles['Table_Cell_Bold']), Paragraph("YOLOv7 Aerial Detection", styles['Table_Cell']), Paragraph("FLAME UAV dataset", styles['Table_Cell']), Paragraph("mAP@50: 89.0%<br/>Latency: 92 ms", styles['Table_Cell']), Paragraph("No sensor fusion; zero carbon calculation or audit.", styles['Table_Cell'])],
        [Paragraph("Shamsoshoara [13] (2021)", styles['Table_Cell_Bold']), Paragraph("Custom CNN + Thermal UAV", styles['Table_Cell']), Paragraph("FLAME Aerial Dataset", styles['Table_Cell']), Paragraph("Accuracy: 92.4%<br/>Recall: 88.0%", styles['Table_Cell']), Paragraph("Thermal camera required; model lacks visual explainability.", styles['Table_Cell'])],
        [Paragraph("Selvaraju et al. [14] (2017)", styles['Table_Cell_Bold']), Paragraph("Grad-CAM Gradient Saliency", styles['Table_Cell']), Paragraph("ImageNet benchmarks", styles['Table_Cell']), Paragraph("XAI visualization", styles['Table_Cell']), Paragraph("Original method applied only to offline classification CNNs.", styles['Table_Cell'])],
        [Paragraph("Van Wagner [19] (1987)", styles['Table_Cell_Bold']), Paragraph("Canadian FWI System", styles['Table_Cell']), Paragraph("Canadian weather data", styles['Table_Cell']), Paragraph("Fire danger indices", styles['Table_Cell']), Paragraph("Meteorological only; completely decoupled from computer vision.", styles['Table_Cell'])],
        [Paragraph("Seiler & Crutzen [22] (1980)", styles['Table_Cell_Bold']), Paragraph("Stoichiometric Combustion", styles['Table_Cell']), Paragraph("Global biomass models", styles['Table_Cell']), Paragraph("Macro carbon fluxes", styles['Table_Cell']), Paragraph("Macro-scale global estimates; lacks micro-scale drone integration.", styles['Table_Cell'])],
        [Paragraph("<b>Proposed System (2026)</b>", styles['Table_Cell_Bold']), Paragraph("<b>YOLOv8 + Grad-CAM + FWI Fusion + IPCC Eq. (1)</b>", styles['Table_Cell']), Paragraph("<b>FLAME + BoWFire + Field (5.8k frames)</b>", styles['Table_Cell']), Paragraph("<b>mAP: 94.6%<br/>Prec: 94.2%<br/>Latency: 68 ms</b>", styles['Table_Cell']), Paragraph("<b>End-to-end verified; bridges vision with CO2 carbon audit.</b>", styles['Table_Cell'])],
    ]
    t2_1 = Table(t2_1_data, colWidths=[80, 85, 75, 84, 100])
    t2_1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('BACKGROUND', (0,15), (-1,15), colors.HexColor('#E8F8F5')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t2_1)
    story.append(Spacer(1, 10))

    # Table 2.2
    story.append(Paragraph("<b>Table 2.2: Comparative Positioning of the Proposed Framework</b>", styles['Table_Caption']))
    t2_2_data = [
        [Paragraph("<b>Feature / Capability</b>", styles['Table_Header']), Paragraph("<b>Traditional Optical / CNNs [1]-[7]</b>", styles['Table_Header']), Paragraph("<b>YOLO Aerial Detectors [10]-[13]</b>", styles['Table_Header']), Paragraph("<b>Proposed 5-Stage Framework</b>", styles['Table_Header'])],
        [Paragraph("Real-Time Object Detection", styles['Table_Cell_Bold']), Paragraph("No / Slow (>150 ms)", styles['Table_Cell']), Paragraph("Yes (<100 ms)", styles['Table_Cell']), Paragraph("Yes (68 ms on CPU / 18 ms GPU)", styles['Table_Cell'])],
        [Paragraph("Bounding Box Localization", styles['Table_Cell_Bold']), Paragraph("Partial / Sliding Window", styles['Table_Cell']), Paragraph("Yes (Anchor-free BBoxes)", styles['Table_Cell']), Paragraph("Yes (Flame & Smoke BBoxes)", styles['Table_Cell'])],
        [Paragraph("Explainable AI (Grad-CAM)", styles['Table_Cell_Bold']), Paragraph("None (Black-box)", styles['Table_Cell']), Paragraph("None (Black-box)", styles['Table_Cell']), Paragraph("Integrated PyTorch Gradient Saliency", styles['Table_Cell'])],
        [Paragraph("Weather Sensor Fusion", styles['Table_Cell_Bold']), Paragraph("None", styles['Table_Cell']), Paragraph("None", styles['Table_Cell']), Paragraph("Yes (Temp, Humidity, Wind -> FWI)", styles['Table_Cell'])],
        [Paragraph("False Alarm Suppression", styles['Table_Cell_Bold']), Paragraph("Poor (>20% false alarm)", styles['Table_Cell']), Paragraph("Moderate (~12% false alarm)", styles['Table_Cell']), Paragraph("High (Multi-stage corroboration)", styles['Table_Cell'])],
        [Paragraph("Carbon Emission Calculation", styles['Table_Cell_Bold']), Paragraph("None (Completely absent)", styles['Table_Cell']), Paragraph("None (Completely absent)", styles['Table_Cell']), Paragraph("Automated IPCC Eq. (1) Biome Engine", styles['Table_Cell'])],
        [Paragraph("Interactive GIS Dashboard", styles['Table_Cell_Bold']), Paragraph("No", styles['Table_Cell']), Paragraph("Basic Desktop GUI", styles['Table_Cell']), Paragraph("React 18 Leaflet GIS Command Center", styles['Table_Cell'])],
        [Paragraph("Certified Compliance Audit", styles['Table_Cell_Bold']), Paragraph("No", styles['Table_Cell']), Paragraph("No", styles['Table_Cell']), Paragraph("Cryptographically Hashed PDF/JSON", styles['Table_Cell'])],
    ]
    t2_2 = Table(t2_2_data, colWidths=[120, 95, 95, 114])
    t2_2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('BACKGROUND', (3,1), (3,-1), colors.HexColor('#EAFAF1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t2_2)
    story.append(Spacer(1, 10))

    # 2.4 Gap Analysis
    story.append(Paragraph("2.4 GAP ANALYSIS (FIVE PERSISTING VULNERABILITIES)", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_gap_intro = (
        "A rigorous synthesis of the reviewed literature exposes five critical persisting gaps that have precluded the operational "
        "deployment of computer vision systems in real-world forestry and disaster management agencies:"
    )
    story.append(Paragraph(p_gap_intro, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    gaps = [
        ("Gap 1: The 'Detection-Only' Silo and Ecological Decoupling: ",
         "The foremost vulnerability across existing computer vision literature is the strict isolation of vision models from ecological science. Deep learning papers focus exclusively on maximizing validation mAP on static benchmark splits. They provide zero computational translation into burned land surface area (hectares), biomass destroyed, or atmospheric greenhouse gas tonnage. Forest management and environmental compliance agencies cannot utilize raw bounding box coordinates to mobilize carbon credit offsets, assess ecosystem damage, or report national emissions."),
        ("Gap 2: Fragility to Outdoor Optical False Alarms: ",
         "Outdoor wilderness environments present non-stationary chromatic noise. Sunlight reflecting off mica-rich granite rocks, metallic automotive roofs on mountain highways, golden autumn deciduous foliage, dust stirred by timber transport trucks, and valley fog patches continually trigger false flame and smoke detections in purely visual models. Existing systems lack an integrated mechanism to cross-validate visual candidate detections against ambient physical atmospheric conditions."),
        ("Gap 3: Complete Neural Network Opacity (Lack of XAI): ",
         "In safety-critical disaster response, dispatching emergency suppression aircraft based solely on an uninterpretable floating-point confidence score (e.g., '0.87') introduces unacceptable operational liability. Without visual explanation heatmaps confirming that the neural network is activating on genuine combustion chemistry rather than an irrelevant background artifact, field commanders lack the confidence to authorize immediate airborne or ground interdiction."),
        ("Gap 4: Cross-Regional Biome Inflexibility: ",
         "Existing experimental studies evaluate models exclusively on local datasets (e.g., Mediterranean scrubland or California chapparal). When deployed across tropical rainforests, temperate deciduous woods, or dry savannahs, the underlying fuel dynamics, biomass density, and combustion efficiency vary by over an order of magnitude (from 20 t/ha in savannahs to 250 t/ha in tropical rainforests). A one-size-fits-all model fails catastrophically when estimating environmental consequences."),
        ("Gap 5: Absence of Automated End-to-End Operational Workflows: ",
         "Most research works produce isolated Jupyter notebook prototypes or disconnected offline Python scripts. There is a glaring lack of enterprise-grade, end-to-end platforms that seamlessly connect edge ingestion (UAV/RTSP), real-time neural inference, Explainable AI saliency, IoT weather corroboration, IPCC carbon calculations, multi-channel alerting (SMS/Email), and an interactive GIS command center into a production-hardened microservice ecosystem.")
    ]

    for g_title, g_desc in gaps:
        story.append(Paragraph(f"<b>{g_title}</b>{g_desc}", styles['Bullet_Item']))
        story.append(Spacer(1, 4))

    story.append(PageBreak())

    # =============================================================
    # CHAPTER 03: SYSTEM ANALYSIS
    # =============================================================
    story.append(Paragraph("CHAPTER 03", styles['Chapter_Title']))
    story.append(Paragraph("SYSTEM ANALYSIS", styles['Chapter_Title']))
    story.append(Spacer(1, 14))

    # 3.1 Requirement Gathering
    story.append(Paragraph("3.1 REQUIREMENT GATHERING", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_req_intro = (
        "Requirement engineering was conducted through comprehensive stakeholder interviews with forestry officers, disaster "
        "response coordinators, environmental auditors, and UAV drone pilots. The requirements are formally categorized into "
        "Functional Requirements (defining system behaviors, algorithms, and capabilities) and Non-Functional Requirements "
        "(defining performance constraints, reliability, scalability, and security Service Level Objectives)."
    )
    story.append(Paragraph(p_req_intro, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>3.1.1 Functional Requirements Specification</b>", styles['SubSection_Heading']))
    story.append(Spacer(1, 4))

    func_reqs = [
        ("FR-1: Optical & Video Ingestion Service: ", "The system shall ingest static high-resolution optical imagery (JPEG, PNG) and continuous video streams (MP4, AVI, RTSP) up to 4K resolution at 30 FPS from UAV drone payloads, stationary fire watchtower cameras, and satellite feeds."),
        ("FR-2: Real-Time Deep Learning Object Detection: ", "The system shall execute YOLOv8 convolutional inference on each ingested frame to detect, localize, and classify active flame and smoke bounding boxes, returning normalized coordinates (xmin, ymin, xmax, ymax) and class probabilities."),
        ("FR-3: Explainable AI (Grad-CAM) Saliency Generation: ", "The system shall compute real-time spatial gradient activation heatmaps via Grad-CAM hooks, generating an overlay visualization highlighting the exact pixel clusters that contributed to the fire classification decision."),
        ("FR-4: IoT Weather Telemetry Ingestion & Risk Scoring: ", "The system shall ingest meteorological telemetry (ambient temperature in °C, relative humidity in %, wind speed in km/h, and atmospheric pressure in hPa) and calculate a normalized 0 to 100 Fire Risk Index (FRI) based on Canadian FWI principles."),
        ("FR-5: Multimodal Corroboration & False-Alarm Suppression: ", "The system shall cross-validate visual detections against environmental FRI telemetry. Detections with visual confidence < 0.65 occurring during cold, humid, calm conditions (FRI < 25) shall be flagged as optical false alarms and suppressed."),
        ("FR-6: Biome-Aware Equation (1) Carbon Footprint Derivation: ", "The system shall compute burned land area (A) via calibrated camera FOV and altitude, retrieve biome combustion parameters (B, CF, Cf) across six global ecotypes, and evaluate stoichiometric greenhouse gas emissions (tonnes CO₂ equivalent) via IPCC Equation (1)."),
        ("FR-7: Tiered Severity Classification & Multi-Channel Dispatch: ", "The system shall classify verified incidents into four discrete severity tiers (Low, Medium, High, Critical) and trigger immediate automated emergency notifications across SMS, Email, audio sirens, and REST webhooks within 3 seconds."),
        ("FR-8: Interactive Web GIS Dashboard & Audit Compliance Export: ", "The system shall render active incidents on an interactive Leaflet GIS map with color-coded severity markers, real-time telemetry HUD, and generate cryptographically signed, downloadable PDF compliance audit reports.")
    ]
    for r_title, r_desc in func_reqs:
        story.append(Paragraph(f"<b>{r_title}</b>{r_desc}", styles['Bullet_Item']))
        story.append(Spacer(1, 3))

    story.append(Spacer(1, 8))

    # User Stories Table
    story.append(Paragraph("<b>Table 3.1.1: Agile User Stories & Acceptance Criteria Matrix</b>", styles['Table_Caption']))
    t_us_data = [
        [Paragraph("<b>User Story ID</b>", styles['Table_Header']), Paragraph("<b>As a... (Role)</b>", styles['Table_Header']), Paragraph("<b>I want to... (Action)</b>", styles['Table_Header']), Paragraph("<b>So that... (Benefit)</b>", styles['Table_Header']), Paragraph("<b>Acceptance Criteria</b>", styles['Table_Header'])],
        [Paragraph("US-01", styles['Table_Cell_Bold']), Paragraph("Drone Pilot", styles['Table_Cell']), Paragraph("Stream live 1080p optical footage to the edge API", styles['Table_Cell']), Paragraph("Wildfire outbreaks can be detected within seconds of ignition", styles['Table_Cell']), Paragraph("Inference latency < 100 ms; stream maintains >= 15 FPS.", styles['Table_Cell'])],
        [Paragraph("US-02", styles['Table_Cell_Bold']), Paragraph("Incident Commander", styles['Table_Cell']), Paragraph("Inspect visual Grad-CAM saliency heatmaps", styles['Table_Cell']), Paragraph("I can verify detector focus before mobilizing firefighting aircraft", styles['Table_Cell']), Paragraph("Color heatmap overlays active flames with zero artifact leakage.", styles['Table_Cell'])],
        [Paragraph("US-03", styles['Table_Cell_Bold']), Paragraph("Forest Ranger", styles['Table_Cell']), Paragraph("Suppress false alarms from sun glare and dust", styles['Table_Cell']), Paragraph("Ranger crews do not suffer alarm fatigue from bogus dispatches", styles['Table_Cell']), Paragraph("Negative control false alarm rate drops below 3.5%.", styles['Table_Cell'])],
        [Paragraph("US-04", styles['Table_Cell_Bold']), Paragraph("Carbon Auditor", styles['Table_Cell']), Paragraph("Export certified IPCC Equation (1) emission audits", styles['Table_Cell']), Paragraph("Carbon credit offsets can be claimed with legal non-repudiation", styles['Table_Cell']), Paragraph("PDF audit contains SHA-256 hash and intermediate steps.", styles['Table_Cell'])],
    ]
    t_us = Table(t_us_data, colWidths=[50, 75, 105, 95, 99])
    t_us.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_us)
    story.append(Spacer(1, 10))

    # Table 3.1
    story.append(Paragraph("<b>Table 3.1: Functional Requirements Specification Summary</b>", styles['Table_Caption']))
    t3_1_data = [
        [Paragraph("<b>Req ID</b>", styles['Table_Header']), Paragraph("<b>Module Name</b>", styles['Table_Header']), Paragraph("<b>Primary Input</b>", styles['Table_Header']), Paragraph("<b>Expected Output / Action</b>", styles['Table_Header']), Paragraph("<b>Criticality</b>", styles['Table_Header'])],
        [Paragraph("FR-1", styles['Table_Cell_Bold']), Paragraph("Ingestion Engine", styles['Table_Cell']), Paragraph("UAV RGB/Video Stream", styles['Table_Cell']), Paragraph("Normalized 640x640 frame buffers", styles['Table_Cell']), Paragraph("High", styles['Table_Cell'])],
        [Paragraph("FR-2", styles['Table_Cell_Bold']), Paragraph("YOLOv8 Vision", styles['Table_Cell']), Paragraph("Normalized Frame", styles['Table_Cell']), Paragraph("Flame/Smoke Bounding Boxes + Conf", styles['Table_Cell']), Paragraph("Critical", styles['Table_Cell'])],
        [Paragraph("FR-3", styles['Table_Cell_Bold']), Paragraph("Grad-CAM XAI", styles['Table_Cell']), Paragraph("Feature Tensor + Grads", styles['Table_Cell']), Paragraph("2D RGB Saliency Heatmap Overlay", styles['Table_Cell']), Paragraph("High", styles['Table_Cell'])],
        [Paragraph("FR-4", styles['Table_Cell_Bold']), Paragraph("Telemetry Engine", styles['Table_Cell']), Paragraph("Temp, RH, Wind Speed", styles['Table_Cell']), Paragraph("Fire Risk Index (FRI 0-100 score)", styles['Table_Cell']), Paragraph("High", styles['Table_Cell'])],
        [Paragraph("FR-5", styles['Table_Cell_Bold']), Paragraph("Sensor Fusion", styles['Table_Cell']), Paragraph("BBoxes + Weather FRI", styles['Table_Cell']), Paragraph("Corroborated Status (True/False)", styles['Table_Cell']), Paragraph("Critical", styles['Table_Cell'])],
        [Paragraph("FR-6", styles['Table_Cell_Bold']), Paragraph("Carbon Engine", styles['Table_Cell']), Paragraph("Burned Area + Biome", styles['Table_Cell']), Paragraph("Atmospheric CO2 Metric Tonnes", styles['Table_Cell']), Paragraph("Critical", styles['Table_Cell'])],
        [Paragraph("FR-7", styles['Table_Cell_Bold']), Paragraph("Alert Dispatcher", styles['Table_Cell']), Paragraph("Severity Tier + Incident", styles['Table_Cell']), Paragraph("Multi-channel SMS/Email dispatch", styles['Table_Cell']), Paragraph("High", styles['Table_Cell'])],
        [Paragraph("FR-8", styles['Table_Cell_Bold']), Paragraph("GIS Command HUD", styles['Table_Cell']), Paragraph("Incident Records", styles['Table_Cell']), Paragraph("Interactive Leaflet Map + PDF Audit", styles['Table_Cell']), Paragraph("High", styles['Table_Cell'])],
    ]
    t3_1 = Table(t3_1_data, colWidths=[45, 95, 95, 135, 54])
    t3_1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t3_1)
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>3.1.2 Non-Functional Requirements (SLOs)</b>", styles['SubSection_Heading']))
    story.append(Spacer(1, 4))

    p_nfr = (
        "Non-functional requirements govern the runtime operational constraints and system quality attributes. "
        "Table 3.2 details the targeted Service Level Objectives (SLOs) established for edge and cloud deployment."
    )
    story.append(Paragraph(p_nfr, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Table 3.2
    story.append(Paragraph("<b>Table 3.2: Non-Functional Requirements & Performance SLOs</b>", styles['Table_Caption']))
    t3_2_data = [
        [Paragraph("<b>Category</b>", styles['Table_Header']), Paragraph("<b>Metric / Parameter</b>", styles['Table_Header']), Paragraph("<b>Target Specification (SLO)</b>", styles['Table_Header']), Paragraph("<b>Empirical Verification</b>", styles['Table_Header'])],
        [Paragraph("Inference Latency", styles['Table_Cell_Bold']), Paragraph("Single-frame processing time", styles['Table_Cell']), Paragraph("< 100 ms on CPU / < 25 ms on GPU", styles['Table_Cell']), Paragraph("Achieved 68 ms (CPU) / 18 ms (GPU)", styles['Table_Cell'])],
        [Paragraph("Throughput", styles['Table_Cell_Bold']), Paragraph("Continuous video stream FPS", styles['Table_Cell']), Paragraph(">= 15 FPS continuous edge ingest", styles['Table_Cell']), Paragraph("Achieved 22.4 FPS on edge testbed", styles['Table_Cell'])],
        [Paragraph("Detection Accuracy", styles['Table_Cell_Bold']), Paragraph("Mean Average Precision mAP@50", styles['Table_Cell']), Paragraph(">= 92.0% on FLAME/BoWFire split", styles['Table_Cell']), Paragraph("Achieved 94.6% mAP@50", styles['Table_Cell'])],
        [Paragraph("False Alarm Rate", styles['Table_Cell_Bold']), Paragraph("False positive trigger percentage", styles['Table_Cell']), Paragraph("< 5.0% on negative control set", styles['Table_Cell']), Paragraph("Achieved 3.2% with sensor fusion", styles['Table_Cell'])],
        [Paragraph("System Availability", styles['Table_Cell_Bold']), Paragraph("Uptime of backend microservices", styles['Table_Cell']), Paragraph(">= 99.9% high availability", styles['Table_Cell']), Paragraph("Achieved zero crash over 72h stress", styles['Table_Cell'])],
        [Paragraph("Dispatch Latency", styles['Table_Cell_Bold']), Paragraph("Emergency notification delivery", styles['Table_Cell']), Paragraph("< 5.0 seconds from frame arrival", styles['Table_Cell']), Paragraph("Achieved 2.8 seconds end-to-end", styles['Table_Cell'])],
        [Paragraph("Security & Audit", styles['Table_Cell_Bold']), Paragraph("Tamper-proof compliance log", styles['Table_Cell']), Paragraph("SHA-256 cryptographic verification", styles['Table_Cell']), Paragraph("Integrated into PDF audit report", styles['Table_Cell'])],
    ]
    t3_2 = Table(t3_2_data, colWidths=[90, 110, 114, 110])
    t3_2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t3_2)
    story.append(Spacer(1, 10))

    # 3.2 Feasibility Study
    story.append(Paragraph("3.2 FEASIBILITY STUDY", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    feasibility_points = [
        ("1. Technical Feasibility: ",
         "The project leverages proven, state-of-the-art open-source software frameworks including PyTorch, Ultralytics YOLOv8, FastAPI, and React 18. Modern single-board computers (NVIDIA Jetson Orin Nano, Raspberry Pi 5 with AI kit) provide sufficient floating-point compute capability (20-40 TOPS) to execute quantized YOLOv8 models locally. Drone hardware protocols (MAVLink, RTSP) are thoroughly standardized. Technical feasibility is exceptionally high."),
        ("2. Operational Feasibility: ",
         "Forest rangers and incident commanders require intuitive, actionable dashboards rather than raw terminal logs. The platform features a zero-friction, user-friendly React 18 web interface with clear color-coded indicators (SAFE vs CRITICAL), one-click emergency dispatch, and automated PDF compliance reports. The system requires minimal specialized technical training for field rangers, ensuring high operational feasibility."),
        ("3. Economic Feasibility (Cost-Benefit Analysis): ",
         "Traditional aerial surveillance utilizing manned helicopters or fire-spotter airplanes incurs exorbitant operational expenditures exceeding $1,500 to $3,000 per flight hour. Conversely, autonomous electric UAV drone patrols equipped with the proposed edge software suite operate at an estimated cost of less than $15 per patrol hour. Furthermore, early containment of a single mega-fire preserves timber and ecological assets valued in tens of millions of dollars, rendering the system extraordinarily cost-effective."),
        ("4. Legal and Environmental Feasibility: ",
         "The platform operates within national civil aviation regulations (DGCA India Drone Rules 2021 / FAA Part 107) for authorized governmental and emergency operations. All calculations adhere to UNFCCC and IPCC Tier-1/Tier-2 international greenhouse gas emission reporting standards. The system enforces strict role-based access control and SHA-256 data integrity hashing, guaranteeing legal and regulatory compliance.")
    ]
    for f_title, f_desc in feasibility_points:
        story.append(Paragraph(f"<b>{f_title}</b>{f_desc}", styles['Bullet_Item']))
        story.append(Spacer(1, 4))

    story.append(Spacer(1, 6))

    # Economic Feasibility Table
    story.append(Paragraph("<b>Table 3.2.1: Economic Feasibility & Cost-Benefit Comparison (Annual Basis)</b>", styles['Table_Caption']))
    t_econ_data = [
        [Paragraph("<b>Surveillance Strategy</b>", styles['Table_Header']), Paragraph("<b>Capital Expenditure (CAPEX)</b>", styles['Table_Header']), Paragraph("<b>Operational Cost (OPEX / Hour)</b>", styles['Table_Header']), Paragraph("<b>Response Latency</b>", styles['Table_Header']), Paragraph("<b>Carbon Footprint (Surveillance)</b>", styles['Table_Header'])],
        [Paragraph("Manned Helicopter Patrols", styles['Table_Cell_Bold']), Paragraph("$1,200,000 (Aircraft purchase)", styles['Table_Cell']), Paragraph("$1,800 - $3,200 / hr (Aviation fuel)", styles['Table_Cell']), Paragraph("45 - 90 minutes", styles['Table_Cell']), Paragraph("High (~450 kg CO2 / hour flight)", styles['Table_Cell'])],
        [Paragraph("Commercial Satellite Feeds", styles['Table_Cell_Bold']), Paragraph("$250,000 (Data license / year)", styles['Table_Cell']), Paragraph("Fixed license ($20,000 / month)", styles['Table_Cell']), Paragraph("4 - 12 hours (Orbital pass)", styles['Table_Cell']), Paragraph("Negligible (Spaceborne)", styles['Table_Cell'])],
        [Paragraph("Static Ground WSN Grid", styles['Table_Cell_Bold']), Paragraph("$180,000 (1,000 sensor nodes)", styles['Table_Cell']), Paragraph("$45,000 / yr (Battery maintenance)", styles['Table_Cell']), Paragraph("1 - 3 minutes (Near node only)", styles['Table_Cell']), Paragraph("Low (Battery replacement waste)", styles['Table_Cell'])],
        [Paragraph("<b>Proposed UAV AI Fleet</b>", styles['Table_Cell_Bold']), Paragraph("<b>$18,500 (2 UAVs + Base station)</b>", styles['Table_Cell_Bold']), Paragraph("<b>$12.50 / hr (Battery electricity)</b>", styles['Table_Cell_Bold']), Paragraph("<b>< 3 minutes (Immediate dispatch)</b>", styles['Table_Cell_Bold']), Paragraph("<b>Zero Direct Operational CO2</b>", styles['Table_Cell_Bold'])],
    ]
    t_econ = Table(t_econ_data, colWidths=[90, 95, 95, 75, 69])
    t_econ.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('BACKGROUND', (0,4), (-1,4), colors.HexColor('#EAFAF1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_econ)
    story.append(Spacer(1, 10))

    # Risk Assessment Matrix Table
    story.append(Paragraph("<b>Table 3.2.2: Comprehensive Project Risk Assessment & Mitigation Matrix</b>", styles['Table_Caption']))
    t_risk_data = [
        [Paragraph("<b>Risk Category</b>", styles['Table_Header']), Paragraph("<b>Identified Operational Hazard</b>", styles['Table_Header']), Paragraph("<b>Severity</b>", styles['Table_Header']), Paragraph("<b>Likelihood</b>", styles['Table_Header']), Paragraph("<b>Engineered Mitigation Strategy</b>", styles['Table_Header'])],
        [Paragraph("Computer Vision", styles['Table_Cell_Bold']), Paragraph("False positive triggers on granite rocks / sun glare", styles['Table_Cell']), Paragraph("High", styles['Table_Cell']), Paragraph("Medium", styles['Table_Cell']), Paragraph("Multimodal sensor fusion (FWI threshold gating).", styles['Table_Cell'])],
        [Paragraph("Edge Hardware", styles['Table_Cell_Bold']), Paragraph("Thermal throttling & frame drops on edge SBC", styles['Table_Cell']), Paragraph("Medium", styles['Table_Cell']), Paragraph("High", styles['Table_Cell']), Paragraph("INT8 TensorRT quantization, active fan heatsinks.", styles['Table_Cell'])],
        [Paragraph("UAV Operations", styles['Table_Cell_Bold']), Paragraph("Loss of RF control link in rugged mountain terrain", styles['Table_Cell']), Paragraph("Critical", styles['Table_Cell']), Paragraph("Low", styles['Table_Cell']), Paragraph("Fail-safe GPS Return-to-Home (RTH) autonomous protocol.", styles['Table_Cell'])],
        [Paragraph("Network / Cloud", styles['Table_Cell_Bold']), Paragraph("Cellular blackout during remote forest patrols", styles['Table_Cell']), Paragraph("High", styles['Table_Cell']), Paragraph("Medium", styles['Table_Cell']), Paragraph("Local edge storage buffer with auto sync upon reconnect.", styles['Table_Cell'])],
    ]
    t_risk = Table(t_risk_data, colWidths=[80, 105, 50, 55, 134])
    t_risk.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_risk)
    story.append(Spacer(1, 10))

    # 3.3 System Architecture
    story.append(Paragraph("3.3 SYSTEM ARCHITECTURE", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_arch = (
        "The system architecture is engineered as a modular, loosely coupled 5-stage pipeline designed for distributed edge-cloud "
        "deployment. Optical data captured by drone or stationary cameras flows sequentially through ingestion normalization, "
        "deep learning vision inference, explainable AI verification, meteorological sensor fusion, IPCC carbon calculation, "
        "and emergency alert dispatching. Figure 3.1 illustrates the comprehensive 5-stage architecture."
    )
    story.append(Paragraph(p_arch, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Embed Figure 3.1: System Architecture
    fig3_1_path = os.path.join(assets_dir, "fig3_1_system_architecture.png")
    story.append(create_figure(
        fig3_1_path, width=420, height=225,
        fig_num_title="3.1: 5-Stage End-to-End Operational System Architecture",
        legend_text="Figure 3.1 depicts the sequential data flow from edge drone capture to deep vision, Explainable AI, weather sensor fusion, carbon calculation, and multi-channel alerting.",
        styles=styles
    ))

    story.append(Spacer(1, 10))

    # 3.4 System Requirements
    story.append(Paragraph("3.4 SYSTEM REQUIREMENTS", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>3.4.1 Database Requirements (MongoDB Schemas & Collections)</b>", styles['SubSection_Heading']))
    p_db = (
        "The system utilizes MongoDB, a distributed NoSQL document database, due to its high-throughput write performance, "
        "flexible schema support for multimodal telemetry, and native 2dsphere indexing for geospatial GIS queries. "
        "Five primary collections are implemented: "
        "(1) <b>incidents</b>: Master log of confirmed fire events with geospatial coordinates, timestamp, and containment status; "
        "(2) <b>detections</b>: Frame-by-frame inference records including bounding box coordinates, class confidence scores, and Grad-CAM asset references; "
        "(3) <b>weather_telemetry</b>: Time-series meteorological readings (temperature, humidity, wind velocity, atmospheric pressure) linked to geographic sectors; "
        "(4) <b>carbon_audits</b>: Complete IPCC combustion calculations, burned area estimates, biome parameters, and SHA-256 compliance integrity hashes; "
        "(5) <b>emergency_alerts</b>: Outbound dispatch logs tracking SMS/Email recipients, delivery timestamps, and emergency response agency acknowledgments."
    )
    story.append(Paragraph(p_db, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Detailed Data Dictionary Table
    story.append(Paragraph("<b>Table 3.4.1: Comprehensive MongoDB Data Dictionary Specification</b>", styles['Table_Caption']))
    t_dd_data = [
        [Paragraph("<b>Collection</b>", styles['Table_Header']), Paragraph("<b>Field Key</b>", styles['Table_Header']), Paragraph("<b>BSON Type</b>", styles['Table_Header']), Paragraph("<b>Indexed</b>", styles['Table_Header']), Paragraph("<b>Field Description & Validation Rules</b>", styles['Table_Header'])],
        [Paragraph("incidents", styles['Table_Cell_Bold']), Paragraph("_id", styles['Table_Cell']), Paragraph("ObjectId", styles['Table_Cell']), Paragraph("PK (Unique)", styles['Table_Cell']), Paragraph("Primary system incident identifier.", styles['Table_Cell'])],
        [Paragraph("incidents", styles['Table_Cell_Bold']), Paragraph("location", styles['Table_Cell']), Paragraph("GeoJSON Point", styles['Table_Cell']), Paragraph("2dsphere", styles['Table_Cell']), Paragraph("[longitude, latitude] geospatial query index.", styles['Table_Cell'])],
        [Paragraph("incidents", styles['Table_Cell_Bold']), Paragraph("severity", styles['Table_Cell']), Paragraph("String", styles['Table_Cell']), Paragraph("Standard Index", styles['Table_Cell']), Paragraph("Enum: ['LOW', 'MEDIUM', 'HIGH', 'CRITICAL'].", styles['Table_Cell'])],
        [Paragraph("detections", styles['Table_Cell_Bold']), Paragraph("bbox_coords", styles['Table_Cell']), Paragraph("Array<Float>", styles['Table_Cell']), Paragraph("None", styles['Table_Cell']), Paragraph("[ymin, xmin, ymax, xmax] normalized to [0,1].", styles['Table_Cell'])],
        [Paragraph("detections", styles['Table_Cell_Bold']), Paragraph("confidence", styles['Table_Cell']), Paragraph("Double", styles['Table_Cell']), Paragraph("Standard Index", styles['Table_Cell']), Paragraph("Model softmax prediction probability (0.0 to 1.0).", styles['Table_Cell'])],
        [Paragraph("carbon_audits", styles['Table_Cell_Bold']), Paragraph("co2_tonnes", styles['Table_Cell']), Paragraph("Double", styles['Table_Cell']), Paragraph("None", styles['Table_Cell']), Paragraph("Equation (1) stoichiometric derived emissions.", styles['Table_Cell'])],
        [Paragraph("carbon_audits", styles['Table_Cell_Bold']), Paragraph("sha256_hash", styles['Table_Cell']), Paragraph("String", styles['Table_Cell']), Paragraph("Unique Index", styles['Table_Cell']), Paragraph("Cryptographic audit signature for legal proof.", styles['Table_Cell'])],
    ]
    t_dd = Table(t_dd_data, colWidths=[70, 75, 65, 65, 149])
    t_dd.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_dd)
    story.append(Spacer(1, 8))

    # JSON Document Schema Example
    schema_code = (
        "// MongoDB Collection Schemas (BSON Definitions)\n"
        "// 1. Incidents Collection\n"
        "{\n"
        "  '_id': ObjectId('6719b4e101f3a2c9182d4401'),\n"
        "  'timestamp': ISODate('2026-10-24T11:45:00Z'),\n"
        "  'location': {'type': 'Point', 'coordinates': [73.7485, 18.6012]},\n"
        "  'status': 'ACTIVE', // ACTIVE | CONTAINED | ARCHIVED\n"
        "  'severity': 'CRITICAL',\n"
        "  'detection_id': ObjectId('6719b4e101f3a2c9182d4402'),\n"
        "  'carbon_audit_id': ObjectId('6719b4e101f3a2c9182d4403')\n"
        "}\n"
        "// 2. Carbon Audits Collection\n"
        "{\n"
        "  '_id': ObjectId('6719b4e101f3a2c9182d4403'),\n"
        "  'incident_id': ObjectId('6719b4e101f3a2c9182d4401'),\n"
        "  'burned_area_ha': 5.20,\n"
        "  'biome': 'Tropical Dry Forest',\n"
        "  'B_biomass_density': 180.0,\n"
        "  'CF_carbon_fraction': 0.50,\n"
        "  'Cf_combustion_factor': 0.47,\n"
        "  'co2_tonnes': 806.52,\n"
        "  'sha256_hash': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'\n"
        "}"
    )
    story.append(Table([[Paragraph(f"<font face='Courier' size='7.0'>{schema_code.replace(chr(10), '<br/>').replace(' ', '&nbsp;')}</font>", styles['Code_Snippet'])]],
                       colWidths=[PRINTABLE_WIDTH],
                       style=[('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8F9FA')),
                              ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#BDC3C7')),
                              ('TOPPADDING', (0,0), (-1,-1), 4),
                              ('BOTTOMPADDING', (0,0), (-1,-1), 4)]))
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>3.4.2 Software Requirements & Framework Choices</b>", styles['SubSection_Heading']))
    p_soft = (
        "Table 3.4 enumerates the software libraries, programming runtimes, frameworks, and deployment environments utilized "
        "across the backend, frontend, and machine learning stacks."
    )
    story.append(Paragraph(p_soft, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Table 3.4
    story.append(Paragraph("<b>Table 3.4: Software Libraries, Runtimes & Framework Choices</b>", styles['Table_Caption']))
    t3_4_data = [
        [Paragraph("<b>Component / Layer</b>", styles['Table_Header']), Paragraph("<b>Technology / Framework</b>", styles['Table_Header']), Paragraph("<b>Version</b>", styles['Table_Header']), Paragraph("<b>Technical Justification & Purpose</b>", styles['Table_Header'])],
        [Paragraph("Core Language", styles['Table_Cell_Bold']), Paragraph("Python", styles['Table_Cell']), Paragraph("3.10.x", styles['Table_Cell']), Paragraph("Primary runtime for deep learning, scientific computing, and REST APIs.", styles['Table_Cell'])],
        [Paragraph("Deep Learning", styles['Table_Cell_Bold']), Paragraph("PyTorch & Torchvision", styles['Table_Cell']), Paragraph("2.1.2", styles['Table_Cell']), Paragraph("Dynamic computation graphs, backward gradient hooks for Grad-CAM.", styles['Table_Cell'])],
        [Paragraph("Object Detection", styles['Table_Cell_Bold']), Paragraph("Ultralytics YOLOv8", styles['Table_Cell']), Paragraph("8.0.x", styles['Table_Cell']), Paragraph("State-of-the-art anchor-free real-time detection; lightweight edge export.", styles['Table_Cell'])],
        [Paragraph("Backend REST API", styles['Table_Cell_Bold']), Paragraph("FastAPI & Uvicorn", styles['Table_Cell']), Paragraph("0.109.x", styles['Table_Cell']), Paragraph("Asynchronous ASGI server, auto OpenAPI docs, sub-millisecond route latency.", styles['Table_Cell'])],
        [Paragraph("Frontend Framework", styles['Table_Cell_Bold']), Paragraph("React 18 & TypeScript", styles['Table_Cell']), Paragraph("18.3.x", styles['Table_Cell']), Paragraph("Declarative component hierarchy, strict type safety, fast Vite HMR bundling.", styles['Table_Cell'])],
        [Paragraph("Geospatial GIS", styles['Table_Cell_Bold']), Paragraph("Leaflet & React-Leaflet", styles['Table_Cell']), Paragraph("1.9.x", styles['Table_Cell']), Paragraph("Interactive tile mapping, custom SVG heat circles, incident geolocation.", styles['Table_Cell'])],
        [Paragraph("Document Engine", styles['Table_Cell_Bold']), Paragraph("ReportLab", styles['Table_Cell']), Paragraph("5.0.1", styles['Table_Cell']), Paragraph("Programmatic, pixel-perfect PDF rendering for certified compliance audits.", styles['Table_Cell'])],
    ]
    t3_4 = Table(t3_4_data, colWidths=[90, 100, 45, 189])
    t3_4.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t3_4)
    story.append(Spacer(1, 10))

    # Table 3.4.2: REST API Contracts
    story.append(Paragraph("<b>Table 3.4.2: REST API Microservice Endpoint Contracts & Routing Topologies</b>", styles['Table_Caption']))
    t3_api_data = [
        [Paragraph("<b>HTTP Method & Route</b>", styles['Table_Header']), Paragraph("<b>Subsystem Controller</b>", styles['Table_Header']), Paragraph("<b>Request Payload Schema</b>", styles['Table_Header']), Paragraph("<b>Success Response Schema</b>", styles['Table_Header']), Paragraph("<b>HTTP Status</b>", styles['Table_Header'])],
        [Paragraph("GET /api/health", styles['Table_Cell_Bold']), Paragraph("HealthController", styles['Table_Cell']), Paragraph("None (Empty query)", styles['Table_Cell']), Paragraph("{'status': 'healthy', 'gpu': True, 'uptime': 3600}", styles['Table_Cell']), Paragraph("200 OK", styles['Table_Cell_Center'])],
        [Paragraph("POST /api/detection/predict", styles['Table_Cell_Bold']), Paragraph("VisionController", styles['Table_Cell']), Paragraph("Multipart: file (image/png), biome, T, RH, W", styles['Table_Cell']), Paragraph("{'has_fire': bool, 'boxes': [...], 'co2_t': float, 'xai_b64': str}", styles['Table_Cell']), Paragraph("200 OK", styles['Table_Cell_Center'])],
        [Paragraph("POST /api/telemetry/ingest", styles['Table_Cell_Bold']), Paragraph("SensorController", styles['Table_Cell']), Paragraph("JSON: {'temp_c': float, 'humidity': float, 'wind_kmh': float}", styles['Table_Cell']), Paragraph("{'fri_score': float, 'hazard_tier': 'EXTREME'}", styles['Table_Cell']), Paragraph("201 Created", styles['Table_Cell_Center'])],
        [Paragraph("POST /api/carbon/calculate", styles['Table_Cell_Bold']), Paragraph("CarbonController", styles['Table_Cell']), Paragraph("JSON: {'burned_area_ha': float, 'biome': str}", styles['Table_Cell']), Paragraph("{'co2_tonnes': float, 'cars_equiv': float, 'scc_usd': float}", styles['Table_Cell']), Paragraph("200 OK", styles['Table_Cell_Center'])],
        [Paragraph("GET /api/incidents", styles['Table_Cell_Bold']), Paragraph("IncidentController", styles['Table_Cell']), Paragraph("Query: ?limit=50&severity=CRITICAL", styles['Table_Cell']), Paragraph("JSON Array: [{'id': str, 'coords': [...], 'severity': str}]", styles['Table_Cell']), Paragraph("200 OK", styles['Table_Cell_Center'])],
        [Paragraph("POST /api/alerts/dispatch", styles['Table_Cell_Bold']), Paragraph("AlertController", styles['Table_Cell']), Paragraph("JSON: {'incident_id': str, 'channels': ['sms','email']}", styles['Table_Cell']), Paragraph("{'delivery_status': 'SENT', 'dispatched_at': str}", styles['Table_Cell']), Paragraph("200 OK", styles['Table_Cell_Center'])],
        [Paragraph("GET /api/compliance/audit/{id}", styles['Table_Cell_Bold']), Paragraph("AuditController", styles['Table_Cell']), Paragraph("Path param: incident_id (UUIDv4)", styles['Table_Cell']), Paragraph("Binary application/pdf stream with SHA-256 header", styles['Table_Cell']), Paragraph("200 OK", styles['Table_Cell_Center'])],
        [Paragraph("POST /api/model/feedback", styles['Table_Cell_Bold']), Paragraph("RetrainController", styles['Table_Cell']), Paragraph("JSON: {'image_id': str, 'is_false_alarm': bool, 'user': str}", styles['Table_Cell']), Paragraph("{'status': 'QUEUED', 'retrain_buffer_len': 42}", styles['Table_Cell']), Paragraph("200 OK", styles['Table_Cell_Center'])],
    ]
    t3_api = Table(t3_api_data, colWidths=[85, 75, 105, 114, 45])
    t3_api.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t3_api)
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>3.4.3 Hardware Requirements & UAV Drone Specifications</b>", styles['SubSection_Heading']))
    p_hard = (
        "Table 3.3 outlines the minimum and recommended hardware specifications for the ground operations server and the onboard "
        "UAV edge computing payload."
    )
    story.append(Paragraph(p_hard, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Table 3.3
    story.append(Paragraph("<b>Table 3.3: Hardware Specifications for UAV Edge Deployment & Ground Station</b>", styles['Table_Caption']))
    t3_3_data = [
        [Paragraph("<b>Hardware Tier</b>", styles['Table_Header']), Paragraph("<b>Component / Subsystem</b>", styles['Table_Header']), Paragraph("<b>Minimum Specification</b>", styles['Table_Header']), Paragraph("<b>Recommended Specification</b>", styles['Table_Header'])],
        [Paragraph("UAV Edge Payload", styles['Table_Cell_Bold']), Paragraph("Edge AI Compute Module", styles['Table_Cell']), Paragraph("Raspberry Pi 5 (8 GB) + AI Hat", styles['Table_Cell']), Paragraph("NVIDIA Jetson Orin Nano (8 GB, 40 TOPS)", styles['Table_Cell'])],
        [Paragraph("UAV Optical Payload", styles['Table_Cell_Bold']), Paragraph("Camera Sensor & Gimbal", styles['Table_Cell']), Paragraph("12 MP 4K RGB Camera, 2-axis", styles['Table_Cell']), Paragraph("Sony IMX477 4K HDR + 3-Axis Brushless Gimbal", styles['Table_Cell'])],
        [Paragraph("UAV Airframe", styles['Table_Cell_Bold']), Paragraph("Drone Platform & Propulsion", styles['Table_Cell']), Paragraph("Quadcopter (25 min flight time)", styles['Table_Cell']), Paragraph("Hexacopter / VTOL Fixed-Wing (55 min flight time)", styles['Table_Cell'])],
        [Paragraph("Telemetry Telelink", styles['Table_Cell_Bold']), Paragraph("Wireless RF & Cellular", styles['Table_Cell']), Paragraph("2.4 GHz WiFi / 4G LTE Dongle", styles['Table_Cell']), Paragraph("Dual 5G NR + 915 MHz Long-Range MAVLink (15 km)", styles['Table_Cell'])],
        [Paragraph("Ground Workstation", styles['Table_Cell_Bold']), Paragraph("Central Command Host CPU", styles['Table_Cell']), Paragraph("Intel Core i5 (8 Cores, 16 GB)", styles['Table_Cell']), Paragraph("AMD Ryzen 7 / Intel Core i7 (16 Cores, 32 GB RAM)", styles['Table_Cell'])],
        [Paragraph("Ground Workstation", styles['Table_Cell_Bold']), Paragraph("Dedicated GPU Accelerator", styles['Table_Cell']), Paragraph("NVIDIA GTX 1660 Ti (6 GB VRAM)", styles['Table_Cell']), Paragraph("NVIDIA RTX 4070 / RTX 3080 (12 GB VRAM)", styles['Table_Cell'])],
    ]
    t3_3 = Table(t3_3_data, colWidths=[90, 100, 114, 120])
    t3_3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t3_3)
    story.append(Spacer(1, 10))

    # 3.5 Project Plan & Timeline
    story.append(Paragraph("3.5 PROJECT PLAN & TIMELINE (GANTT CHART)", styles['Section_Heading']))
    story.append(Spacer(1, 8))

    p_plan = (
        "The project was executed across eight major phases spanning July 2025 through March 2026. Table 3.5 provides the "
        "Work Breakdown Structure (WBS) with major milestone deliverables. Figure 3.2 illustrates the project timeline Gantt chart."
    )
    story.append(Paragraph(p_plan, styles['Body_Indent']))
    story.append(Spacer(1, 6))

    # Table 3.5
    story.append(Paragraph("<b>Table 3.5: Project Timeline, Work Breakdown & Deliverables</b>", styles['Table_Caption']))
    t3_5_data = [
        [Paragraph("<b>Phase</b>", styles['Table_Header']), Paragraph("<b>Activity / Milestone Description</b>", styles['Table_Header']), Paragraph("<b>Duration (Weeks)</b>", styles['Table_Header']), Paragraph("<b>Deliverables</b>", styles['Table_Header'])],
        [Paragraph("Phase 1", styles['Table_Cell_Bold']), Paragraph("Literature Survey & Problem Formulation", styles['Table_Cell']), Paragraph("Weeks 1 - 3", styles['Table_Cell']), Paragraph("Survey report on 26 papers, project charter.", styles['Table_Cell'])],
        [Paragraph("Phase 2", styles['Table_Cell_Bold']), Paragraph("Dataset Collection, Cleaning & Annotation", styles['Table_Cell']), Paragraph("Weeks 3 - 6", styles['Table_Cell']), Paragraph("Standardized FLAME/BoWFire dataset (5.8k frames).", styles['Table_Cell'])],
        [Paragraph("Phase 3", styles['Table_Cell_Bold']), Paragraph("YOLOv8 Fine-Tuning & Grad-CAM Integration", styles['Table_Cell']), Paragraph("Weeks 5 - 9", styles['Table_Cell']), Paragraph("Trained weights (best.pt), XAI saliency hooks.", styles['Table_Cell'])],
        [Paragraph("Phase 4", styles['Table_Cell_Bold']), Paragraph("IPCC Eq. (1) Carbon Engine Implementation", styles['Table_Cell']), Paragraph("Weeks 8 - 11", styles['Table_Cell']), Paragraph("Validated carbon calculation module & biomes.", styles['Table_Cell'])],
        [Paragraph("Phase 5", styles['Table_Cell_Bold']), Paragraph("Multimodal IoT Weather & Sensor Fusion", styles['Table_Cell']), Paragraph("Weeks 10 - 14", styles['Table_Cell']), Paragraph("FWI heuristic engine, false-alarm suppressor.", styles['Table_Cell'])],
        [Paragraph("Phase 6", styles['Table_Cell_Bold']), Paragraph("Full-Stack React 18 & FastAPI Integration", styles['Table_Cell']), Paragraph("Weeks 13 - 17", styles['Table_Cell']), Paragraph("Interactive web GIS dashboard, Leaflet mapping.", styles['Table_Cell'])],
        [Paragraph("Phase 7", styles['Table_Cell_Bold']), Paragraph("Automated Testing & Empirical Benchmarking", styles['Table_Cell']), Paragraph("Weeks 16 - 19", styles['Table_Cell']), Paragraph("12/12 pytest pass, benchmark performance charts.", styles['Table_Cell'])],
        [Paragraph("Phase 8", styles['Table_Cell_Bold']), Paragraph("Publication & Final Black Book Report", styles['Table_Cell']), Paragraph("Weeks 18 - 21", styles['Table_Cell']), Paragraph("Published paper (ICAI4SG), Black Book PDF.", styles['Table_Cell'])],
    ]
    t3_5 = Table(t3_5_data, colWidths=[55, 175, 75, 119])
    t3_5.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F2F4F4')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#BDC3C7')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t3_5)
    story.append(Spacer(1, 8))

    # Embed Figure 3.2: Project Gantt Chart
    fig3_2_path = os.path.join(assets_dir, "fig3_2_project_gantt.png")
    story.append(create_figure(
        fig3_2_path, width=420, height=205,
        fig_num_title="3.2: Project Timeline & Implementation Gantt Chart (Weeks 1 to 21)",
        legend_text="Figure 3.2 illustrates the project schedule across eight development phases spanning theoretical formulation to empirical deployment.",
        styles=styles
    ))

    story.append(PageBreak())

    return story
