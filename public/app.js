/* SurakshaGrid AI — Mobile-first Hindi/English Field Client */

const I18N = {
  hi: {
    subtitle: "उरई–जालौन ग्रामीण ट्रांसफार्मर सुरक्षा प्रणाली",
    reset_btn: "रीसेट",
    honesty_banner:
      "नियंत्रित डेमो टेलीमेट्री • AI मॉडल असली Kaggle ट्रांसफार्मर डेटा (18,994 रीडिंग) पर प्रशिक्षित",
    stat_total: "कुल ट्रांसफार्मर",
    stat_high_risk: "उच्च खतरा",
    stat_warning: "चेतावनी",
    stat_normal: "सामान्य",
    list_heading: "गाँव ट्रांसफार्मर सूची (प्राथमिकता अनुसार)",
    list_sub: "लाल कार्ड पर तुरंत जांच करें — किसी भी ट्रांसफार्मर पर टैप करें",
    filter_all: "सभी",
    filter_high: "उच्च खतरा",
    filter_warn: "चेतावनी",
    filter_norm: "सामान्य",
    filter_open: "खुले अलर्ट",
    filter_isolated: "लोड कटा हुआ",
    alerts_heading: "प्राथमिकता अलर्ट और लाइनमैन कार्यप्रवाह",
    alerts_sub: "अलर्ट खोलें, स्थिति बदलें (जांच शुरू → खराबी मिली → ठीक किया गया)",
    lineman_label: "लाइनमैन नाम:",
    audit_heading: "हाल के कार्य और सुरक्षा लॉग (Audit Log)",
    prot_heading: "स्वचालित लोड सुरक्षा सिम्युलेटर (Active Protection)",
    prot_sub:
      "लगातार ओवरलोड (≥100% या ≥55°C, 3 सेकंड) पर सिर्फ गैर-जरूरी लोड बंद होता है — जरूरी सप्लाई चालू रहती है",
    select_dt: "ट्रांसफार्मर चुनें:",
    crit_tag: "जरूरी लोड (Critical Load)",
    noncrit_tag: "गैर-जरूरी लोड (Relay Controlled)",
    always_on: "हमेशा चालू (ON)",
    preset_normal: "सामान्य (55%)",
    preset_warning: "चेतावनी (86%)",
    preset_overload: "ओवरलोड (112% क्षमता)",
    preset_recover: "सुरक्षित वापसी (50%)",
    load_lbl: "बिजली खपत बनाम सुरक्षित क्षमता (100% = पूरी क्षमता)",
    load_help: "100% = ट्रांसफार्मर की पूरी सुरक्षित क्षमता (जैसे 100 kVA)। 100% से ऊपर का मतलब क्षमता से अधिक ओवरलोड है।",
    temp_lbl: "तेल का तापमान (Oil Temp °C)",
    volt_lbl: "औसत वोल्टेज (Voltage V)",
    timer_idle: "सिस्टम सामान्य निगरानी में है। रिले सुरक्षा तैयार है।",
    ai_risk_score: "संयुक्त जोखिम स्कोर (0-100%)",
    rf_prob: "AI खतरे की संभावना (0-100%)",
    prot_state_lbl: "रिले स्थिति",
    save_reading_btn: "डेटाबेस में रीडिंग सेव करें",
    open_wokwi: "Wokwi ESP32 हार्डवेयर सिमुलेशन खोलें",
    safety_disclaimer:
      "सुरक्षा सूचना: यह एक कम-वोल्टेज सिमुलेशन अवधारणा है। वास्तविक 11 kV / 433 V ट्रांसफार्मर पर उपयोग के लिए प्रमाणित रिले/ब्रेकर, योग्य इंजीनियर और DISCOM अनुमति अनिवार्य है।",
    model_proof_title: "AI मॉडल व असली डेटा परीक्षण रिपोर्ट",
    verified_badge: "असली डेटा पर परीक्षित",
    feat_imp_title: "खतरा पकड़ने वाले मुख्य संकेत",
    map_heading: "उरई–जालौन ट्रांसफार्मर व आउटेज मानचित्र",
    map_sub: "किसी भी पिन पर टैप करें और तुरंत स्थिति व लोड देखें",
    nav_dt: "ट्रांसफार्मर",
    nav_alerts: "अलर्ट",
    nav_prot: "सुरक्षा AI",
    nav_map: "नक्शा",
    replay_kaggle: "📊 असली Kaggle रीडिंग टेस्ट करें",
    test_in_sim: "🛡️ सुरक्षा सिम्युलेटर में खोलें",
    recent_logs_title: "हाल की गतिविधि",
    load_short: "लोड",
    temp_short: "तेल ताप",
    volt_short: "वोल्टेज",
    risk_short: "जोखिम",
    crit_on: "जरूरी लोड: चालू (ON)",
    noncrit_on: "गैर-जरूरी: चालू",
    noncrit_off: "गैर-जरूरी: कटा हुआ (ISOLATED)",
    btn_visit: "जांच शुरू",
    btn_issue: "खराबी मिली",
    btn_repair: "ठीक किया गया",
    btn_escalate: "आगे भेजें",
    btn_close: "बंद करें",
    view_details: "विवरण देखें",
    saved_db: "डेटाबेस में सहेजा गया ✓",
    saved_updates_title: "डेटाबेस में सहेजे गए अपडेट (Backend Log):",
    no_updates_yet: "अभी तक कोई फील्ड अपडेट सेव नहीं किया गया है। ऊपर टिप्पणी लिखकर बटन दबाएँ।",
    note_placeholder: "टिप्पणी लिखें (उदा. ढीला कनेक्शन ठीक किया)",
    no_alerts: "इस फ़िल्टर में कोई अलर्ट नहीं है।",
    prot_states: {
      NORMAL: "सामान्य (दोनों चालू)",
      WARNING: "चेतावनी (निगरानी)",
      HIGH_RISK_PREPARING: "3s जांच चालू...",
      HIGH_RISK_ISOLATED: "गैर-जरूरी बंद (जरूरी चालू)",
      RECOVERING: "5s सुरक्षित वापसी...",
    },
    status_names: {
      HIGH_RISK: "उच्च खतरा",
      WARNING: "चेतावनी",
      NORMAL: "सामान्य",
    },
    wf_names: {
      NEW: "नया अलर्ट",
      VISIT_STARTED: "जांच शुरू",
      ISSUE_FOUND: "खराबी मिली",
      REPAIRED: "ठीक किया गया",
      ESCALATED: "आगे भेजा गया",
      CLOSED: "बंद",
    },
  },
  en: {
    subtitle: "Orai–Jalaun Rural Transformer Protection System",
    reset_btn: "Reset",
    honesty_banner:
      "Controlled Demo Telemetry • ML model trained on real Kaggle transformer data (18,994 readings)",
    stat_total: "Total Units",
    stat_high_risk: "High Risk",
    stat_warning: "Warning",
    stat_normal: "Normal",
    list_heading: "Village Transformer List (Priority Ranked)",
    list_sub: "Inspect red cards immediately — tap any transformer for details",
    filter_all: "All",
    filter_high: "High Risk",
    filter_warn: "Warning",
    filter_norm: "Normal",
    filter_open: "Open Alerts",
    filter_isolated: "Load Isolated",
    alerts_heading: "Prioritized Alerts & Lineman Action Workflow",
    alerts_sub: "Open an alert and update field status (Start Visit → Issue Found → Repaired)",
    lineman_label: "Lineman Name:",
    audit_heading: "Recent Field Actions & Protection Audit Log",
    prot_heading: "Automatic Load Protection Simulator",
    prot_sub:
      "Sustained overload (≥100% or ≥55°C for 3s) isolates only non-critical load — critical supply stays ON",
    select_dt: "Select Transformer:",
    crit_tag: "Critical Load (Protected)",
    noncrit_tag: "Non-Critical Load (Relay Controlled)",
    always_on: "ALWAYS ON",
    preset_normal: "Normal (55%)",
    preset_warning: "Warning (86%)",
    preset_overload: "Overload (112% of Limit)",
    preset_recover: "Safe Cool (50%)",
    load_lbl: "Power Drawn vs Safe Limit (100% Max)",
    load_help: "100% = full safe capacity (e.g. 100 kVA). Above 100% means demand exceeds safe capacity (Overload).",
    temp_lbl: "Oil Temperature (°C)",
    volt_lbl: "Average Voltage (V)",
    timer_idle: "System in normal monitoring. Relay protection ready.",
    ai_risk_score: "Combined Risk Score (0-100%)",
    rf_prob: "AI Fault Chance (0-100%)",
    prot_state_lbl: "Relay Status",
    save_reading_btn: "Save Reading to Database",
    open_wokwi: "Open Wokwi ESP32 Hardware Sim",
    safety_disclaimer:
      "Safety Note: Low-voltage simulation concept. Real 11 kV / 433 V deployment requires certified protection hardware, qualified engineers, and DISCOM approval.",
    model_proof_title: "AI Model & Real Sensor Test Report",
    verified_badge: "Tested on Unseen Days",
    feat_imp_title: "Top Warning Signals Learned by AI",
    map_heading: "Orai–Jalaun Transformer & Outage Map",
    map_sub: "Tap any pin to inspect live status and load priority",
    nav_dt: "Transformers",
    nav_alerts: "Alerts",
    nav_prot: "Protection",
    nav_map: "Map",
    replay_kaggle: "📊 Replay Real Kaggle Reading",
    test_in_sim: "🛡️ Open in Protection Sim",
    recent_logs_title: "Recent Activity",
    load_short: "Load",
    temp_short: "Oil Temp",
    volt_short: "Voltage",
    risk_short: "Risk",
    crit_on: "Critical: ON",
    noncrit_on: "Non-Crit: ON",
    noncrit_off: "Non-Crit: ISOLATED",
    btn_visit: "Start Visit",
    btn_issue: "Issue Found",
    btn_repair: "Repaired",
    btn_escalate: "Escalate",
    btn_close: "Close",
    view_details: "View Details",
    saved_db: "Saved to database ✓",
    saved_updates_title: "Saved Field Updates (Backend Log):",
    no_updates_yet: "No field updates saved yet. Type a note above and tap an action button.",
    note_placeholder: "Enter field note (e.g., tightened loose LT lug)",
    no_alerts: "No alerts match this filter.",
    prot_states: {
      NORMAL: "Normal (All ON)",
      WARNING: "Warning (Watch)",
      HIGH_RISK_PREPARING: "3s Trip Check...",
      HIGH_RISK_ISOLATED: "Non-Crit OFF (Water ON)",
      RECOVERING: "5s Safe Cooldown...",
    },
    status_names: {
      HIGH_RISK: "HIGH RISK",
      WARNING: "WARNING",
      NORMAL: "NORMAL",
    },
    wf_names: {
      NEW: "NEW",
      VISIT_STARTED: "VISIT STARTED",
      ISSUE_FOUND: "ISSUE FOUND",
      REPAIRED: "REPAIRED",
      ESCALATED: "ESCALATED",
      CLOSED: "CLOSED",
    },
  },
};

