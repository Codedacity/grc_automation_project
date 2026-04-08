# GRC Automation Project: Automated GRC Risk Orchestrator 🛡️

GRC Automation Project is a Python-based GRC (Governance, Risk, and Compliance) pipeline designed to bridge the gap between technical security scans and executive risk reporting.

## 🚀 The Technical Problem
Most Risk Registers are static spreadsheets. GRC Automation Project treats **Risk as Code**, allowing organizational risk posture to update dynamically based on real-time control validation.

## 🛠️ System Architecture
1. **Telemetry Ingestion**: Consumes JSON scan results from technical controls (MFA, S3 Configs, Patch Mgmt).
2. **Logic Engine**: Maps technical `control_names` to GRC `risk_ids`.
3. **Risk Calculus**: Automatically recalculates Residual Risk ($Impact \times Likelihood$) when controls are validated as "Compliant".
4. **Historical Logging**: Captures snapshots of organizational risk to track remediation velocity.
5. **Reporting**: Generates executive-ready PDF reports with Heat Maps and Trend Lines.

## 💻 Tech Stack
- **Language**: Python 3
- **Libraries**: Matplotlib (Visualization), FPDF (Report Generation), JSON (Data Modeling).
- **Automation**: Bash scripts for environment and project orchestration.

## 📂 Repository Structure
- `data/`: Persistent storage for Risk Register and history.
- `scripts/`: Core Python logic including the Risk Engine and PDF Generator.
- `outputs/`: Real-time scan results and generated visualizations.
- `samples/`: Example Executive PDF Reports for review.

## 🔧 How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the pipeline: 
   `python3 scripts/risk_engine.py && python3 scripts/trend_tracker.py && python3 scripts/pdf_report.py`

---
*Developed as part of a 10-week GRC Workshop to demonstrate automated risk architecture.*
