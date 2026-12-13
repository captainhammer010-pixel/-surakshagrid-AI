# SurakshaGrid AI — सुरक्षाग्रिड AI

**Hindi-first Rural Distribution Transformer Protection, AI Risk Scoring, and Lineman Action System**  
*Target Region: Orai, Shekhpura Bujurg, Malpura (Malakpura), and neighboring feeders in Jalaun District, Uttar Pradesh*

> **Safety & Simulation Notice:** This repository is a **controlled low-voltage simulation and field-workflow prototype**. The ML models are trained on a real public distribution-transformer dataset, while live app telemetry represents controlled simulation feeds. Deploying automatic load switching on live `11 kV / 433 V` utility transformers requires certified relays/contactors, qualified electrical engineers, and DISCOM approval.

---

## 1. Problem & Differentiation

India's national electricity generation deficit has dropped to near zero (~0.03%), yet rural feeders continue to suffer outages caused by **last-mile distribution transformer (DT) overloads, phase imbalance, overheating, and delayed maintenance** (as highlighted by CEA and NITI Aayog DT failure studies).

Existing monitoring products are mostly expensive, English-only, engineer-facing dashboards that send passive alerts. **SurakshaGrid AI** closes the field loop for the **rural lineman**:
1. **Detect** dangerous stress early using a real ML model trained on distribution-transformer telemetry.
2. **Alert** the lineman in simple **Hindi + English** with priority ranking and clear actions.
3. **Protect** the transformer locally during sustained overload (`>=100%` load or `>=55°C` for `3s`) by isolating **only non-critical loads** (e.g., agricultural irrigation/decorative lighting) while keeping **critical loads** (drinking water pumps, health sub-centres, essential homes) **ON**, restoring only after a `5s` safe cooldown.
4. **Track Repair** end-to-end (`Start Visit → Issue Found → Repaired / Escalated → Closed`) with persistent audit logs.
5. **Map Priority** across Orai–Jalaun villages using Leaflet + OpenStreetMap.

---

## 2. Architecture

```text
Kaggle Real DT Dataset (18,994 active merged readings)
        │
        ▼  ml/train_model.py (80/20 Day-Grouped Split, zero-leakage)
        ├── ml/artifacts/*.joblib  (scikit-learn RF + LogisticRegression)
        └── api/model_artifact.json (89.8 KB pure-Python tree/weight export)
                │
                ▼
FastAPI Backend (api/index.py) + SQLite Persistence (api/db.py)
  ├── GET  /api/transformers          (Feature 1: Priority-sorted Orai/Jalaun feeders)
  ├── POST /api/predict-risk          (Feature 2: Real ML risk scoring + Hindi reason)
  ├── POST /api/protection/simulate   (Feature 3: 3s trip delay + 5s cooldown restore)
  ├── POST /api/alerts/{id}/action    (Feature 4: Lineman repair workflow + audit log)
  ├── POST /api/kaggle-replay/{id}    (Live replay of real 2019–2020 Kaggle sensor rows)
  └── GET  /api/model-info            (Live dataset & held-out evaluation report)
                │
                ▼
Mobile-First Hindi/English Web App (public/index.html, styles.css, app.js)
  + Hardware Logic Demo: Wokwi ESP32 (https://wokwi.com/projects/481829790729222145)
```

### Why Pure-Python Inference (`api/ml_engine.py`)?
To keep Vercel Python serverless deployments lightweight, fast, and under bundle limits, `ml/train_model.py` exports the exact trained scikit-learn `RandomForestClassifier` decision trees and `LogisticRegression` scaler/weights into `api/model_artifact.json` (`89.8 KB`). `tests/test_api.py` verifies prediction parity against `scikit-learn` within `< 1e-4`.

---

## 3. ML Model & Data Report (No Fake Numbers)

