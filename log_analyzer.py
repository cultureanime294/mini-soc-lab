import json
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Mini SOC Dashboard", layout="wide")

st.title("🛡️ Mini SOC Dashboard")
st.caption("Defensive learning project. Use only on systems you own or are authorized to test.")

scan_path = Path("output/scan_results.json")
alerts_path = Path("output/alerts_scored.json")

left, right = st.columns(2)

with left:
    st.subheader("Network Scan Results")
    if scan_path.exists():
        scan = json.loads(scan_path.read_text(encoding="utf-8"))
        df = pd.DataFrame(scan.get("results", []))
        st.metric("Target", scan.get("target", ""))
        st.metric("Open Ports", int((df["open"] == True).sum()) if not df.empty and "open" in df.columns else 0)
        st.dataframe(df, use_container_width=True)
        if not df.empty and "open" in df.columns:
            open_df = df[df["open"] == True][["port", "service", "banner", "latency_ms"]]
            if not open_df.empty:
                st.subheader("Open Ports (Quick View)")
                st.dataframe(open_df, use_container_width=True)
    else:
        st.info("No scan results found. Run: python -m mini_soc.scanner 127.0.0.1")

with right:
    st.subheader("Alerts & MITRE ATT&CK")
    if alerts_path.exists():
        data = json.loads(alerts_path.read_text(encoding="utf-8"))
        alerts = data.get("alerts", [])
        df_a = pd.DataFrame(alerts) if alerts else pd.DataFrame([])
        st.metric("Total Alerts", len(alerts))
        st.metric("Risk Total", data.get("risk_total", 0))

        if not df_a.empty:
            # Flatten MITRE list for display and charting
            def mitre_ids(row):
                m = row.get("mitre", [])
                if isinstance(m, list):
                    return ", ".join([x.get("id","") for x in m if isinstance(x, dict)])
                return ""
            def mitre_names(row):
                m = row.get("mitre", [])
                if isinstance(m, list):
                    return ", ".join([x.get("name","") for x in m if isinstance(x, dict)])
                return ""
            df_a["mitre_ids"] = df_a.apply(mitre_ids, axis=1)
            df_a["mitre_names"] = df_a.apply(mitre_names, axis=1)

            st.dataframe(df_a, use_container_width=True)

            st.subheader("Alerts by Type")
            st.bar_chart(df_a["type"].value_counts())

            st.subheader("Alerts by Severity")
            if "severity" in df_a.columns:
                st.bar_chart(df_a["severity"].value_counts())

            st.subheader("MITRE Technique Counts")
            # explode techniques
            rows = []
            for a in alerts:
                for t in a.get("mitre", []) or []:
                    if isinstance(t, dict) and t.get("id"):
                        rows.append({"id": t.get("id"), "name": t.get("name")})
            if rows:
                df_t = pd.DataFrame(rows)
                df_t["label"] = df_t["id"] + " — " + df_t["name"]
                st.bar_chart(df_t["label"].value_counts())
            else:
                st.info("No MITRE mappings found in alerts yet.")
        else:
            st.info("No alerts to show yet. Generate logs and analyze them.")
    else:
        st.info("No alert results found. Run: python -m mini_soc.log_analyzer then python -m mini_soc.alerts")

st.divider()
st.subheader("Commands")
st.code(
"""pip install -r requirements.txt

python -m mini_soc.generate_sample_logs --out logs/sample_auth.log
python -m mini_soc.log_analyzer --log logs/sample_auth.log --config config.yaml --out output/alerts.json
python -m mini_soc.alerts --in output/alerts.json --out-json output/alerts_scored.json --out-txt output/alerts.txt

python -m mini_soc.scanner 127.0.0.1 --config config.yaml --out output/scan_results.json

streamlit run dashboard.py
""",
language="bash"
)