const state = {
  lang: "hi",
  transformers: [],
  alerts: [],
  openAlertCount: 0,
  actions: [],
  modelInfo: null,
  dtFilter: "ALL",
  alertFilter: "OPEN",
  mapFilter: "ALL",
  selectedSimId: "DT-JLN-03",
  simOverrides: {},
  alertOverrides: {},
  kaggleSampleCursor: 0,
  detailChart: null,
  map: null,
  markersLayer: null,
  // Protection simulation local timers (3s danger trip, 5s cooldown restore)
  dangerStartMs: null,
  safeStartMs: null,
  simTickHandle: null,
  simCommitInFlight: false,
  currentModalDtId: null,
};

function t(key) {
  return I18N[state.lang][key] || key;
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(el._timer);
  el._timer = setTimeout(() => el.classList.add("hidden"), 2800);
}

async function apiFetch(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const errText = await res.text();
    throw new Error(errText || `HTTP ${res.status}`);
  }
  return res.json();
}

function applyTranslations() {
  document.documentElement.lang = state.lang;
  document.getElementById("langLabel").textContent = state.lang === "hi" ? "English" : "हिंदी";
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (I18N[state.lang][key]) {
      el.textContent = I18N[state.lang][key];
    }
  });
  const navAlerts = document.querySelector('[data-tab="alerts"] .nav-txt');
  navAlerts.innerHTML = `${t("nav_alerts")} (<span id="navAlertBadge">${state.openAlertCount}</span>)`;

  renderTransformers();
  renderAlerts();
  renderSimTransformerSelect();
  updateSliderLabels();
  updateSimRelayVisuals();
  renderModelProof();
  renderMapMarkers();
  if (state.currentModalDtId && !document.getElementById("detailModal").classList.contains("hidden")) {
    openTransformerModal(state.currentModalDtId, true);
  }
}

