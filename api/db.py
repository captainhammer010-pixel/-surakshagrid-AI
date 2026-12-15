"""
Dual-mode persistence layer for SurakshaGrid AI (SQLite + Cloud PostgreSQL).

- Uses PostgreSQL (Supabase / Neon) automatically when DATABASE_URL or POSTGRES_URL
  is configured (unless SURAKSHAGRID_DB_PATH is explicitly set for local tests).
- Falls back to ./data/surakshagrid.db locally or /tmp/surakshagrid.db on Vercel.
"""
from __future__ import annotations

import os
import sqlite3
import ssl
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

from api.ml_engine import assess_transformer_risk

IST = timezone(timedelta(hours=5, minutes=30))


def now_ist_iso() -> str:
    return datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST")


def _get_database_url() -> str | None:
    if os.environ.get("SURAKSHAGRID_DB_PATH"):
        return None
    url = os.environ.get("DATABASE_URL") or os.environ.get("POSTGRES_URL")
    if url and url.strip():
        return url.strip()
    return None


def is_postgres() -> bool:
    return _get_database_url() is not None


def get_db_path() -> Path:
    custom = os.environ.get("SURAKSHAGRID_DB_PATH")
    if custom:
        p = Path(custom)
        p.parent.mkdir(parents=True, exist_ok=True)
        return p
    if os.environ.get("VERCEL"):
        return Path("/tmp/surakshagrid.db")
    p = Path(__file__).resolve().parent.parent / "data" / "surakshagrid.db"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


class _PgCursorWrapper:
    def __init__(self, raw_cur: Any):
        self._cur = raw_cur

    @property
    def lastrowid(self) -> int | None:
        return getattr(self._cur, "lastrowid", None)

    def execute(self, sql: str, params: tuple[Any, ...] | list[Any] = ()) -> "_PgCursorWrapper":
        pg_sql = sql.replace("?", "%s")
        self._cur.execute(pg_sql, tuple(params))
        return self

    def _to_dict(self, row: Any) -> dict[str, Any]:
        cols = [d[0] for d in self._cur.description]
        return dict(zip(cols, row))

    def fetchone(self) -> dict[str, Any] | None:
        row = self._cur.fetchone()
        if row is None:
            return None
        return self._to_dict(row)

    def fetchall(self) -> list[dict[str, Any]]:
        rows = self._cur.fetchall()
        if not rows:
            return []
        cols = [d[0] for d in self._cur.description]
        return [dict(zip(cols, r)) for r in rows]


class _PgConnWrapper:
    def __init__(self, raw_conn: Any):
        self._conn = raw_conn

    def cursor(self) -> _PgCursorWrapper:
        return _PgCursorWrapper(self._conn.cursor())

    def execute(self, sql: str, params: tuple[Any, ...] | list[Any] = ()) -> _PgCursorWrapper:
        cur = self.cursor()
        cur.execute(sql, params)
        return cur

    def commit(self) -> None:
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()


