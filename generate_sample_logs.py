# Mini SOC Lab (Python) — Advanced Net+ / Sec+ Portfolio Project

A defensive, blue-team mini SOC toolkit that demonstrates:
- **Network visibility** (threaded TCP port scanning with safe rate limiting)
- **Threat detection** (auth log analysis for brute force + success-after-failure)
- **Alert enrichment** (risk scoring + **MITRE ATT&CK technique mapping**)
- **Visualization** (Streamlit dashboard)

> ✅ Use only on systems you own or have explicit authorization to test.

## Features
- Threaded TCP scanner with configurable ports/timeouts and JSON output
- Log analyzer that detects:
  - Brute-force attempts (threshold within time window)
  - Successful login after repeated failures (credential stuffing indicator)
- Alerts enriched with:
  - Severity + risk score
  - **MITRE ATT&CK techniques** (ID + name)
- Streamlit dashboard:
  - Open ports table
  - Alert table with MITRE mapping
  - Charts: alerts by type, severity, technique

## Quickstart

### 1) Install
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### 2) Generate sample logs (demo data)
```bash
python -m mini_soc.generate_sample_logs --out logs/sample_auth.log
```

### 3) Analyze + enrich alerts
```bash
python -m mini_soc.log_analyzer --log logs/sample_auth.log --config config.yaml --out output/alerts.json
python -m mini_soc.alerts --in output/alerts.json --out-json output/alerts_scored.json --out-txt output/alerts.txt
```

### 4) Run a safe scan (localhost example)
```bash
python -m mini_soc.scanner 127.0.0.1 --config config.yaml --out output/scan_results.json
```

### 5) Launch dashboard
```bash
streamlit run dashboard.py
```

## What to put on your resume
**Mini SOC Lab — Python Security Monitoring Toolkit**
- Built a threaded TCP port scanner and exported structured JSON scan results
- Parsed auth logs to detect brute-force and credential-stuffing patterns
- Enriched alerts with risk scoring and **MITRE ATT&CK technique mapping**
- Visualized findings in a Streamlit dashboard for analyst-style triage

## MITRE Mapping
See: `docs/mitre_mapping.md`

## Safety / Ethics
This project is designed for **defensive learning** and portfolio demonstration. Always get written permission before scanning networks you do not own.