async function loadAllData() {
  try {
    const alertUrl =
      state.alertFilter === "HIGH_RISK"
        ? "/api/alerts?status=ALL&severity=HIGH_RISK"
        : `/api/alerts?status=${encodeURIComponent(state.alertFilter)}`;
    const [dtRes, alRes, actRes, allOpen] = await Promise.all([
      apiFetch("/api/transformers"),
      apiFetch(alertUrl),
      apiFetch("/api/actions?limit=20"),
      apiFetch("/api/alerts?status=OPEN"),
    ]);
    state.transformers = (dtRes.transformers || []).map((dt) =>
      state.simOverrides[dt.id] ? { ...dt, ...state.simOverrides[dt.id] } : dt
    );
    const rank = { HIGH_RISK: 1, WARNING: 2, NORMAL: 3 };
    state.transformers.sort((a, b) => {
      const rDiff = (rank[a.status] || 3) - (rank[b.status] || 3);
      if (rDiff !== 0) return rDiff;
      return (b.risk_score || 0) - (a.risk_score || 0);
    });
    state.alerts = (alRes.alerts || []).map((a) => {
      const ov = state.alertOverrides[String(a.id)];
      if (!ov) return a;
      return {
        ...a,
        workflow_status: ov.alert.workflow_status,
        assigned_to: ov.alert.assigned_to,
        updated_at: ov.alert.updated_at,
        logs: ov.logs || a.logs || [],
      };
    });
    state.actions = actRes.actions || [];
    state.openAlertCount = (allOpen.alerts || []).filter((a) => {
      const ov = state.alertOverrides[String(a.id)];
      const wf = ov ? ov.alert.workflow_status : a.workflow_status;
      return !["REPAIRED", "CLOSED"].includes(wf);
    }).length;

    document.getElementById("statTotal").textContent = state.transformers.length;
    document.getElementById("statHighRisk").textContent = state.transformers.filter((x) => x.status === "HIGH_RISK").length;
    document.getElementById("statWarning").textContent = state.transformers.filter((x) => x.status === "WARNING").length;
    document.getElementById("statNormal").textContent = state.transformers.filter((x) => x.status === "NORMAL").length;
    document.getElementById("navAlertBadge").textContent = state.openAlertCount;

    renderTransformers();
    renderAlerts();
    renderAuditLogs();
    renderSimTransformerSelect();
    updateSimRelayVisuals();
    renderMapMarkers();
  } catch (err) {
    showToast(`API Error: ${err.message}`);
  }
}

function renderTransformers() {
  const container = document.getElementById("transformerList");
  const filtered = state.transformers.filter((dt) => {
    if (state.dtFilter === "ALL") return true;
    return dt.status === state.dtFilter;
  });

  container.innerHTML = filtered
    .map((dt) => {
      const name = state.lang === "hi" ? dt.name_hi : dt.name_en;
      const village = state.lang === "hi" ? dt.village_hi : dt.village_en;
      const statusTxt = t("status_names")[dt.status] || dt.status;
      const nonCritOn = dt.non_critical_load_on === 1;
      return `
        <article class="dt-card ${dt.status}" data-dt-id="${dt.id}">
          <div class="dt-top">
            <div>
              <span class="dt-code">${dt.id} • ${dt.capacity_kva} kVA</span>
              <h3 class="dt-name">${name}</h3>
              <p class="dt-village">📍 ${village}</p>
            </div>
            <span class="status-badge ${dt.status}">${statusTxt}</span>
          </div>
          <div class="dt-metrics-row">
            <div class="dt-metric">
              <span>${t("load_short")}</span>
              <strong>${dt.load_pct ?? "-"}%</strong>
              <span class="dt-sub-val">${dt.load_pct != null ? `${Math.round((dt.capacity_kva * dt.load_pct) / 100)}/${dt.capacity_kva} kVA` : ""}</span>
            </div>
            <div class="dt-metric">
              <span>${t("temp_short")}</span>
              <strong>${dt.oil_temp_c ?? "-"}°C</strong>
            </div>
            <div class="dt-metric">
              <span>${t("risk_short")}</span>
              <strong>${dt.risk_score ?? "-"}%</strong>
            </div>
          </div>
          <div class="dt-bottom">
            <span class="load-pill on">✓ ${t("crit_on")}</span>
            <span class="load-pill ${nonCritOn ? "on" : "off"}">
              ${nonCritOn ? t("noncrit_on") : "⛔ " + t("noncrit_off")}
            </span>
          </div>
        </article>
      `;
    })
    .join("");

  container.querySelectorAll(".dt-card").forEach((card) => {
    card.addEventListener("click", () => openTransformerModal(card.dataset.dtId));
  });
}

