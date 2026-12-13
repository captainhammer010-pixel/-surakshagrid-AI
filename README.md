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

## 3. Machine Learning Model & Evaluation

- **Dataset:** *AI Transformer Monitoring* (`sreshta140/ai-transformer-monitoring` on Kaggle), 15-minute IoT telemetry from a 3-phase `11 / 0.4 kV` distribution transformer (June 25, 2019 – April 14, 2020).
- **Cleaned Merged Dataset:** `18,994` active energized readings (`2,119` hardware alarm/trip events = `11.16%`).
- **Leakage Prevention:** Hardware alarm flags (`OTI_A`, `OTI_T`, `MOG_A`) and Oil Level (`OLI`, which directly triggers `MOG_A`) were excluded from input features so the model learns from electrical and thermal signals (`load_pct`, `oil_temp_c`, `ambient_temp_c`, `thermal_rise_c`, `avg_voltage_v`, `voltage_deviation_pct`, `voltage_imbalance_pct`, `current_imbalance_pct`, `neutral_current_a`, `power_factor`).
- **Validation Strategy:** **80/20 Day-Grouped Split** (`15,298` train rows / `3,696` held-out test rows from completely separate days) so adjacent 15-minute timestamps cannot leak between train and test.

| Model (Day-Grouped Holdout) | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| **Random Forest** (`n=25, max_depth=7, balanced`) | **85.69%** | 45.24% | **97.49%** | 0.6181 | **0.9503** |
| **Logistic Regression** (`balanced`) | 80.95% | 38.07% | 96.36% | 0.5458 | 0.9061 |

*Why prioritize recall (`97.49%`)?* With `class_weight="balanced"` and oil-level (`OLI`) intentionally withheld, the model catches `428 / 439` real alarm events on unseen test days while flagging borderline stressed days for inspection. Instant `>=100%` emergency protection uses deterministic local relay rules rather than waiting on cloud inference.

**Top Feature Importances (Random Forest):**  
`avg_voltage_v` (`28.29%`), `voltage_deviation_pct` (`20.68%`), `voltage_imbalance_pct` (`15.54%`), `current_imbalance_pct` (`9.93%`), `oil_temp_c` (`5.55%`), `ambient_temp_c` (`4.96%`), `thermal_rise_c` (`4.88%`), `load_pct` (`4.37%`).

---

## 4. Running Locally

```powershell
# 1. Create/activate virtual environment & install dependencies
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 2. (Optional) Re-train ML model from raw Kaggle CSVs
python ml/train_model.py

# 3. Run automated verification tests
pytest -v tests/test_api.py

# 4. Start FastAPI + Frontend server
uvicorn api.index:app --reload --port 8000
```

Open `http://127.0.0.1:8000` in a desktop or mobile browser.

---

## 5. Serverless Deployment (Vercel)

The repository is configured for single-project deployment on Vercel via `vercel.json` and `.vercelignore`:
- Static frontend files (`public/`) are served directly from Vercel CDN.
- API requests (`/api/*`) route to the FastAPI serverless handler (`api/index.py`) using lightweight pure-Python ML inference (`api/model_artifact.json`, `89.8 KB`).
- **Database Note:** When running on Vercel serverless without an external PostgreSQL URI, SQLite is initialized in `/tmp/surakshagrid.db` per container lifecycle (and can be reset anytime via the UI `Reset` button). Connecting an external PostgreSQL database in `api/db.py` enables persistent multi-user cloud storage.

---

## 6. Limitations & Roadmap

- **Field Pilot:** Current live feeds represent controlled simulation plus real Kaggle dataset replay. Next step is a supervised 30-day pilot on a permitted `11 / 0.4 kV` transformer in Jalaun district with certified electrician oversight.
- **Local Field Discovery:** Conducting feedback sessions with linemen and residents in Orai and Shekhpura Bujurg to refine Hindi alert wording and dispatch priority rules.
- **Offline Alerting:** Planned GSM/4G (`SIM800L` / `SIM7600`) integration for Hindi SMS and voice alerts in low-connectivity rural pockets.
