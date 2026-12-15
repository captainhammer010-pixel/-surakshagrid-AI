"""
SurakshaGrid AI — FastAPI Backend & ML Inference API.

Serves both local development (with static frontend mount) and Vercel serverless (/api/*).
"""
from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from api import db
from api.ml_engine import assess_transformer_risk, load_artifact


@asynccontextmanager
async def lifespan(_: FastAPI):
    db.init_db(force_reset=False)
    yield


app = FastAPI(
    title="SurakshaGrid AI API",
    description="Hindi-first rural transformer protection, ML risk scoring, and lineman workflow API.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TelemetryInput(BaseModel):
    transformer_id: str = Field(..., min_length=2, max_length=40)
    load_pct: float = Field(..., ge=0.0, le=200.0)
    oil_temp_c: float = Field(..., ge=0.0, le=150.0)
    ambient_temp_c: float = Field(33.0, ge=0.0, le=65.0)
    oil_level_pct: float = Field(72.0, ge=0.0, le=100.0)
    avg_voltage_v: float = Field(228.0, ge=80.0, le=300.0)
    voltage_imbalance_pct: float = Field(2.0, ge=0.0, le=40.0)
    current_imbalance_pct: float = Field(15.0, ge=0.0, le=200.0)
    neutral_current_a: float = Field(14.0, ge=0.0, le=200.0)
    power_factor: float = Field(0.96, ge=0.0, le=1.0)
    source: str = Field("controlled_simulation", max_length=50)


class PredictRiskInput(BaseModel):
    load_pct: float = Field(..., ge=0.0, le=200.0)
    oil_temp_c: float = Field(..., ge=0.0, le=150.0)
    ambient_temp_c: float = Field(33.0, ge=0.0, le=65.0)
    avg_voltage_v: float = Field(228.0, ge=80.0, le=300.0)
    voltage_imbalance_pct: float = Field(2.0, ge=0.0, le=40.0)
    current_imbalance_pct: float = Field(15.0, ge=0.0, le=200.0)
    neutral_current_a: float = Field(14.0, ge=0.0, le=200.0)
    power_factor: float = Field(0.96, ge=0.0, le=1.0)


class ProtectionSimInput(BaseModel):
    transformer_id: str = Field(..., min_length=2, max_length=40)
    load_pct: float = Field(..., ge=0.0, le=200.0)
    oil_temp_c: float = Field(..., ge=0.0, le=150.0)
    sustained_danger_sec: float = Field(0.0, ge=0.0, le=600.0)
    safe_cooldown_sec: float = Field(0.0, ge=0.0, le=600.0)
    avg_voltage_v: float = Field(220.0, ge=80.0, le=300.0)


class AlertActionInput(BaseModel):
    action_type: Literal["VISIT_STARTED", "ISSUE_FOUND", "REPAIRED", "ESCALATED", "CLOSED"]
    actor_name: str = Field("Ramesh Kumar (Lineman)", min_length=2, max_length=80)
    notes: str = Field("", max_length=400)


# Ensure DB exists even if serverless cold-start invokes route directly without lifespan
db.init_db(force_reset=False)


@app.get("/api/health")
def health():
    return {
        "ok": True,
        "service": "SurakshaGrid AI",
        "region": "Orai, Jalaun District, Uttar Pradesh",
        "storage": "postgresql" if db.is_postgres() else "sqlite",
        "wokwi_url": "https://wokwi.com/projects/481829790729222145",
    }


@app.get("/api/transformers")
def get_transformers():
    items = db.list_transformers()
    summary = {
        "total": len(items),
        "high_risk": sum(1 for x in items if x.get("status") == "HIGH_RISK"),
        "warning": sum(1 for x in items if x.get("status") == "WARNING"),
        "normal": sum(1 for x in items if x.get("status") == "NORMAL"),
        "isolated_count": sum(1 for x in items if x.get("non_critical_load_on") == 0),
    }
    return {"summary": summary, "transformers": items}


@app.get("/api/transformers/{transformer_id}")
def get_transformer(transformer_id: str):
    detail = db.get_transformer_detail(transformer_id)
    if not detail:
        raise HTTPException(status_code=404, detail="Transformer not found")
    return detail


@app.post("/api/telemetry")
def post_telemetry(payload: TelemetryInput):
    res = db.record_telemetry_and_assess(
        transformer_id=payload.transformer_id,
        load_pct=payload.load_pct,
        oil_temp_c=payload.oil_temp_c,
        ambient_temp_c=payload.ambient_temp_c,
        oil_level_pct=payload.oil_level_pct,
        avg_voltage_v=payload.avg_voltage_v,
        voltage_imbalance_pct=payload.voltage_imbalance_pct,
        current_imbalance_pct=payload.current_imbalance_pct,
        neutral_current_a=payload.neutral_current_a,
        power_factor=payload.power_factor,
        source=payload.source,
    )
    if not res:
        raise HTTPException(status_code=404, detail="Transformer not found")
    return res


@app.post("/api/predict-risk")
def post_predict_risk(payload: PredictRiskInput):
    return assess_transformer_risk(
        load_pct=payload.load_pct,
        oil_temp_c=payload.oil_temp_c,
        ambient_temp_c=payload.ambient_temp_c,
        avg_voltage_v=payload.avg_voltage_v,
        voltage_imbalance_pct=payload.voltage_imbalance_pct,
        current_imbalance_pct=payload.current_imbalance_pct,
        neutral_current_a=payload.neutral_current_a,
        power_factor=payload.power_factor,
    )


@app.post("/api/protection/simulate")
def post_protection_simulate(payload: ProtectionSimInput):
    res = db.apply_protection_step(
        transformer_id=payload.transformer_id,
        load_pct=payload.load_pct,
        oil_temp_c=payload.oil_temp_c,
        sustained_danger_sec=payload.sustained_danger_sec,
        safe_cooldown_sec=payload.safe_cooldown_sec,
        avg_voltage_v=payload.avg_voltage_v,
    )
    if not res:
        raise HTTPException(status_code=404, detail="Transformer not found")
    return res


@app.get("/api/alerts")
def get_alerts(
    status: str = Query("ALL"),
    severity: str = Query("ALL"),
):
    return {"alerts": db.list_alerts(status_filter=status, severity_filter=severity)}


@app.post("/api/alerts/{alert_id}/action")
def post_alert_action(alert_id: int, payload: AlertActionInput):
    try:
        res = db.update_alert_workflow(
            alert_id=alert_id,
            action_type=payload.action_type,
            actor_name=payload.actor_name.strip(),
            notes=payload.notes.strip() or f"Marked {payload.action_type}",
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not res:
        raise HTTPException(status_code=404, detail="Alert not found")
    return res


@app.get("/api/actions")
def get_actions(limit: int = Query(30, ge=1, le=100)):
    return {"actions": db.list_recent_actions(limit=limit)}


@app.get("/api/model-info")
def get_model_info():
    artifact = load_artifact()
    return {
        "metrics": artifact["metrics"],
        "kaggle_samples": artifact["kaggle_replay_samples"],
    }


@app.post("/api/kaggle-replay/{transformer_id}")
def replay_kaggle_sample(transformer_id: str, sample_index: int = Query(0, ge=0)):
    artifact = load_artifact()
    samples = artifact["kaggle_replay_samples"]
    if not samples:
        raise HTTPException(status_code=404, detail="No replay samples available")
    row = samples[sample_index % len(samples)]
    res = db.record_telemetry_and_assess(
        transformer_id=transformer_id,
        load_pct=row["load_pct"],
        oil_temp_c=row["oil_temp_c"],
        ambient_temp_c=row["ambient_temp_c"],
        avg_voltage_v=row["avg_voltage_v"],
        voltage_imbalance_pct=row["voltage_imbalance_pct"],
        current_imbalance_pct=row["current_imbalance_pct"],
        neutral_current_a=row["neutral_current_a"],
        power_factor=row["power_factor"],
        source=f"kaggle_replay ({row['timestamp']})",
    )
    if not res:
        raise HTTPException(status_code=404, detail="Transformer not found")
    return {
        "kaggle_row": row,
        "assessment": res,
    }


@app.post("/api/demo/reset")
def reset_demo():
    db.init_db(force_reset=True)
    return {"ok": True, "message": "Demo database reset to initial Orai/Jalaun state."}


# Locally serve the static frontend from ./public/ so `uvicorn api.index:app` works out of the box.
# On Vercel, Vercel CDN serves ./public/ directly and routes /api/* here.
if not os.environ.get("VERCEL"):
    public_dir = Path(__file__).resolve().parent.parent / "public"
    if public_dir.exists():
        app.mount("/", StaticFiles(directory=str(public_dir), html=True), name="public")