function renderAlerts() {
  const container = document.getElementById("alertsList");
  if (!state.alerts.length) {
    container.innerHTML = `<div class="sim-card"><p class="muted-text">${t("no_alerts")}</p></div>`;
    return;
  }

  container.innerHTML = state.alerts
    .map((a) => {
      const dtName = state.lang === "hi" ? a.name_hi : a.name_en;
      const village = state.lang === "hi" ? a.village_hi : a.village_en;
      const issue = state.lang === "hi" ? a.issue_hi : a.issue_en;
      const rec = state.lang === "hi" ? a.recommended_action_hi : a.recommended_action_en;
      const sevTxt = t("status_names")[a.severity] || a.severity;
      const wfTxt = t("wf_names")[a.workflow_status] || a.workflow_status;
      const isClosed = ["REPAIRED", "CLOSED"].includes(a.workflow_status);

      return `
        <article class="alert-card ${a.severity} ${isClosed ? "closed" : ""}" data-alert-id="${a.id}">
          <div class="alert-head">
            <div>
              <span class="dt-code">${a.transformer_id} • ${village}</span>
              <h3 class="dt-name">${dtName}</h3>
            </div>
            <span class="status-badge ${a.severity}">${sevTxt} (${a.risk_score}%)</span>
          </div>
          <p class="alert-issue">${issue}</p>
          <div class="alert-rec">👉 ${rec}</div>
          <div class="alert-meta">
            <span class="wf-badge">${wfTxt}</span>
            <span>👷 ${a.assigned_to}</span>
            <span>🕒 ${a.updated_at}</span>
          </div>
          <div class="action-note-row">
            <input type="text" class="alert-note-input" placeholder="${t("note_placeholder")}" />
          </div>
          <div class="action-btn-grid">
            <button type="button" class="wf-btn primary ${a.workflow_status === "VISIT_STARTED" ? "active-stage" : ""}" data-action="VISIT_STARTED">${t("btn_visit")}</button>
            <button type="button" class="wf-btn warn ${a.workflow_status === "ISSUE_FOUND" ? "active-stage" : ""}" data-action="ISSUE_FOUND">${t("btn_issue")}</button>
            <button type="button" class="wf-btn success ${a.workflow_status === "REPAIRED" ? "active-stage" : ""}" data-action="REPAIRED">${t("btn_repair")}</button>
            <button type="button" class="wf-btn ${a.workflow_status === "ESCALATED" ? "active-stage" : ""}" data-action="ESCALATED">${t("btn_escalate")}</button>
            <button type="button" class="wf-btn ${a.workflow_status === "CLOSED" ? "active-stage" : ""}" data-action="CLOSED">${t("btn_close")}</button>
          </div>
          <div class="alert-saved-logs">
            <div class="alert-saved-logs-title">${t("saved_updates_title")}</div>
            ${
              (a.logs || []).length
                ? (a.logs || [])
                    .slice(0, 4)
                    .map(
                      (l) => `
                    <div class="alert-log-entry">
                      <strong>${t("wf_names")[l.action_type] || l.action_type}</strong> • ${l.actor_name}: <em>${l.notes}</em>
                      <span class="muted-text">(${l.created_at})</span>
                    </div>`
                    )
                    .join("")
                : `<div class="muted-text">${t("no_updates_yet")}</div>`
            }
          </div>
        </article>
      `;
    })
    .join("");

  container.querySelectorAll(".wf-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const card = btn.closest(".alert-card");
      const alertId = card.dataset.alertId;
      const actionType = btn.dataset.action;
      const note = card.querySelector(".alert-note-input").value.trim();
      const actor = document.getElementById("linemanNameInput").value.trim() || "Ramesh Kumar (Lineman)";
      try {
        const res = await apiFetch(`/api/alerts/${alertId}/action`, {
          method: "POST",
          body: JSON.stringify({ action_type: actionType, actor_name: actor, notes: note }),
        });
        state.alertOverrides[String(alertId)] = res;
        if (["REPAIRED", "CLOSED"].includes(actionType)) {
          const alertObj = state.alerts.find((x) => String(x.id) === String(alertId));
          if (alertObj) {
            state.simOverrides[alertObj.transformer_id] = {
              protection_state: "NORMAL",
              critical_load_on: 1,
              non_critical_load_on: 1,
              load_pct: 58.0,
              oil_temp_c: 35.0,
              voltage_v: 230.0,
              risk_score: 14.0,
              status: "NORMAL",
            };
          }
        }
        showToast(`${t("saved_db")} (${t("wf_names")[actionType]})`);
        await loadAllData();
      } catch (err) {
        showToast(`Error: ${err.message}`);
      }
    });
  });
}

function renderAuditLogs() {
  const list = document.getElementById("auditLogList");
  list.innerHTML = state.actions
    .map((l) => {
      const dtName = state.lang === "hi" ? l.name_hi : l.name_en;
      return `
        <div class="audit-item">
          <div class="audit-top">
            <span>${l.transformer_id} (${dtName}) — ${l.action_type}</span>
            <span class="muted-text">${l.created_at}</span>
          </div>
          <div>${l.actor_name}: ${l.notes}</div>
        </div>
      `;
    })
    .join("");
}

/* ===== FEATURE 3: PROTECTION SIMULATOR ===== */
function renderSimTransformerSelect() {
  const sel = document.getElementById("simTransformerSelect");
  if (!state.transformers.length) return;
  const current = state.selectedSimId || state.transformers[0].id;
  sel.innerHTML = state.transformers
    .map((dt) => {
      const label = state.lang === "hi" ? `${dt.id} — ${dt.name_hi}` : `${dt.id} — ${dt.name_en}`;
      return `<option value="${dt.id}">${label}</option>`;
    })
    .join("");
  sel.value = current;
  state.selectedSimId = sel.value;
}

function getSelectedSimDt() {
  return state.transformers.find((x) => x.id === state.selectedSimId) || state.transformers[0];
}

function updateSimRelayVisuals() {
  const dt = getSelectedSimDt();
  if (!dt) return;
  document.getElementById("simCritName").textContent =
    state.lang === "hi" ? dt.critical_load_name_hi : dt.critical_load_name_en;
  document.getElementById("simNonCritName").textContent =
    state.lang === "hi" ? dt.non_critical_load_name_hi : dt.non_critical_load_name_en;

  const nonCritBox = document.getElementById("nonCriticalRelayBox");
  const nonCritLed = document.getElementById("nonCritLed");
  const nonCritState = document.getElementById("simNonCritState");
  const protStateEl = document.getElementById("simProtState");

  const isOn = dt.non_critical_load_on === 1;
  nonCritBox.classList.toggle("on", isOn);
  nonCritBox.classList.toggle("isolated", !isOn);
  nonCritLed.classList.toggle("off", !isOn);
  nonCritState.textContent = isOn
    ? state.lang === "hi" ? "चालू (ON)" : "ON"
    : state.lang === "hi" ? "बंद / अलग किया गया (ISOLATED)" : "ISOLATED (OFF)";
  protStateEl.textContent = t("prot_states")[dt.protection_state] || dt.protection_state;
}