def get_conn() -> Any:
    db_url = _get_database_url()
    if db_url:
        import pg8000.dbapi

        parsed = urlparse(db_url)
        qs = parse_qs(parsed.query or "")
        sslmode = (qs.get("sslmode", ["require"])[0] or "require").lower()
        ssl_ctx = None if sslmode == "disable" else ssl.create_default_context()
        raw = pg8000.dbapi.connect(
            user=unquote(parsed.username or "postgres"),
            password=unquote(parsed.password or ""),
            host=parsed.hostname or "localhost",
            port=parsed.port or 5432,
            database=(parsed.path or "/postgres").lstrip("/") or "postgres",
            ssl_context=ssl_ctx,
            timeout=10,
        )
        return _PgConnWrapper(raw)

    conn = sqlite3.connect(str(get_db_path()), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def _insert_returning_id(cur: Any, sql: str, params: tuple[Any, ...]) -> int:
    if is_postgres():
        cur.execute(f"{sql.rstrip()} RETURNING id", params)
        row = cur.fetchone()
        return int(row["id"])
    cur.execute(sql, params)
    return int(cur.lastrowid)


SEED_TRANSFORMERS = [
    {
        "id": "DT-JLN-01",
        "name_en": "Shekhpura Bujurg Feeder-1",
        "name_hi": "शेखपुरा बुजुर्ग फीडर-1",
        "village_en": "Shekhpura Bujurg, Jalaun",
        "village_hi": "शेखपुरा बुजुर्ग, जालौन",
        "feeder_name": "11kV Jalaun-Rural-East",
        "capacity_kva": 100.0,
        "rated_current_a": 140.0,
        "latitude": 26.1550,
        "longitude": 79.2950,
        "critical_load_name_en": "Drinking Water Borewell & Health Sub-Centre",
        "critical_load_name_hi": "पेयजल बोरवेल और स्वास्थ्य उपकेंद्र",
        "non_critical_load_name_en": "Agricultural Tube-Wells & Market Lights",
        "non_critical_load_name_hi": "सिंचाई ट्यूबवेल और बाजार लाइट",
        "assigned_lineman": "Ramesh Kumar (Lineman)",
        "init_telemetry": {
            "load_pct": 108.0,
            "oil_temp_c": 57.5,
            "ambient_temp_c": 36.0,
            "oil_level_pct": 62.0,
            "avg_voltage_v": 204.0,
            "voltage_imbalance_pct": 6.8,
            "current_imbalance_pct": 48.0,
            "neutral_current_a": 46.0,
            "power_factor": 0.91,
        },
        "init_protection": ("HIGH_RISK_ISOLATED", 1, 0),
    },
    {
        "id": "DT-JLN-02",
        "name_en": "Malpura (Malakpura) Krishi DT",
        "name_hi": "मलपुरा (मलकपुरा) कृषि ट्रांसफार्मर",
        "village_en": "Malpura / Malakpura, Jalaun",
        "village_hi": "मलपुरा / मलकपुरा, जालौन",
        "feeder_name": "11kV Malakpura-Agri",
        "capacity_kva": 63.0,
        "rated_current_a": 90.0,
        "latitude": 26.1882,
        "longitude": 79.2697,
        "critical_load_name_en": "Village Homes & Primary School",
        "critical_load_name_hi": "गाँव के घर और प्राथमिक विद्यालय",
        "non_critical_load_name_en": "Irrigation Motors (Non-Priority)",
        "non_critical_load_name_hi": "सिंचाई मोटर (गैर-जरूरी लोड)",
        "assigned_lineman": "Suresh Pal (Lineman)",
        "init_telemetry": {
            "load_pct": 89.0,
            "oil_temp_c": 48.5,
            "ambient_temp_c": 35.5,
            "oil_level_pct": 68.0,
            "avg_voltage_v": 212.0,
            "voltage_imbalance_pct": 5.4,
            "current_imbalance_pct": 39.0,
            "neutral_current_a": 34.0,
            "power_factor": 0.92,
        },
        "init_protection": ("WARNING", 1, 1),
    },
    {
        "id": "DT-JLN-03",
        "name_en": "Orai Station Road DT-3",
        "name_hi": "उरई स्टेशन रोड ट्रांसफार्मर-3",
        "village_en": "Orai Town, Jalaun",
        "village_hi": "उरई नगर, जालौन",
        "feeder_name": "11kV Orai-Town-2",
        "capacity_kva": 250.0,
        "rated_current_a": 345.0,
        "latitude": 25.9832,
        "longitude": 79.4594,
        "critical_load_name_en": "District Clinic & Water Overhead Tank",
        "critical_load_name_hi": "जिला क्लिनिक और पानी टंकी",
        "non_critical_load_name_en": "Commercial AC & Shop Signage",
        "non_critical_load_name_hi": "दुकानों के एसी और बोर्ड लाइट",
        "assigned_lineman": "Dinesh Verma (Lineman)",
        "init_telemetry": {
            "load_pct": 61.0,
            "oil_temp_c": 36.0,
            "ambient_temp_c": 33.0,
            "oil_level_pct": 88.0,
            "avg_voltage_v": 231.0,
            "voltage_imbalance_pct": 1.6,
            "current_imbalance_pct": 14.0,
            "neutral_current_a": 12.0,
            "power_factor": 0.97,
        },
        "init_protection": ("NORMAL", 1, 1),
    },
    {
        "id": "DT-JLN-04",
        "name_en": "Jalaun Tehsil Chowk DT",
        "name_hi": "जालौन तहसील चौक ट्रांसफार्मर",
        "village_en": "Jalaun Town",
        "village_hi": "जालौन कस्बा",
        "feeder_name": "11kV Tehsil-Main",
        "capacity_kva": 160.0,
        "rated_current_a": 220.0,
        "latitude": 26.1440,
        "longitude": 79.3360,
        "critical_load_name_en": "Tehsil Hospital & Drinking Water",
        "critical_load_name_hi": "तहसील अस्पताल और पेयजल",
        "non_critical_load_name_en": "Flour Mills & Market Shops",
        "non_critical_load_name_hi": "आटा चक्की और बाजार दुकानें",
        "assigned_lineman": "Ramesh Kumar (Lineman)",
        "init_telemetry": {
            "load_pct": 84.0,
            "oil_temp_c": 46.0,
            "ambient_temp_c": 35.0,
            "oil_level_pct": 74.0,
            "avg_voltage_v": 216.0,
            "voltage_imbalance_pct": 4.2,
            "current_imbalance_pct": 33.0,
            "neutral_current_a": 28.0,
            "power_factor": 0.94,
        },
        "init_protection": ("WARNING", 1, 1),
    },
    {
        "id": "DT-JLN-05",
        "name_en": "Konch Mandi Feeder DT",
        "name_hi": "कोंच मंडी फीडर ट्रांसफार्मर",
        "village_en": "Konch, Jalaun",
        "village_hi": "कोंच, जालौन",
        "feeder_name": "11kV Konch-Mandi",
        "capacity_kva": 100.0,
        "rated_current_a": 140.0,
        "latitude": 25.9952,
        "longitude": 79.1483,
        "critical_load_name_en": "Mandi Cold Storage & Essential Homes",
        "critical_load_name_hi": "मंडी कोल्ड स्टोरेज और घर",
        "non_critical_load_name_en": "Heavy Chaff Cutters & Streetlights",
        "non_critical_load_name_hi": "भारी चारा मशीन और स्ट्रीट लाइट",
        "assigned_lineman": "Mahesh Yadav (Lineman)",
        "init_telemetry": {
            "load_pct": 103.0,
            "oil_temp_c": 54.0,
            "ambient_temp_c": 36.0,
            "oil_level_pct": 58.0,
            "avg_voltage_v": 198.0,
            "voltage_imbalance_pct": 7.1,
            "current_imbalance_pct": 52.0,
            "neutral_current_a": 49.0,
            "power_factor": 0.89,
        },
        "init_protection": ("HIGH_RISK_ISOLATED", 1, 0),
    },
    {
        "id": "DT-JLN-06",
        "name_en": "Kalpi Yamuna Road DT",
        "name_hi": "कालपी यमुना रोड ट्रांसफार्मर",
        "village_en": "Kalpi, Jalaun",
        "village_hi": "कालपी, जालौन",
        "feeder_name": "11kV Kalpi-East",
        "capacity_kva": 100.0,
        "rated_current_a": 140.0,
        "latitude": 26.1231,
        "longitude": 79.7377,
        "critical_load_name_en": "Community Clinic & Residential Line",
        "critical_load_name_hi": "सामुदायिक क्लिनिक और आवासीय लाइन",
        "non_critical_load_name_en": "Workshop Motors & Decorative Loads",
        "non_critical_load_name_hi": "वर्कशॉप मोटर और सजावटी लाइट",
        "assigned_lineman": "Anil Tiwari (Lineman)",
        "init_telemetry": {
            "load_pct": 54.0,
            "oil_temp_c": 33.5,
            "ambient_temp_c": 31.5,
            "oil_level_pct": 92.0,
            "avg_voltage_v": 233.0,
            "voltage_deviation_pct": 1.3,
            "voltage_imbalance_pct": 1.2,
            "current_imbalance_pct": 11.0,
            "neutral_current_a": 9.0,
            "power_factor": 0.98,
        },
        "init_protection": ("NORMAL", 1, 1),
    },
    {
        "id": "DT-JLN-07",
        "name_en": "Ait Junction Gramin DT",
        "name_hi": "एट जंक्शन ग्रामीण ट्रांसफार्मर",
        "village_en": "Ait, Jalaun",
        "village_hi": "एट, जालौन",
        "feeder_name": "11kV Ait-Rural",
        "capacity_kva": 63.0,
        "rated_current_a": 90.0,
        "latitude": 25.9150,
        "longitude": 79.2550,
        "critical_load_name_en": "Railway Crossing Gate & Village Homes",
        "critical_load_name_hi": "रेलवे क्रॉसिंग और गाँव के घर",
        "non_critical_load_name_en": "Submersible Irrigation Pumps",
        "non_critical_load_name_hi": "सबमर्सिबल सिंचाई पंप",
        "assigned_lineman": "Suresh Pal (Lineman)",
        "init_telemetry": {
            "load_pct": 48.0,
            "oil_temp_c": 32.0,
            "ambient_temp_c": 30.5,
            "oil_level_pct": 94.0,
            "avg_voltage_v": 235.0,
            "voltage_imbalance_pct": 1.1,
            "current_imbalance_pct": 10.0,
            "neutral_current_a": 7.5,
            "power_factor": 0.98,
        },
        "init_protection": ("NORMAL", 1, 1),
    },
    {
        "id": "DT-JLN-08",
        "name_en": "Kadaura Bazaar Feeder DT",
        "name_hi": "कदौरा बाजार फीडर ट्रांसफार्मर",
        "village_en": "Kadaura, Jalaun",
        "village_hi": "कदौरा, जालौन",
        "feeder_name": "11kV Kadaura-Main",
        "capacity_kva": 100.0,
        "rated_current_a": 140.0,
        "latitude": 25.9830,
        "longitude": 79.8450,
        "critical_load_name_en": "PHC Clinic & Water Supply",
        "critical_load_name_hi": "पीएचसी क्लिनिक और जल आपूर्ति",
        "non_critical_load_name_en": "Small Mills & Streetlights",
        "non_critical_load_name_hi": "छोटी चक्की और स्ट्रीट लाइट",
        "assigned_lineman": "Anil Tiwari (Lineman)",
        "init_telemetry": {
            "load_pct": 58.0,
            "oil_temp_c": 35.0,
            "ambient_temp_c": 32.5,
            "oil_level_pct": 89.0,
            "avg_voltage_v": 229.0,
            "voltage_imbalance_pct": 1.8,
            "current_imbalance_pct": 15.0,
            "neutral_current_a": 11.0,
            "power_factor": 0.97,
        },
        "init_protection": ("NORMAL", 1, 1),
    },
]


def init_db(force_reset: bool = False) -> None:
    conn = get_conn()
    pg = is_postgres()
    id_col = "SERIAL PRIMARY KEY" if pg else "INTEGER PRIMARY KEY AUTOINCREMENT"
    try:
        cur = conn.cursor()
        if force_reset:
            for tbl in ("action_logs", "alerts", "telemetry", "transformers"):
                suffix = " CASCADE" if pg else ""
                cur.execute(f"DROP TABLE IF EXISTS {tbl}{suffix}")

        ddl_statements = [
            """
            CREATE TABLE IF NOT EXISTS transformers (
                id TEXT PRIMARY KEY,
                name_en TEXT NOT NULL,
                name_hi TEXT NOT NULL,
                village_en TEXT NOT NULL,
                village_hi TEXT NOT NULL,
                feeder_name TEXT NOT NULL,
                capacity_kva REAL NOT NULL,
                rated_current_a REAL NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                critical_load_name_en TEXT NOT NULL,
                critical_load_name_hi TEXT NOT NULL,
                non_critical_load_name_en TEXT NOT NULL,
                non_critical_load_name_hi TEXT NOT NULL,
                critical_load_on INTEGER NOT NULL DEFAULT 1,
                non_critical_load_on INTEGER NOT NULL DEFAULT 1,
                protection_state TEXT NOT NULL DEFAULT 'NORMAL',
                assigned_lineman TEXT NOT NULL
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS telemetry (
                id {id_col},
                transformer_id TEXT NOT NULL REFERENCES transformers(id) ON DELETE CASCADE,
                recorded_at TEXT NOT NULL,
                load_pct REAL NOT NULL,
                oil_temp_c REAL NOT NULL,
                ambient_temp_c REAL NOT NULL,
                oil_level_pct REAL NOT NULL,
                voltage_v REAL NOT NULL,
                voltage_imbalance_pct REAL NOT NULL,
                current_a REAL NOT NULL,
                neutral_current_a REAL NOT NULL,
                power_factor REAL NOT NULL,
                risk_score REAL NOT NULL,
                ml_rf_probability REAL NOT NULL,
                status TEXT NOT NULL,
                source TEXT NOT NULL
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS alerts (
                id {id_col},
                transformer_id TEXT NOT NULL REFERENCES transformers(id) ON DELETE CASCADE,
                created_at TEXT NOT NULL,
                severity TEXT NOT NULL,
                risk_score REAL NOT NULL,
                issue_en TEXT NOT NULL,
                issue_hi TEXT NOT NULL,
                recommended_action_en TEXT NOT NULL,
                recommended_action_hi TEXT NOT NULL,
                workflow_status TEXT NOT NULL DEFAULT 'NEW',
                assigned_to TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS action_logs (
                id {id_col},
                alert_id INTEGER REFERENCES alerts(id) ON DELETE SET NULL,
                transformer_id TEXT NOT NULL REFERENCES transformers(id) ON DELETE CASCADE,
                actor_name TEXT NOT NULL,
                action_type TEXT NOT NULL,
                notes TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """,
        ]
        for stmt in ddl_statements:
            cur.execute(stmt)

        existing_row = cur.execute("SELECT COUNT(*) AS cnt FROM transformers").fetchone()
        existing = existing_row["cnt"] if isinstance(existing_row, dict) else existing_row[0]
        if existing == 0:
            _seed_initial_data(cur)
        conn.commit()
    finally:
        conn.close()


def _seed_initial_data(cur: Any) -> None:
    base_time = datetime.now(IST)
    for idx, t in enumerate(SEED_TRANSFORMERS):
        prot_state, crit_on, non_crit_on = t["init_protection"]
        cur.execute(
            """
            INSERT INTO transformers (
                id, name_en, name_hi, village_en, village_hi, feeder_name,
                capacity_kva, rated_current_a, latitude, longitude,
                critical_load_name_en, critical_load_name_hi,
                non_critical_load_name_en, non_critical_load_name_hi,
                critical_load_on, non_critical_load_on, protection_state, assigned_lineman
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                t["id"], t["name_en"], t["name_hi"], t["village_en"], t["village_hi"],
                t["feeder_name"], t["capacity_kva"], t["rated_current_a"],
                t["latitude"], t["longitude"],
                t["critical_load_name_en"], t["critical_load_name_hi"],
                t["non_critical_load_name_en"], t["non_critical_load_name_hi"],
                crit_on, non_crit_on, prot_state, t["assigned_lineman"],
            ),
        )

        tel = t["init_telemetry"]
        # Seed 4 recent readings so trend chart shows real progression
        for step, factor in enumerate([0.84, 0.90, 0.96, 1.0]):
            ts = (base_time - timedelta(minutes=(3 - step) * 15 + idx)).strftime("%Y-%m-%d %H:%M:%S IST")
            lp = round(tel["load_pct"] * factor, 1)
            ot = round(tel["ambient_temp_c"] + (tel["oil_temp_c"] - tel["ambient_temp_c"]) * factor, 1)
            cur_a = round(t["rated_current_a"] * (lp / 100.0), 1)
            risk = assess_transformer_risk(
                load_pct=lp,
                oil_temp_c=ot,
                ambient_temp_c=tel["ambient_temp_c"],
                avg_voltage_v=tel["avg_voltage_v"],
                voltage_imbalance_pct=tel["voltage_imbalance_pct"],
                current_imbalance_pct=tel["current_imbalance_pct"],
                neutral_current_a=tel["neutral_current_a"],
                power_factor=tel["power_factor"],
            )
            cur.execute(
                """
                INSERT INTO telemetry (
                    transformer_id, recorded_at, load_pct, oil_temp_c, ambient_temp_c,
                    oil_level_pct, voltage_v, voltage_imbalance_pct, current_a,
                    neutral_current_a, power_factor, risk_score, ml_rf_probability, status, source
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    t["id"], ts, lp, ot, tel["ambient_temp_c"],
                    tel["oil_level_pct"], tel["avg_voltage_v"], tel["voltage_imbalance_pct"],
                    cur_a, tel["neutral_current_a"], tel["power_factor"],
                    risk["risk_score"], risk["ml_rf_probability"], risk["status"],
                    "controlled_simulation",
                ),
            )

        # Create active alert for WARNING / HIGH_RISK units
        final_risk = assess_transformer_risk(
            load_pct=tel["load_pct"],
            oil_temp_c=tel["oil_temp_c"],
            ambient_temp_c=tel["ambient_temp_c"],
            avg_voltage_v=tel["avg_voltage_v"],
            voltage_imbalance_pct=tel["voltage_imbalance_pct"],
            current_imbalance_pct=tel["current_imbalance_pct"],
            neutral_current_a=tel["neutral_current_a"],
            power_factor=tel["power_factor"],
        )
        if final_risk["status"] in ("WARNING", "HIGH_RISK"):
            created_ts = (base_time - timedelta(minutes=12 + idx)).strftime("%Y-%m-%d %H:%M:%S IST")
            wf_status = "VISIT_STARTED" if t["id"] == "DT-JLN-02" else "NEW"
            alert_id = _insert_returning_id(
                cur,
                """
                INSERT INTO alerts (
                    transformer_id, created_at, severity, risk_score,
                    issue_en, issue_hi, recommended_action_en, recommended_action_hi,
                    workflow_status, assigned_to, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    t["id"], created_ts, final_risk["status"], final_risk["risk_score"],
                    final_risk["issue_en"], final_risk["issue_hi"],
                    final_risk["recommended_action_en"], final_risk["recommended_action_hi"],
                    wf_status, t["assigned_lineman"], created_ts,
                ),
            )
            if prot_state == "HIGH_RISK_ISOLATED":
                cur.execute(
                    """
                    INSERT INTO action_logs (alert_id, transformer_id, actor_name, action_type, notes, created_at)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        alert_id, t["id"], "SurakshaGrid Edge Relay", "AUTO_ISOLATED",
                        "Sustained overload >=100% detected. Non-critical load isolated; critical load kept ON.",
                        created_ts,
                    ),
                )
            if wf_status == "VISIT_STARTED":
                cur.execute(
                    """
                    INSERT INTO action_logs (alert_id, transformer_id, actor_name, action_type, notes, created_at)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        alert_id, t["id"], t["assigned_lineman"], "VISIT_STARTED",
                        "Lineman dispatched to inspect Malpura feeder phase balance.",
                        created_ts,
                    ),
                )


def list_transformers() -> list[dict[str, Any]]:
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT t.*,
                tel.recorded_at, tel.load_pct, tel.oil_temp_c, tel.ambient_temp_c,
                tel.oil_level_pct, tel.voltage_v, tel.voltage_imbalance_pct,
                tel.current_a, tel.neutral_current_a, tel.power_factor,
                tel.risk_score, tel.ml_rf_probability, tel.status, tel.source,
                (SELECT COUNT(*) FROM alerts a
                 WHERE a.transformer_id = t.id AND a.workflow_status NOT IN ('REPAIRED', 'CLOSED')) AS open_alerts
            FROM transformers t
            LEFT JOIN telemetry tel ON tel.id = (
                SELECT id FROM telemetry WHERE transformer_id = t.id ORDER BY id DESC LIMIT 1
            )
            ORDER BY
                CASE tel.status WHEN 'HIGH_RISK' THEN 1 WHEN 'WARNING' THEN 2 ELSE 3 END,
                COALESCE(tel.risk_score, 0) DESC,
                t.id ASC
            """
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_transformer_detail(transformer_id: str) -> dict[str, Any] | None:
    conn = get_conn()
    try:
        t = conn.execute("SELECT * FROM transformers WHERE id = ?", (transformer_id,)).fetchone()
        if not t:
            return None
        telemetry = conn.execute(
            "SELECT * FROM telemetry WHERE transformer_id = ? ORDER BY id DESC LIMIT 20",
            (transformer_id,),
        ).fetchall()
        alerts = conn.execute(
            "SELECT * FROM alerts WHERE transformer_id = ? ORDER BY id DESC LIMIT 20",
            (transformer_id,),
        ).fetchall()
        logs = conn.execute(
            "SELECT * FROM action_logs WHERE transformer_id = ? ORDER BY id DESC LIMIT 30",
            (transformer_id,),
        ).fetchall()
        latest = dict(telemetry[0]) if telemetry else None
        return {
            "transformer": dict(t),
            "latest_telemetry": latest,
            "telemetry_history": [dict(r) for r in reversed(telemetry)],
            "alerts": [dict(r) for r in alerts],
            "action_logs": [dict(r) for r in logs],
        }
    finally:
        conn.close()


def record_telemetry_and_assess(
    transformer_id: str,
    load_pct: float,
    oil_temp_c: float,
    ambient_temp_c: float = 32.0,
    oil_level_pct: float = 72.0,
    avg_voltage_v: float = 230.0,
    voltage_imbalance_pct: float = 1.5,
    current_imbalance_pct: float = 12.0,
    neutral_current_a: float = 14.0,
    power_factor: float = 0.96,
    source: str = "controlled_simulation",
) -> dict[str, Any] | None:
    conn = get_conn()
    try:
        t = conn.execute("SELECT * FROM transformers WHERE id = ?", (transformer_id,)).fetchone()
        if not t:
            return None

        risk = assess_transformer_risk(
            load_pct=load_pct,
            oil_temp_c=oil_temp_c,
            ambient_temp_c=ambient_temp_c,
            avg_voltage_v=avg_voltage_v,
            voltage_imbalance_pct=voltage_imbalance_pct,
            current_imbalance_pct=current_imbalance_pct,
            neutral_current_a=neutral_current_a,
            power_factor=power_factor,
        )
        ts = now_ist_iso()
        cur_a = round(t["rated_current_a"] * (load_pct / 100.0), 1)
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO telemetry (
                transformer_id, recorded_at, load_pct, oil_temp_c, ambient_temp_c,
                oil_level_pct, voltage_v, voltage_imbalance_pct, current_a,
                neutral_current_a, power_factor, risk_score, ml_rf_probability, status, source
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                transformer_id, ts, round(load_pct, 1), round(oil_temp_c, 1),
                round(ambient_temp_c, 1), round(oil_level_pct, 1), round(avg_voltage_v, 1),
                round(voltage_imbalance_pct, 2), cur_a, round(neutral_current_a, 1),
                round(power_factor, 3), risk["risk_score"], risk["ml_rf_probability"],
                risk["status"], source,
            ),
        )

        # Open or escalate an alert if WARNING / HIGH_RISK and no open alert with same/higher severity exists
        created_alert_id = None
        if risk["status"] in ("WARNING", "HIGH_RISK"):
            open_alert = cur.execute(
                """
                SELECT * FROM alerts
                WHERE transformer_id = ? AND workflow_status NOT IN ('REPAIRED', 'CLOSED')
                ORDER BY id DESC LIMIT 1
                """,
                (transformer_id,),
            ).fetchone()
            if not open_alert:
                created_alert_id = _insert_returning_id(
                    cur,
                    """
                    INSERT INTO alerts (
                        transformer_id, created_at, severity, risk_score,
                        issue_en, issue_hi, recommended_action_en, recommended_action_hi,
                        workflow_status, assigned_to, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'NEW', ?, ?)
                    """,
                    (
                        transformer_id, ts, risk["status"], risk["risk_score"],
                        risk["issue_en"], risk["issue_hi"],
                        risk["recommended_action_en"], risk["recommended_action_hi"],
                        t["assigned_lineman"], ts,
                    ),
                )
            elif risk["status"] == "HIGH_RISK" and open_alert["severity"] != "HIGH_RISK":
                cur.execute(
                    """
                    UPDATE alerts
                    SET severity = 'HIGH_RISK', risk_score = ?, issue_en = ?, issue_hi = ?,
                        recommended_action_en = ?, recommended_action_hi = ?, updated_at = ?
                    WHERE id = ?
                    """,
                    (
                        risk["risk_score"], risk["issue_en"], risk["issue_hi"],
                        risk["recommended_action_en"], risk["recommended_action_hi"],
                        ts, open_alert["id"],
                    ),
                )
                created_alert_id = open_alert["id"]

        conn.commit()
        return {
            "transformer_id": transformer_id,
            "recorded_at": ts,
            "risk": risk,
            "alert_id": created_alert_id,
        }
    finally:
        conn.close()


