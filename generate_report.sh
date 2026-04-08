#!/bin/bash
echo "---------------------------------------"
echo "   GRC RISK POSTURE SUMMARY REPORT"
echo "   Generated on: $(date)"
echo "---------------------------------------"
echo ""
printf "%-10s | %-30s | %-10s | %-10s\n" "ID" "RISK NAME" "SCORE" "STATUS"
echo "-----------------------------------------------------------------------"

# Use python to parse the JSON and print it pretty
python3 -c "
import json
with open('data/risk_register.json') as f:
    data = json.load(f)
    for r in data:
        print(f\"{r['risk_id']:<10} | {r['risk_name']:<30} | {r['residual_risk']:<10} | {r['status']}\")
"
echo "-----------------------------------------------------------------------"