function syncSlidersToSelectedDt() {
  const dt = getSelectedSimDt();
  if (!dt) return;
  document.getElementById("simLoadSlider").value = Math.round(dt.load_pct || 60);
  document.getElementById("simTempSlider").value = Math.round(dt.oil_temp_c || 36);
  document.getElementById("simVoltSlider").value = Math.round(dt.voltage_v || 230);
  updateSliderLabels();
  previewRiskScore();
  updateSimRelayVisuals();
}

function updateSliderLabels() {
  const loadPct = Number(document.getElementById("simLoadSlider").value);
  const dt = getSelectedSimDt();
  const cap = dt ? dt.capacity_kva : 100;
  const usedKva = Math.round((cap * loadPct) / 100);
  let loadLabel = `${usedKva}/${cap} kVA • ${loadPct}%`;
  if (loadPct >= 100) {
    const over = loadPct - 100;
    loadLabel += state.lang === "hi" ? ` (+${over}% ओवरलोड!)` : ` (+${over}% OVERLOAD!)`;
  } else {
    loadLabel += state.lang === "hi" ? " (सीमा में)" : " (Safe)";
  }
  document.getElementById("simLoadVal").textContent = loadLabel;
  document.getElementById("simTempVal").textContent = `${document.getElementById("simTempSlider").value}°C`;
  document.getElementById("simVoltVal").textContent = `${document.getElementById("simVoltSlider").value} V`;
}

async function previewRiskScore() {
  const load_pct = Number(document.getElementById("simLoadSlider").value);
  const oil_temp_c = Number(document.getElementById("simTempSlider").value);
  const avg_voltage_v = Number(document.getElementById("simVoltSlider").value);
  try {
    const res = await apiFetch("/api/predict-risk", {
      method: "POST",
      body: JSON.stringify({ load_pct, oil_temp_c, avg_voltage_v }),
    });
    document.getElementById("simRiskScore").textContent = `${res.risk_score}%`;
    document.getElementById("simRfProb").textContent = `${res.ml_rf_probability}%`;
    const badge = document.getElementById("simStatusBadge");
    badge.className = `status-badge ${res.status}`;
    badge.textContent = t("status_names")[res.status] || res.status;
  } catch (_) {}
}

function startProtectionLoop() {
  if (state.simTickHandle) clearInterval(state.simTickHandle);
  state.simTickHandle = setInterval(async () => {
    const protPanel = document.getElementById("tab-protection");
    if (!protPanel || !protPanel.classList.contains("active")) {
      state.dangerStartMs = null;
      state.safeStartMs = null;
      return;
    }
    if (state.simCommitInFlight) return;

    const dt = getSelectedSimDt();
    if (!dt) return;
    const load_pct = Number(document.getElementById("simLoadSlider").value);
    const oil_temp_c = Number(document.getElementById("simTempSlider").value);
    const avg_voltage_v = Number(document.getElementById("simVoltSlider").value);

    const isDanger = load_pct >= 100 || oil_temp_c >= 55;
    const isSafe = load_pct < 80 && oil_temp_c < 45;
    const isIsolated = dt.non_critical_load_on === 0;
    const banner = document.getElementById("simTimerBanner");
    const timerTxt = document.getElementById("simTimerText");
    const now = Date.now();

    if (isDanger) {
      state.safeStartMs = null;
      if (!isIsolated) {
        if (!state.dangerStartMs) state.dangerStartMs = now;
        const elapsed = (now - state.dangerStartMs) / 1000;
        banner.className = "timer-banner danger";
        if (elapsed >= 3.0) {
          timerTxt.textContent =
            state.lang === "hi"
              ? "⚡ 3 सेकंड लगातार खतरा पूरा! गैर-जरूरी लोड काट दिया गया — जरूरी लोड चालू है।"
              : "⚡ 3s sustained danger confirmed! Non-critical load ISOLATED — critical load stays ON.";
          state.dangerStartMs = null;
          state.simCommitInFlight = true;
          try {
            await commitProtectionStep(dt.id, load_pct, oil_temp_c, elapsed, 0, avg_voltage_v);
          } finally {
            state.simCommitInFlight = false;
          }
        } else {
          const rem = (3.0 - elapsed).toFixed(1);
          timerTxt.textContent =
            state.lang === "hi"
              ? `🚨 खतरनाक ओवरलोड! गैर-जरूरी लोड कटने में ${rem} सेकंड शेष...`
              : `🚨 Dangerous overload! Isolating non-critical load in ${rem}s...`;
        }
      } else {
        banner.className = "timer-banner danger";
        timerTxt.textContent =
          state.lang === "hi"
            ? "🛡️ सुरक्षा सक्रिय: गैर-जरूरी लोड कटा हुआ है। जरूरी लोड सुरक्षित रूप से चालू है।"
            : "🛡️ Protection active: Non-critical load isolated. Critical load remains ON.";
      }
    } else if (isSafe && isIsolated) {
      state.dangerStartMs = null;
      if (!state.safeStartMs) state.safeStartMs = now;
      const elapsed = (now - state.safeStartMs) / 1000;
      banner.className = "timer-banner warn";
      if (elapsed >= 5.0) {
        timerTxt.textContent =
          state.lang === "hi"
            ? "✅ 5 सेकंड सुरक्षित कूलडाउन पूरा! गैर-जरूरी लोड पुनः चालू किया गया।"
            : "✅ 5s safe cooldown complete! Non-critical load RESTORED automatically.";
        state.safeStartMs = null;
        state.simCommitInFlight = true;
        try {
          await commitProtectionStep(dt.id, load_pct, oil_temp_c, 0, elapsed, avg_voltage_v);
        } finally {
          state.simCommitInFlight = false;
        }
      } else {
        const rem = (5.0 - elapsed).toFixed(1);
        timerTxt.textContent =
          state.lang === "hi"
            ? `⏳ सुरक्षित कूलडाउन जारी... ${rem} सेकंड में गैर-जरूरी लोड बहाल होगा`
            : `⏳ Safe cooldown in progress... restoring non-critical load in ${rem}s`;
      }
    } else if (!isSafe && !isDanger) {
      state.dangerStartMs = null;
      state.safeStartMs = null;
      banner.className = "timer-banner warn";
      timerTxt.textContent =
        state.lang === "hi"
          ? "⚠️ चेतावनी: लोड/तापमान सामान्य से अधिक है। लाइनमैन अलर्ट भेजा गया।"
          : "⚠️ Warning: Load/temp elevated above 80%/45°C. Lineman alert flagged.";
    } else {
      state.dangerStartMs = null;
      state.safeStartMs = null;
      banner.className = "timer-banner safe";
      timerTxt.textContent = t("timer_idle");
    }
  }, 450);
}

