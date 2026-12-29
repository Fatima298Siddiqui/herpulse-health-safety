import json
import os
from datetime import datetime
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="HerPulse | Under-Researched Women's Health & Dual-Mode Safety Console",
    page_icon="🩺",
    layout="wide",
)

DATA_FILE = "health_safety_data.json"

DEFAULT_DATA = {
    "cohort_records": [
        {"patient_token": "PT-001", "age_group": "18-24", "region": "Rural / Isolated", "condition_track": "Endometriosis", "years_undiagnosed": 6.5, "pain_score": 9, "fatigue_score": 8, "cycle_irregular": True, "follow_up_needed": True, "logged_date": "2026-12-20"},
        {"patient_token": "PT-002", "age_group": "25-34", "region": "Semi-Urban", "condition_track": "Adenomyosis", "years_undiagnosed": 5.0, "pain_score": 8, "fatigue_score": 7, "cycle_irregular": True, "follow_up_needed": True, "logged_date": "2026-12-21"},
        {"patient_token": "PT-003", "age_group": "18-24", "region": "Rural / Isolated", "condition_track": "PMDD (Premenstrual Dysphoric Disorder)", "years_undiagnosed": 4.0, "pain_score": 6, "fatigue_score": 9, "cycle_irregular": True, "follow_up_needed": True, "logged_date": "2026-12-22"},
        {"patient_token": "PT-004", "age_group": "35-44", "region": "Urban", "condition_track": "Endometriosis", "years_undiagnosed": 8.0, "pain_score": 8, "fatigue_score": 8, "cycle_irregular": True, "follow_up_needed": True, "logged_date": "2026-12-24"},
        {"patient_token": "PT-005", "age_group": "25-34", "region": "Rural / Isolated", "condition_track": "Chronic Pelvic Pain / Fibroids", "years_undiagnosed": 3.5, "pain_score": 7, "fatigue_score": 6, "cycle_irregular": False, "follow_up_needed": True, "logged_date": "2026-12-26"},
        {"patient_token": "PT-006", "age_group": "18-24", "region": "Urban", "condition_track": "PCOS & Metabolic Overlap", "years_undiagnosed": 2.5, "pain_score": 4, "fatigue_score": 5, "cycle_irregular": True, "follow_up_needed": False, "logged_date": "2026-12-27"},
    ],
    "safety_alerts": [
        {
            "alert_id": "SOS-101",
            "device_id": "NODE-ALIGARH-04",
            "zone_type": "Isolated Highway / Low-Signal Zone",
            "network_state": "OFFLINE (RF Mesh + Local Buffer)",
            "gps_coords": "27.8974° N, 78.0880° E",
            "trigger_type": "Hardware Tactile Button (3s Hold)",
            "synced_to_cloud": False,
            "timestamp": "2026-12-28 21:40",
        },
        {
            "alert_id": "SOS-102",
            "device_id": "NODE-CAMPUS-09",
            "zone_type": "Semi-Urban Transit",
            "network_state": "ONLINE (4G/Cloud Direct)",
            "gps_coords": "27.9135° N, 78.0782° E",
            "trigger_type": "Missed Check-In Timer",
            "synced_to_cloud": True,
            "timestamp": "2026-12-28 22:15",
        },
    ],
}

def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_DATA, f, indent=2)
        return DEFAULT_DATA
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

data = load_data()

st.sidebar.title("🩺 HerPulse Ops")
st.sidebar.caption("Under-Researched Women's Health & Isolated-Area Safety Console")

if st.sidebar.button("Reset Demo Data"):
    save_data(DEFAULT_DATA)
    st.rerun()

df_cohort = pd.DataFrame(data["cohort_records"])
df_alerts = pd.DataFrame(data["safety_alerts"])

st.title("🩺 HerPulse — Under-Researched Women's Health & Safety Console")
st.caption("Closing the Diagnostic Gap in Endometriosis, Adenomyosis & PMDD + Online/Offline Safety Telemetry")

total_patients = len(df_cohort)
high_priority_cases = int(df_cohort["follow_up_needed"].sum()) if not df_cohort.empty else 0
avg_delay = round(float(df_cohort["years_undiagnosed"].mean()), 1) if "years_undiagnosed" in df_cohort.columns else 4.9
offline_buffered = int((~df_alerts["synced_to_cloud"]).sum()) if not df_alerts.empty else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Active Study Cohort", f"{total_patients} Patients", "100% Tokenized / Anonymized")
c2.metric("Avg. Diagnostic Delay", f"{avg_delay} Years", "Highlighting overlooked conditions")
c3.metric("Priority Specialist Referrals", f"{high_priority_cases} Flagged", "Pain/Fatigue Score ≥ 7")
c4.metric("Offline Buffered SOS Packets", f"{offline_buffered} Queued", "Auto-syncs on signal recovery")

st.markdown("---")

tab_doctor, tab_safety, tab_json = st.tabs([
    "👩‍⚕️ Under-Researched Conditions Study Portal",
    "📡 Online/Offline Safety Hardware Simulator",
    "🗂️ Structured JSON Schema",
])

