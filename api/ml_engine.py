"""
Zero-dependency pure-Python inference engine for SurakshaGrid AI.

Loads the exact trained Random Forest + Logistic Regression weights exported
from scikit-learn (ml/train_model.py) in api/model_artifact.json, plus
deterministic safety thresholds for emergency non-critical load protection.
"""
from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path
from typing import Any

ARTIFACT_PATH = Path(__file__).resolve().parent / "model_artifact.json"


@lru_cache(maxsize=1)
def load_artifact() -> dict[str, Any]:
    with open(ARTIFACT_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _walk_tree(tree: dict[str, Any], features: list[float]) -> float:
    node = 0
    children_left = tree["children_left"]
    children_right = tree["children_right"]
    feat_idx = tree["feature"]
    thresholds = tree["threshold"]
    prob_pos = tree["prob_pos"]

    while children_left[node] != -1:
        f = feat_idx[node]
        if features[f] <= thresholds[node]:
            node = children_left[node]
        else:
            node = children_right[node]
    return float(prob_pos[node])


def predict_rf_proba(feature_vec: list[float]) -> float:
    artifact = load_artifact()
    trees = artifact["random_forest"]["trees"]
    probs = [_walk_tree(t, feature_vec) for t in trees]
    return sum(probs) / len(probs)


def predict_logreg_proba(feature_vec: list[float]) -> float:
    artifact = load_artifact()
    lr = artifact["logreg"]
    z = lr["intercept"]
    for x, mu, sc, w in zip(feature_vec, lr["scaler_mean"], lr["scaler_scale"], lr["coef"]):
        z += ((x - mu) / (sc if sc != 0 else 1.0)) * w
    z = max(min(z, 30.0), -30.0)
    return 1.0 / (1.0 + math.exp(-z))


def build_feature_vector(
    load_pct: float,
    oil_temp_c: float,
    ambient_temp_c: float,
    avg_voltage_v: float,
    voltage_imbalance_pct: float,
    current_imbalance_pct: float,
    neutral_current_a: float,
    power_factor: float,
) -> tuple[list[float], dict[str, float]]:
    thermal_rise_c = oil_temp_c - ambient_temp_c
    voltage_deviation_pct = abs(avg_voltage_v - 230.0) / 230.0 * 100.0
    derived = {
        "load_pct": round(float(load_pct), 2),
        "oil_temp_c": round(float(oil_temp_c), 2),
        "ambient_temp_c": round(float(ambient_temp_c), 2),
        "thermal_rise_c": round(float(thermal_rise_c), 2),
        "avg_voltage_v": round(float(avg_voltage_v), 2),
        "voltage_deviation_pct": round(float(voltage_deviation_pct), 2),
        "voltage_imbalance_pct": round(float(voltage_imbalance_pct), 2),
        "current_imbalance_pct": round(float(current_imbalance_pct), 2),
        "neutral_current_a": round(float(neutral_current_a), 2),
        "power_factor": round(float(power_factor), 3),
    }
    vec = [
        derived["load_pct"],
        derived["oil_temp_c"],
        derived["ambient_temp_c"],
        derived["thermal_rise_c"],
        derived["avg_voltage_v"],
        derived["voltage_deviation_pct"],
        derived["voltage_imbalance_pct"],
        derived["current_imbalance_pct"],
        derived["neutral_current_a"],
        derived["power_factor"],
    ]
    return vec, derived


def assess_transformer_risk(
    load_pct: float,
    oil_temp_c: float,
    ambient_temp_c: float = 32.0,
    avg_voltage_v: float = 230.0,
    voltage_imbalance_pct: float = 1.5,
    current_imbalance_pct: float = 12.0,
    neutral_current_a: float = 14.0,
    power_factor: float = 0.96,
) -> dict[str, Any]:
    """
    Combines real ML risk scoring (Random Forest + Logistic Regression trained on
    the Kaggle Distributed Transformer Monitoring dataset) with deterministic
    rural protection rules for safety-critical thresholds.
    """
    vec, derived = build_feature_vector(
        load_pct=load_pct,
        oil_temp_c=oil_temp_c,
        ambient_temp_c=ambient_temp_c,
        avg_voltage_v=avg_voltage_v,
        voltage_imbalance_pct=voltage_imbalance_pct,
        current_imbalance_pct=current_imbalance_pct,
        neutral_current_a=neutral_current_a,
        power_factor=power_factor,
    )

    rf_prob = predict_rf_proba(vec)
    lr_prob = predict_logreg_proba(vec)

    # Compute transparent hybrid risk score (0-100):
    # - Real ML probability captures multi-feature voltage/imbalance/thermal patterns
    # - Deterministic stress score ensures extreme overload (>=100%) or oil temp (>=55 C) always triggers protection
    load_stress = min(max((load_pct - 50.0) / 60.0, 0.0), 1.0)
    temp_stress = min(max((oil_temp_c - 32.0) / 28.0, 0.0), 1.0)
    vdev_stress = min(max(derived["voltage_deviation_pct"] / 18.0, 0.0), 1.0)
    rule_score = 0.50 * load_stress + 0.35 * temp_stress + 0.15 * vdev_stress

    risk_score = round(max(rf_prob * 100.0, rule_score * 100.0), 1)
    risk_score = min(max(risk_score, 0.0), 100.0)

    # Determine status + plain-language Hindi & English reasons
    reasons_en: list[str] = []
    reasons_hi: list[str] = []

    if load_pct >= 100.0:
        reasons_en.append(f"Critical overload ({load_pct:.0f}% rated load)")
        reasons_hi.append(f"खतरनाक ओवरलोड ({load_pct:.0f}% भार)")
    elif load_pct >= 80.0:
        reasons_en.append(f"High load ({load_pct:.0f}% rated load)")
        reasons_hi.append(f"अधिक भार ({load_pct:.0f}% भार)")

    if oil_temp_c >= 55.0:
        reasons_en.append(f"Oil overheating ({oil_temp_c:.1f}°C)")
        reasons_hi.append(f"तेल अत्यधिक गर्म ({oil_temp_c:.1f}°C)")
    elif oil_temp_c >= 45.0:
        reasons_en.append(f"Rising oil temperature ({oil_temp_c:.1f}°C)")
        reasons_hi.append(f"तेल का तापमान बढ़ रहा है ({oil_temp_c:.1f}°C)")

    if derived["voltage_deviation_pct"] >= 10.0:
        reasons_en.append(f"Abnormal voltage ({avg_voltage_v:.0f} V)")
        reasons_hi.append(f"वोल्टेज में भारी उतार-चढ़ाव ({avg_voltage_v:.0f} V)")

    if voltage_imbalance_pct >= 5.0 or current_imbalance_pct >= 45.0:
        reasons_en.append("3-phase load imbalance")
        reasons_hi.append("तीन-फेज लोड असंतुलन")

    if load_pct >= 100.0 or oil_temp_c >= 55.0:
        status = "HIGH_RISK"
    elif (
        load_pct >= 80.0
        or oil_temp_c >= 45.0
        or derived["voltage_deviation_pct"] >= 12.0
        or (rf_prob >= 0.72 and (load_pct >= 72.0 or oil_temp_c >= 38.0 or derived["voltage_deviation_pct"] >= 8.0))
    ):
        status = "HIGH_RISK" if (rf_prob >= 0.82 and (load_pct >= 88.0 or oil_temp_c >= 48.0)) else "WARNING"
    elif rf_prob >= 0.55:
        status = "WARNING"
    else:
        status = "NORMAL"

    if not reasons_en:
        if status == "NORMAL":
            reasons_en.append("Load, temperature, and voltage within safe range")
            reasons_hi.append("भार, तापमान और वोल्टेज सुरक्षित सीमा में हैं")
        else:
            reasons_en.append("Multi-sensor anomaly pattern flagged by AI model")
            reasons_hi.append("AI मॉडल ने असामान्य सेंसर पैटर्न पकड़ा है")

    if status == "HIGH_RISK":
        rec_en = "Inspect within 30 min. Non-critical load isolation recommended if sustained."
        rec_hi = "30 मिनट में जांच करें। लगातार ओवरलोड पर गैर-जरूरी लोड अलग करें।"
    elif status == "WARNING":
        rec_en = "Inspect today. Check phase balance, loose LT lugs, and oil level."
        rec_hi = "आज जांच करें। फेज संतुलन, ढीले कनेक्शन और तेल स्तर देखें।"
    else:
        rec_en = "No action required. Continue normal monitoring."
        rec_hi = "कोई कार्रवाई आवश्यक नहीं। सामान्य निगरानी जारी रखें।"

    return {
        "status": status,
        "risk_score": risk_score,
        "ml_rf_probability": round(rf_prob * 100.0, 1),
        "ml_lr_probability": round(lr_prob * 100.0, 1),
        "issue_en": "; ".join(reasons_en),
        "issue_hi": "। ".join(reasons_hi),
        "recommended_action_en": rec_en,
        "recommended_action_hi": rec_hi,
        "features": derived,
    }