async function commitProtectionStep(id, load_pct, oil_temp_c, dangerSec, safeSec, avg_voltage_v) {
  try {
    const res = await apiFetch("/api/protection/simulate", {
      method: "POST",
      body: JSON.stringify({
        transformer_id: id,
        load_pct,
        oil_temp_c,
        sustained_danger_sec: dangerSec,
        safe_cooldown_sec: safeSec,
        avg_voltage_v,
      }),
    });
    state.simOverrides[id] = {
      protection_state: res.protection_state,
      critical_load_on: res.critical_load_on ? 1 : 0,
      non_critical_load_on: res.non_critical_load_on ? 1 : 0,
      load_pct,
      oil_temp_c,
      voltage_v: avg_voltage_v,
      risk_score: res.risk?.risk_score,
      status: res.risk?.status,
    };
    if (res.event_logged === "AUTO_ISOLATED") {
      showToast(state.lang === "hi" ? "🛡️ गैर-जरूरी लोड स्वतः बंद किया गया!" : "🛡️ Non-critical load isolated!");
    } else if (res.event_logged === "AUTO_RESTORED") {
      showToast(state.lang === "hi" ? "✅ गैर-जरूरी लोड सुरक्षित बहाल!" : "✅ Non-critical load restored!");
    }
    await loadAllData();
    return res;
  } catch (err) {
    showToast(`Error: ${err.message}`);
    return null;
  }
}

/* ===== MODEL PROOF CARD ===== */
async function loadModelInfo() {
  try {
    state.modelInfo = await apiFetch("/api/model-info");
    renderModelProof();
  } catch (_) {}
}

function renderModelProof() {
  if (!state.modelInfo) return;
  const m = state.modelInfo.metrics;
  const rf = m.models.random_forest;
  document.getElementById("modelDatasetMeta").textContent =
    state.lang === "hi"
      ? `${m.dataset.total_merged_active_rows.toLocaleString()} असली सेंसर रीडिंग पर प्रशिक्षित (${m.dataset.alarm_rows.toLocaleString()} वास्तविक खराबी घटनाएँ) • ${m.dataset.test_rows.toLocaleString()} अलग दिनों पर परीक्षित`
      : `Trained on ${m.dataset.total_merged_active_rows.toLocaleString()} real 15-min readings (${m.dataset.alarm_rows.toLocaleString()} real alarms) • Tested on ${m.dataset.test_rows.toLocaleString()} unseen-day rows`;

  document.getElementById("modelMetricsGrid").innerHTML = `
    <div class="metric-tile"><span>${state.lang === "hi" ? "सटीकता (Accuracy)" : "Test Accuracy"}</span><strong>${(rf.accuracy * 100).toFixed(1)}%</strong></div>
    <div class="metric-tile"><span>${state.lang === "hi" ? "खतरा पकड़ा (Recall)" : "Faults Caught"}</span><strong>${(rf.recall * 100).toFixed(1)}%</strong></div>
    <div class="metric-tile"><span>${state.lang === "hi" ? "AI स्कोर (AUC)" : "Reliability (AUC)"}</span><strong>${rf.roc_auc.toFixed(3)}</strong></div>
    <div class="metric-tile"><span>${state.lang === "hi" ? "संतुलन (F1)" : "Balance (F1)"}</span><strong>${rf.f1_score.toFixed(3)}</strong></div>
  `;

  const topFeats = Object.entries(m.feature_importance).slice(0, 6);
  const maxImp = topFeats[0] ? topFeats[0][1] : 1;
  document.getElementById("featureImportanceBars").innerHTML = topFeats
    .map(
      ([name, val]) => `
      <div class="feat-bar-row">
        <span class="feat-bar-name">${name}</span>
        <div class="feat-bar-track"><div class="feat-bar-fill" style="width:${(val / maxImp) * 100}%"></div></div>
        <strong>${(val * 100).toFixed(1)}%</strong>
      </div>
    `
    )
    .join("");
}

/* ===== FEATURE 5: LEAFLET VILLAGE MAP ===== */
function ensureMapInitialized() {
  if (state.map) {
    setTimeout(() => state.map.invalidateSize(), 120);
    return;
  }
  state.map = L.map("villageMap").setView([26.06, 79.42], 10);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: "&copy; OpenStreetMap contributors",
    maxZoom: 18,
  }).addTo(state.map);
  state.markersLayer = L.layerGroup().addTo(state.map);
  renderMapMarkers();
}

