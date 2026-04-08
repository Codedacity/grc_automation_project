#!/bin/bash

echo "===================================================="
echo "   SENTINEL GRC: ENTERPRISE RISK AUTOMATION"
echo "===================================================="

# 1. Technical Detection
echo "[1/5] Running Security Scanner..."
python3 scripts/scanner.py

# 2. Risk Calculation & Audit Logging
echo "[2/5] Updating Risk Engine & Logging Audit Trail..."
python3 scripts/risk_engine.py

# 3. Data Visualization
echo "[3/5] Generating Risk Heat Map..."
python3 scripts/visualizer.py

# 4. Executive Reporting
echo "[4/5] Compiling Executive PDF Report..."
python3 scripts/pdf_report.py

# 5. Alerting
echo "[5/5] Checking Critical Thresholds..."
python3 scripts/notifier.py

echo "===================================================="
echo "Pipeline Complete: Check 'outputs/Executive_Risk_Report.pdf'"
echo "Audit Trail saved to: 'logs/compliance_audit_trail.csv'"
echo "===================================================="