def apply_protection_step(
    transformer_id: str,
    load_pct: float,
    oil_temp_c: float,
    sustained_danger_sec: float = 0.0,
    safe_cooldown_sec: float = 0.0,
    avg_voltage_v: float = 220.0,
) -> dict[str, Any] | None:
    """
    Deterministic local edge safety state machine:
    - Never disconnects critical load (critical_load_on stays 1).
    - Disconnects non-critical load only when danger (>=100% load OR >=55 C) is sustained >= 3.0s.
    - Restores non-critical load only when load < 80% AND temp < 45 C for >= 5.0s cooldown.
    """
    conn = get_conn()
    try:
        t = conn.execute("SELECT * FROM transformers WHERE id = ?", (transformer_id,)).fetchone()
        if not t:
            return None

        risk = assess_transformer_risk(
            load_pct=load_pct,
            oil_temp_c=oil_temp_c,
            avg_voltage_v=avg_voltage_v,
        )
        ts = now_ist_iso()
        cur = conn.cursor()

        currently_isolated = (t["non_critical_load_on"] == 0)
        is_danger = (load_pct >= 100.0 or oil_temp_c >= 55.0)
        is_warning = (not is_danger) and (load_pct >= 80.0 or oil_temp_c >= 45.0)
        is_safe = (load_pct < 80.0 and oil_temp_c < 45.0)

        new_non_crit = t["non_critical_load_on"]
        new_state = t["protection_state"]
        event_logged = None

        if is_danger:
            if currently_isolated or sustained_danger_sec >= 3.0:
                new_non_crit = 0
                new_state = "HIGH_RISK_ISOLATED"
                if not currently_isolated:
                    event_logged = "AUTO_ISOLATED"
                    cur.execute(
                        """
                        INSERT INTO action_logs (alert_id, transformer_id, actor_name, action_type, notes, created_at)
                        VALUES (NULL, ?, 'SurakshaGrid Edge Relay', 'AUTO_ISOLATED', ?, ?)
                        """,
                        (
                            transformer_id,
                            f"Load {load_pct:.0f}%, Oil Temp {oil_temp_c:.1f}°C sustained {sustained_danger_sec:.1f}s. Non-critical load isolated; critical load ON.",
                            ts,
                        ),
                    )
            else:
                new_state = "HIGH_RISK_PREPARING"
        elif is_warning:
            new_state = "HIGH_RISK_ISOLATED" if currently_isolated else "WARNING"
        elif is_safe:
            if currently_isolated:
                if safe_cooldown_sec >= 5.0:
                    new_non_crit = 1
                    new_state = "NORMAL"
                    event_logged = "AUTO_RESTORED"
                    cur.execute(
                        """
                        INSERT INTO action_logs (alert_id, transformer_id, actor_name, action_type, notes, created_at)
                        VALUES (NULL, ?, 'SurakshaGrid Edge Relay', 'AUTO_RESTORED', ?, ?)
                        """,
                        (
                            transformer_id,
                            f"Safe cooldown complete ({safe_cooldown_sec:.1f}s) at Load {load_pct:.0f}%, Temp {oil_temp_c:.1f}°C. Non-critical load restored.",
                            ts,
                        ),
                    )
                else:
                    new_state = "RECOVERING"
            else:
                new_state = "NORMAL"

        cur.execute(
            """
            UPDATE transformers
            SET critical_load_on = 1, non_critical_load_on = ?, protection_state = ?
            WHERE id = ?
            """,
            (new_non_crit, new_state, transformer_id),
        )
        conn.commit()
    finally:
        conn.close()

    # Also record telemetry + alert state
    rec = record_telemetry_and_assess(
        transformer_id=transformer_id,
        load_pct=load_pct,
        oil_temp_c=oil_temp_c,
        avg_voltage_v=avg_voltage_v,
        source="controlled_simulation",
    )
    return {
        "transformer_id": transformer_id,
        "protection_state": new_state,
        "critical_load_on": True,
        "non_critical_load_on": bool(new_non_crit),
        "event_logged": event_logged,
        "risk": rec["risk"] if rec else risk,
        "recorded_at": ts,
    }