function renderMapMarkers() {
  if (!state.markersLayer) return;
  state.markersLayer.clearLayers();
  const filtered = state.transformers.filter((dt) => {
    if (state.mapFilter === "ALL") return true;
    if (state.mapFilter === "ISOLATED") return dt.non_critical_load_on === 0;
    return dt.status === state.mapFilter;
  });

  filtered.forEach((dt) => {
    const color =
      dt.status === "HIGH_RISK" ? "#dc2626" : dt.status === "WARNING" ? "#d97706" : "#16a34a";
    const marker = L.circleMarker([dt.latitude, dt.longitude], {
      radius: 11,
      fillColor: color,
      color: "#ffffff",
      weight: 2.5,
      opacity: 1,
      fillOpacity: 0.92,
    });
    const name = state.lang === "hi" ? dt.name_hi : dt.name_en;
    const village = state.lang === "hi" ? dt.village_hi : dt.village_en;
    const statusTxt = t("status_names")[dt.status] || dt.status;
    const nonCritTxt = dt.non_critical_load_on === 1 ? t("noncrit_on") : t("noncrit_off");
    marker.bindPopup(
      `<strong>${dt.id}: ${name}</strong><br/>${village}<br/>${t("load_short")}: ${dt.load_pct}% | ${t("temp_short")}: ${dt.oil_temp_c}°C<br/>${statusTxt} • ${nonCritTxt}<br/><button type="button" class="popup-detail-btn" data-dt-id="${dt.id}">${t("view_details")}</button>`
    );
    marker.on("popupopen", (e) => {
      const btn = e.popup.getElement()?.querySelector(".popup-detail-btn");
      if (btn) {
        btn.addEventListener("click", () => openTransformerModal(dt.id));
      }
    });
    marker.on("click", () => {
      marker.openPopup();
    });
    marker.on("dblclick", () => openTransformerModal(dt.id));
    marker.addTo(state.markersLayer);
  });
}

/* ===== TRANSFORMER DETAIL MODAL ===== */
async function openTransformerModal(dtId, preserveReplayBox = false) {
  if (!dtId) return;
  state.currentModalDtId = dtId;
  const modal = document.getElementById("detailModal");
  if (!preserveReplayBox) {
    document.getElementById("replayResultBox").classList.add("hidden");
  }
  modal.classList.remove("hidden");

  try {
    const data = await apiFetch(`/api/transformers/${dtId}`);
    const dt = data.transformer;
    const tel = data.latest_telemetry || {};
    document.getElementById("modalDtId").textContent = `${dt.id} • ${dt.feeder_name}`;
    document.getElementById("modalDtTitle").textContent =
      state.lang === "hi" ? dt.name_hi : dt.name_en;
    document.getElementById("modalDtVillage").textContent =
      state.lang === "hi" ? dt.village_hi : dt.village_en;

    const alertBox = document.getElementById("modalAlertBox");
    const openAlert = (data.alerts || []).find((a) => !["REPAIRED", "CLOSED"].includes(a.workflow_status));
    if (openAlert) {
      const issue = state.lang === "hi" ? openAlert.issue_hi : openAlert.issue_en;
      const rec = state.lang === "hi" ? openAlert.recommended_action_hi : openAlert.recommended_action_en;
      alertBox.className = `modal-alert-box ${openAlert.severity}`;
      alertBox.innerHTML = `<strong>${t("status_names")[openAlert.severity] || openAlert.severity}:</strong> ${issue}<br/>👉 ${rec}`;
    } else {
      alertBox.className = "modal-alert-box hidden";
      alertBox.innerHTML = "";
    }

    document.getElementById("modalMetricsRow").innerHTML = `
      <div class="metric-tile"><span>${t("load_short")}</span><strong>${tel.load_pct ?? "-"}%</strong></div>
      <div class="metric-tile"><span>${t("temp_short")}</span><strong>${tel.oil_temp_c ?? "-"}°C</strong></div>
      <div class="metric-tile"><span>${t("volt_short")}</span><strong>${tel.voltage_v ?? "-"}V</strong></div>
      <div class="metric-tile"><span>${t("risk_short")}</span><strong>${tel.risk_score ?? "-"}%</strong></div>
    `;

    const nonCritOn = dt.non_critical_load_on === 1;
    document.getElementById("modalLoadsRow").innerHTML = `
      <div class="load-pill on">✓ ${state.lang === "hi" ? dt.critical_load_name_hi : dt.critical_load_name_en} (${t("always_on")})</div>
      <div class="load-pill ${nonCritOn ? "on" : "off"}">${nonCritOn ? "✓" : "⛔"} ${state.lang === "hi" ? dt.non_critical_load_name_hi : dt.non_critical_load_name_en}</div>
    `;

    // Render Chart.js trend
    const history = data.telemetry_history || [];
    const labels = history.map((h) => (h.recorded_at || "").slice(11, 16));
    const loads = history.map((h) => h.load_pct);
    const temps = history.map((h) => h.oil_temp_c);

    if (state.detailChart) state.detailChart.destroy();
    const ctx = document.getElementById("detailTrendChart").getContext("2d");
    state.detailChart = new Chart(ctx, {
      type: "line",
      data: {
        labels,
        datasets: [
          { label: "Load %", data: loads, borderColor: "#0b2545", tension: 0.25 },
          { label: "Oil Temp °C", data: temps, borderColor: "#dc2626", tension: 0.25 },
        ],
      },
      options: { responsive: true, plugins: { legend: { position: "bottom" } } },
    });

    document.getElementById("modalLogsList").innerHTML = (data.action_logs || [])
      .slice(0, 6)
      .map(
        (l) => `
        <div class="audit-item">
          <div class="audit-top"><span>${l.action_type}</span><span class="muted-text">${l.created_at}</span></div>
          <div>${l.actor_name}: ${l.notes}</div>
        </div>`
      )
      .join("") || `<p class="muted-text">-</p>`;
  } catch (err) {
    showToast(`Error: ${err.message}`);
  }
}