with tab_doctor:
    col_d1, col_d2 = st.columns([1, 1.4], gap="large")

    with col_d1:
        st.subheader("➕ Log Anonymized Study Entry")
        with st.form("cohort_form", clear_on_submit=True):
            token = st.text_input("Anonymized Patient Token", value=f"PT-{total_patients + 1:03d}")
            age_grp = st.selectbox("Age Group", ["18-24", "25-34", "35-44", "45+"])
            region = st.selectbox("Geographic Setting", ["Rural / Isolated", "Semi-Urban", "Urban"])
            track = st.selectbox(
                "Under-Researched Condition Track",
                [
                    "Endometriosis",
                    "Adenomyosis",
                    "PMDD (Premenstrual Dysphoric Disorder)",
                    "Chronic Pelvic Pain / Fibroids",
                    "PCOS & Metabolic Overlap",
                ],
            )
            delay_yrs = st.slider("Years Symptoms Went Undiagnosed", 0.0, 12.0, 4.5, step=0.5)
            pain = st.slider("Reported Pain Severity (1-10)", 1, 10, 7)
            fatigue = st.slider("Reported Fatigue Severity (1-10)", 1, 10, 7)
            irregular = st.checkbox("Severe Cycle / Flare-Up Pattern Observed", value=True)
            submitted_doc = st.form_submit_button("Add to Clinical Study Dataset", use_container_width=True)

            if submitted_doc:
                needs_followup = (pain >= 7) or (fatigue >= 8)
                new_rec = {
                    "patient_token": token.strip() or f"PT-{total_patients + 1:03d}",
                    "age_group": age_grp,
                    "region": region,
                    "condition_track": track,
                    "years_undiagnosed": delay_yrs,
                    "pain_score": pain,
                    "fatigue_score": fatigue,
                    "cycle_irregular": irregular,
                    "follow_up_needed": needs_followup,
                    "logged_date": datetime.now().strftime("%Y-%m-%d"),
                }
                data["cohort_records"].append(new_rec)
                save_data(data)
                st.rerun()

    with col_d2:
        st.subheader("📊 Symptom Severity & Diagnostic Delay by Condition")
        if not df_cohort.empty:
            cols_to_plot = [c for c in ["pain_score", "fatigue_score", "years_undiagnosed"] if c in df_cohort.columns]
            summary_df = (
                df_cohort.groupby("condition_track")[cols_to_plot]
                .mean()
                .round(1)
                .rename(
                    columns={
                        "pain_score": "Avg Pain (1-10)",
                        "fatigue_score": "Avg Fatigue (1-10)",
                        "years_undiagnosed": "Avg Years Undiagnosed",
                    }
                )
            )
            st.bar_chart(summary_df, height=240)
            st.dataframe(df_cohort, use_container_width=True, hide_index=True)

with tab_safety:
    col_s1, col_s2 = st.columns([1, 1.4], gap="large")

    with col_s1:
        st.subheader("🚨 Simulate Hardware Safety Trigger")
        with st.form("safety_form", clear_on_submit=True):
            dev_id = st.text_input("Hardware Node ID", value="NODE-ALIGARH-07")
            zone = st.selectbox("Environment Type", ["Isolated Highway / Low-Signal Zone", "Rural Village Outskirts", "Semi-Urban Transit"])
            is_offline = st.toggle("Simulate Cellular/Internet Dead Zone (Offline Mode)", value=True)
            trigger = st.selectbox("Hardware Trigger Mechanism", ["Hardware Tactile Button (3s Hold)", "Missed Check-In Timer", "Sudden Impact / Fall Sensor"])
            coords = st.text_input("Last Locked GPS Coordinates", value="27.8812° N, 78.0745° E")
            trigger_btn = st.form_submit_button("Dispatch Emergency Packet", use_container_width=True)

            if trigger_btn:
                net_label = "OFFLINE (RF Mesh + Local Buffer)" if is_offline else "ONLINE (4G/Cloud Direct)"
                new_alert = {
                    "alert_id": f"SOS-{100 + len(df_alerts) + 1}",
                    "device_id": dev_id.strip() or "NODE-01",
                    "zone_type": zone,
                    "network_state": net_label,
                    "gps_coords": coords.strip(),
                    "trigger_type": trigger,
                    "synced_to_cloud": not is_offline,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                }
                data["safety_alerts"].append(new_alert)
                save_data(data)
                st.rerun()

    with col_s2:
        st.subheader("🛰️ Live Telemetry & Offline Sync Queue")
        if offline_buffered > 0:
            st.warning(f"**{offline_buffered} SOS alert(s)** captured in an offline dead zone and held in local RF/EEPROM buffer.")
            if st.button("🔄 Simulate Signal Recovery (Flush Offline Buffer to Cloud)"):
                for alert in data["safety_alerts"]:
                    alert["synced_to_cloud"] = True
                    if "OFFLINE" in alert["network_state"]:
                        alert["network_state"] = "SYNCED (Recovered from Offline Buffer)"
                save_data(data)
                st.rerun()
        else:
            st.success("All safety hardware packets are synced with emergency responders.")
        st.dataframe(df_alerts, use_container_width=True, hide_index=True)
        with tab_json:
           st.caption("Structured JSON payload demonstrating privacy-tokenized clinical records and dual-mode safety telemetry:")
           st.code(json.dumps(data, indent=2), language="json")         