def list_alerts(status_filter: str | None = None, severity_filter: str | None = None) -> list[dict[str, Any]]:
    conn = get_conn()
    try:
        query = """
            SELECT a.*, t.name_en, t.name_hi, t.village_en, t.village_hi,
                   t.protection_state, t.critical_load_on, t.non_critical_load_on
            FROM alerts a
            JOIN transformers t ON t.id = a.transformer_id
            WHERE 1=1
        """
        params: list[Any] = []
        if status_filter == "OPEN":
            query += " AND a.workflow_status NOT IN ('REPAIRED', 'CLOSED')"
        elif status_filter and status_filter != "ALL":
            query += " AND a.workflow_status = ?"
            params.append(status_filter)

        if severity_filter and severity_filter != "ALL":
            query += " AND a.severity = ?"
            params.append(severity_filter)

        query += """
            ORDER BY
                CASE WHEN a.workflow_status IN ('REPAIRED', 'CLOSED') THEN 1 ELSE 0 END ASC,
                CASE a.severity WHEN 'HIGH_RISK' THEN 1 ELSE 2 END ASC,
                a.risk_score DESC,
                a.id DESC
        """
        rows = conn.execute(query, params).fetchall()
        alerts = [dict(r) for r in rows]
        if alerts:
            log_rows = conn.execute(
                "SELECT * FROM action_logs WHERE alert_id IS NOT NULL ORDER BY id DESC LIMIT 100"
            ).fetchall()
            logs_by_alert: dict[int, list[dict[str, Any]]] = {}
            for lr in log_rows:
                d = dict(lr)
                aid = d.get("alert_id")
                if aid is not None:
                    logs_by_alert.setdefault(int(aid), []).append(d)
            for a in alerts:
                a["logs"] = logs_by_alert.get(int(a["id"]), [])
        return alerts
    finally:
        conn.close()