/* ===== WIRE UP EVENTS ===== */
function initEvents() {
  // Tabs
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.tab;
      document.querySelectorAll(".nav-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      document.getElementById(`tab-${target}`).classList.add("active");
      if (target === "map") ensureMapInitialized();
      if (target === "protection") syncSlidersToSelectedDt();
    });
  });

  // Language toggle
  document.getElementById("langToggleBtn").addEventListener("click", () => {
    state.lang = state.lang === "hi" ? "en" : "hi";
    applyTranslations();
  });

  // Reset Demo
  document.getElementById("resetDemoBtn").addEventListener("click", async () => {
    try {
      await apiFetch("/api/demo/reset", { method: "POST" });
      state.simOverrides = {};
      state.alertOverrides = {};
      state.dangerStartMs = null;
      state.safeStartMs = null;
      showToast(state.lang === "hi" ? "डेमो डेटा रीसेट किया गया" : "Demo reset complete");
      await loadAllData();
      syncSlidersToSelectedDt();
    } catch (err) {
      showToast(`Error: ${err.message}`);
    }
  });

  // Transformer filters
  document.querySelectorAll("#transformerFilters .chip").forEach((c) => {
    c.addEventListener("click", () => {
      document.querySelectorAll("#transformerFilters .chip").forEach((x) => x.classList.remove("active"));
      c.classList.add("active");
      state.dtFilter = c.dataset.filter;
      renderTransformers();
    });
  });

  // Alert filters
  document.querySelectorAll("#alertFilters .chip").forEach((c) => {
    c.addEventListener("click", async () => {
      document.querySelectorAll("#alertFilters .chip").forEach((x) => x.classList.remove("active"));
      c.classList.add("active");
      state.alertFilter = c.dataset.alertFilter;
      await loadAllData();
    });
  });

  // Map filters
  document.querySelectorAll("#mapFilters .chip").forEach((c) => {
    c.addEventListener("click", () => {
      document.querySelectorAll("#mapFilters .chip").forEach((x) => x.classList.remove("active"));
      c.classList.add("active");
      state.mapFilter = c.dataset.mapFilter;
      renderMapMarkers();
    });
  });

  // Simulator controls
  document.getElementById("simTransformerSelect").addEventListener("change", (e) => {
    state.selectedSimId = e.target.value;
    state.dangerStartMs = null;
    state.safeStartMs = null;
    syncSlidersToSelectedDt();
  });

  ["simLoadSlider", "simTempSlider", "simVoltSlider"].forEach((id) => {
    document.getElementById(id).addEventListener("input", () => {
      updateSliderLabels();
      previewRiskScore();
    });
  });

  document.querySelectorAll(".preset-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const p = btn.dataset.preset;
      if (p === "normal") {
        document.getElementById("simLoadSlider").value = 55;
        document.getElementById("simTempSlider").value = 34;
        document.getElementById("simVoltSlider").value = 232;
      } else if (p === "warning") {
        document.getElementById("simLoadSlider").value = 86;
        document.getElementById("simTempSlider").value = 48;
        document.getElementById("simVoltSlider").value = 212;
      } else if (p === "overload") {
        document.getElementById("simLoadSlider").value = 112;
        document.getElementById("simTempSlider").value = 58;
        document.getElementById("simVoltSlider").value = 198;
      } else if (p === "recover") {
        document.getElementById("simLoadSlider").value = 50;
        document.getElementById("simTempSlider").value = 37;
        document.getElementById("simVoltSlider").value = 229;
      }
      updateSliderLabels();
      previewRiskScore();
    });
  });

  document.getElementById("simApplyNowBtn").addEventListener("click", async () => {
    const dt = getSelectedSimDt();
    if (!dt) return;
    const load_pct = Number(document.getElementById("simLoadSlider").value);
    const oil_temp_c = Number(document.getElementById("simTempSlider").value);
    const avg_voltage_v = Number(document.getElementById("simVoltSlider").value);
    const dangerSec = load_pct >= 100 || oil_temp_c >= 55 ? 3.5 : 0;
    const safeSec = load_pct < 80 && oil_temp_c < 45 ? 5.5 : 0;
    const res = await commitProtectionStep(dt.id, load_pct, oil_temp_c, dangerSec, safeSec, avg_voltage_v);
    if (res && !res.event_logged) {
      showToast(t("saved_db"));
    }
  });

  // Modal controls
  const closeModal = () => {
    document.getElementById("detailModal").classList.add("hidden");
    state.currentModalDtId = null;
  };
  document.getElementById("closeModalBtn").addEventListener("click", closeModal);
  document.getElementById("detailModal").addEventListener("click", (e) => {
    if (e.target.id === "detailModal") closeModal();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !document.getElementById("detailModal").classList.contains("hidden")) {
      closeModal();
    }
  });

  document.getElementById("openSimForDtBtn").addEventListener("click", () => {
    if (!state.currentModalDtId) return;
    state.selectedSimId = state.currentModalDtId;
    document.getElementById("detailModal").classList.add("hidden");
    document.querySelector('[data-tab="protection"]').click();
  });

  document.getElementById("replayKaggleBtn").addEventListener("click", async () => {
    const dtId = state.currentModalDtId;
    if (!dtId) return;
    try {
      const res = await apiFetch(
        `/api/kaggle-replay/${dtId}?sample_index=${state.kaggleSampleCursor++}`,
        { method: "POST" }
      );
      const box = document.getElementById("replayResultBox");
      const row = res.kaggle_row;
      const risk = res.assessment.risk;
      box.innerHTML = `
        <strong>Kaggle Real Row (${row.timestamp})</strong><br/>
        ${t("load_short")}: ${row.load_pct}% | ${t("temp_short")}: ${row.raw_oil_temp_c}°C | ${t("volt_short")}: ${row.avg_voltage_v}V | Neutral I: ${row.neutral_current_a}A<br/>
        Dataset Actual Alarm: <strong>${row.actual_alarm === 1 ? "ALARM" : "NORMAL"}</strong> →
        Model Output: <strong>${t("status_names")[risk.status] || risk.status} (${risk.risk_score}%)</strong>
      `;
      box.classList.remove("hidden");
      await loadAllData();
      if (state.currentModalDtId === dtId) {
        await openTransformerModal(dtId, true);
      }
    } catch (err) {
      showToast(`Error: ${err.message}`);
    }
  });
}

window.addEventListener("DOMContentLoaded", async () => {
  initEvents();
  await loadAllData();
  await loadModelInfo();
  applyTranslations();
  syncSlidersToSelectedDt();
  startProtectionLoop();
});
