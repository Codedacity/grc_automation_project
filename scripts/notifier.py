import json
import os
from datetime import datetime

def check_for_alerts(threshold=15):
    # 1. Load the updated Risk Register
    try:
        if not os.path.exists('data/risk_register.json'):
            print("Error: Risk Register (data/risk_register.json) not found.")
            return
            
        with open('data/risk_register.json', 'r') as f:
            risk_register = json.load(f)
    except Exception as e:
        print(f"Error loading Risk Register: {e}")
        return

    print(f"\n--- GRC ALERT MONITOR (Threshold: {threshold}) ---")
    alerts_found = 0
    os.makedirs('logs', exist_ok=True)

    # 2. Iterate through risks and check scores
    for risk in risk_register:
        score = risk.get('residual_risk', 0)
        
        if score >= threshold:
            alerts_found += 1
            
            # Extract data safely with fallbacks
            risk_id = risk.get('risk_id', 'N/A')
            risk_name = risk.get('risk_name', 'Unnamed Risk')
            control_name = risk.get('associated_control', 'Unknown')
            control_status = risk.get('control_status', 'Not Scanned')
            last_updated = risk.get('last_updated', datetime.now().strftime("%Y-%m-%d"))

            # Executive Output
            print(f"\n[🚨 CRITICAL ALERT]")
            print(f"Risk ID:    {risk_id}")
            print(f"Risk Name:  {risk_name}")
            print(f"Score:      {score} (CRITICAL)")
            print(f"Control:    {control_name} is {control_status}")
            print(f"Action:     Immediate remediation required by SecOps.")
            
            # 3. Log the alert to a file for audit history
            try:
                with open('logs/alerts.log', 'a', encoding='utf-8') as log_file:
                    log_file.write(f"{last_updated} - ALERT - {risk_id} - Score: {score} - Control: {control_status}\n")
            except Exception as e:
                print(f"Failed to write to logs/alerts.log: {e}")

    # Final Summary
    if alerts_found == 0:
        print("All risks are within acceptable tolerance. No alerts triggered.")
    else:
        print(f"\nTotal Critical Alerts Found: {alerts_found}")