VALID_ACTIONS = {
    "VISIT_STARTED": "VISIT_STARTED",
    "ISSUE_FOUND": "ISSUE_FOUND",
    "REPAIRED": "REPAIRED",
    "ESCALATED": "ESCALATED",
    "CLOSED": "CLOSED",
}


def update_alert_workflow(alert_id: int, action_type: str, actor_name: str, notes: str) -> dict[str, Any] | None:
    if action_type not in VALID_ACTIONS:
        raise ValueError(f"Unsupported action_type: {action_type}")
    conn = get_conn()
    try:
        alert = conn.execute("SELECT * FROM alerts WHERE id = ?", (alert_id,)).fetchone()
        if not alert:
            return None
        ts = now_ist_iso()
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE alerts
            SET workflow_status = ?, assigned_to = ?, updated_at = ?
            WHERE id = ?
            """,
            (action_type, actor_name, ts, alert_id),
        )
        cur.execute(
            """
            INSERT INTO action_logs (alert_id, transformer_id, actor_name, action_type, notes, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (alert_id, alert["transformer_id"], actor_name, action_type, notes, ts),
        )
        # If repaired or closed, restore normal readiness if non-critical load was isolated
        if action_type in ("REPAIRED", "CLOSED"):
            cur.execute(
                """
                UPDATE transformers
                SET protection_state = 'NORMAL', non_critical_load_on = 1, critical_load_on = 1
                WHERE id = ?
                """,
                (alert["transformer_id"],),
            )
            cur.execute(
                """
                INSERT INTO telemetry (
                    transformer_id, recorded_at, load_pct, oil_temp_c, ambient_temp_c,
                    oil_level_pct, voltage_v, voltage_imbalance_pct, current_a,
                    neutral_current_a, power_factor, risk_score, ml_rf_probability, status, source
                ) VALUES (?, ?, 58.0, 35.0, 32.0, 86.0, 230.0, 1.5, 80.0, 10.0, 0.97, 14.0, 12.0, 'NORMAL', 'lineman_repair_verified')
                """,
                (alert["transformer_id"], ts),
            )
        conn.commit()
        updated = cur.execute("SELECT * FROM alerts WHERE id = ?", (alert_id,)).fetchone()
        logs = cur.execute(
            "SELECT * FROM action_logs WHERE alert_id = ? ORDER BY id DESC",
            (alert_id,),
        ).fetchall()
        return {"alert": dict(updated), "logs": [dict(l) for l in logs]}
    finally:
        conn.close()


def list_recent_actions(limit: int = 30) -> list[dict[str, Any]]:
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT l.*, t.name_en, t.name_hi, t.village_en, t.village_hi
            FROM action_logs l
            JOIN transformers t ON t.id = l.transformer_id
            ORDER BY l.id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()