- **Dataset:** *AI Transformer Monitoring* (`sreshta140/ai-transformer-monitoring` on Kaggle), real 15-minute IoT telemetry from a 3-phase `11 / 0.4 kV` distribution transformer (June 25, 2019 – April 14, 2020).
- **Cleaned Merged Dataset:** `18,994` active energized readings (`2,119` hardware alarm/trip events = `11.16%`).
- **Leakage Prevention:** Hardware alarm flags (`OTI_A`, `OTI_T`, `MOG_A`) and Oil Level (`OLI`, which directly trips `MOG_A`) were **excluded** from input features so the model learns from electrical & thermal signals (`load_pct`, `oil_temp_c`, `ambient_temp_c`, `thermal_rise_c`, `avg_voltage_v`, `voltage_deviation_pct`, `voltage_imbalance_pct`, `current_imbalance_pct`, `neutral_current_a`, `power_factor`).
- **Validation Strategy:** **80/20 Day-Grouped Split** (`15,298` train rows / `3,696` held-out test rows from completely separate days) so adjacent 15-minute timestamps cannot leak between train and test.

| Model (Day-Grouped Holdout) | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| **Random Forest** (`n=25, max_depth=7, balanced`) | **85.69%** | 45.24% | **97.49%** | 0.6181 | **0.9503** |
| **Logistic Regression** (`balanced`) | 80.95% | 38.07% | 96.36% | 0.5458 | 0.9061 |

*Why is recall 97.5% while precision is 45.2%?* With `class_weight="balanced"` and oil-level (`OLI`) intentionally withheld, the model prioritizes catching almost every real alarm (`428 / 439` in held-out days) while flagging stressed borderline days as warnings. In production, deterministic safety relays handle instant `>=100%` cutoff while ML ranks feeder inspection priority.

**Top Feature Importances (Random Forest):**  
`avg_voltage_v` (`28.29%`), `voltage_deviation_pct` (`20.68%`), `voltage_imbalance_pct` (`15.54%`), `current_imbalance_pct` (`9.93%`), `oil_temp_c` (`5.55%`), `ambient_temp_c` (`4.96%`), `thermal_rise_c` (`4.88%`), `load_pct` (`4.37%`).

---

## 4. How to Run Locally

```powershell
# 1. Activate virtual environment
.\.venv\Scripts\Activate.ps1

# 2. (Optional) Re-train ML model from raw Kaggle CSVs
python ml/train_model.py

# 3. Run automated verification tests
pytest -v tests/test_api.py

# 4. Start live FastAPI + Frontend server
uvicorn api.index:app --reload --port 8000
```
Open **http://127.0.0.1:8000** in your browser (or mobile responsive view).

---

## 5. How to Deploy to Vercel (Free Public URL)

1. Upload this project folder (excluding `.venv/`, `ml/raw_data/`, `ml/artifacts/`, `data/*.db`—already listed in `.vercelignore`) to a **GitHub** repository.
2. Go to **https://vercel.com** → **Add New Project** → Import your GitHub repository.
3. Keep default settings (Vercel auto-detects `vercel.json`, `public/`, and `api/index.py` with `requirements.txt`) and click **Deploy**.
4. Test your live public URL in **Incognito mode** on both laptop and phone.

*(Note: On Vercel serverless without an external PostgreSQL database, SQLite runs in `/tmp/surakshagrid.db` and resets on serverless cold starts. For permanent multi-user cloud persistence, connect a Supabase PostgreSQL URI in `api/db.py`.)*

---

## 6. Known Limitations & Next Steps

- **Field Validation:** Current app telemetry is simulated (plus real Kaggle replay); next step is a supervised 30-day pilot on one `11/0.4 kV` transformer in Jalaun district with certified electrician oversight.
- **Lineman Interviews:** Pending local field interviews in Orai / Shekhpura Bujurg to refine Hindi phrasing and priority rules.
- **Offline SMS / Voice Alerts:** Planned integration with GSM/4G module (`SIM800L` / `SIM7600`) for low-connectivity villages.
