# SurakshaGrid AI — One-Page Project Brief (1M1B Submission)

**Student Name:** Surya Bhadauriya  
**Project Name:** SurakshaGrid AI (`सुरक्षाग्रिड AI`)  
**Domain:** Energy / Climate-Resilient Rural Infrastructure (SDG 7, 9, 11, 12, 13)  
**Target Region:** Orai, Shekhpura Bujurg, Malpura (Malakpura), Jalaun District, Uttar Pradesh  
**Hardware Logic Simulation:** [Wokwi ESP32 Simulation](https://wokwi.com/projects/481829790729222145)  
**Live App URL:** `[Paste your Vercel URL after deploying]`

---

## 1. The Problem
India's national electricity generation deficit has dropped to near zero (~0.03%), yet rural areas still face long outages because **last-mile distribution transformers overheat and burn out** from sustained overload, 3-phase imbalance, and delayed maintenance (cited by CEA & NITI Aayog). When a village transformer fails, local linemen often find out only after residents lose power—interrupting drinking water supply, clinics, schools, shops, and irrigation.

## 2. Target User
- **Primary User:** Rural lineman / junior electricity technician (needs a Hindi-first Android web tool: which transformer is stressed, why, and what action to take—no complex English charts).
- **Secondary Users:** DISCOM feeder supervisor and village/panchayat representative.

## 3. Solution & 5 Working Features
**SurakshaGrid AI** turns passive monitoring into **active load protection + field repair closure**:
1. **Hindi-First Transformer Health Monitor:** Priority-ranked list (`High Risk / Warning / Normal`) across 8 Orai–Jalaun feeders with instant `हिंदी / English` toggle and live trend charts.
2. **Real ML Risk Scoring & Prioritized Alert Feed:** Classifies transformer stress using a `scikit-learn` Random Forest model and explains the fault in plain Hindi & English.
3. **Automatic Non-Critical Load Protection Simulator (+ Wokwi ESP32):** If dangerous overload (`>=100%` load or `>=55°C` oil temp) persists for `3 seconds`, the relay isolates **only non-critical load** (e.g., agricultural irrigation motors) while keeping **critical load ON** (drinking water, clinics, homes), restoring only after a `5-second` safe cooldown.
4. **Lineman Repair & Audit Workflow:** Linemen update alerts step-by-step (`Start Visit → Issue Found → Repaired / Escalated`) with timestamps and notes stored in the database.
5. **Orai–Jalaun Outage & Priority Map:** Interactive Leaflet/OpenStreetMap view filtered by High Risk, Warning, or Isolated Load.

## 4. AI & Data Approach (Verified Metrics)
- **Training Dataset:** Kaggle *AI Transformer Monitoring* (`sreshta140/ai-transformer-monitoring`) — `18,994` active merged 15-minute sensor rows (`2,119` real alarm/trip events).
- **Evaluation:** **80/20 Day-Grouped Holdout Split** (`3,696` unseen-day test rows) with oil-level (`OLI`) excluded from inputs to prevent leakage.
- **Random Forest Results:** **85.69% Accuracy**, **97.49% Recall** (caught 428/439 real alarms), **45.24% Precision**, **0.9503 ROC-AUC**.
- **Safety Separation:** Emergency relay cutoffs use deterministic local edge rules so protection never depends on internet or cloud availability.

## 5. Prototype Screenshots & Field Validation *(Complete Before Final Submission)*
- **Live Web App Screenshots:** `[Insert 2-3 screenshots from your deployed Vercel link on phone/browser]`
- **Local Field Feedback (Orai / Shekhpura Bujurg):**
  - `[Interview 1 — Local Electrician/Lineman Name & Quote: e.g., how long transformer repair takes and what Hindi alert helps most]`
  - `[Interview 2 — Village Resident/Shopkeeper/Farmer Quote]`

## 6. Expected Impact, Limitations & Next Steps
- **Expected Impact:** Faster lineman dispatch, fewer transformer burnouts, uninterrupted critical village supply, and lower diesel-generator backup emissions (SDGs 7, 9, 11, 12, 13). *(Measured field impact to be recorded during pilot.)*
- **Honest Limitations:** Current live demo uses controlled simulation telemetry plus real Kaggle dataset replay; real `11 kV / 433 V` deployment requires certified relays, qualified installation, and DISCOM approval.
- **Next Steps:** Complete 3–5 local electrician interviews in Orai/Jalaun, deploy supervised 30-day pilot on one permitted transformer, and add offline Hindi SMS/voice alerts.
