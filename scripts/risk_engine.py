import json
import os
from datetime import datetime

def update_risk_register():
    try:
        # 1. Load the files
        with open('data/risk_register.json', 'r') as f:
            risks = json.load(f)
        with open('outputs/latest_scan.json', 'r') as f:
            scan_data = json.load(f)
        
        scan_lookup = {item['control_name']: item['status'] for item in scan_data['checks']}
        print(f"DEBUG: Scan Lookup detected: {list(scan_lookup.keys())}")

        # 2. Forced Mapping Table
        # This ensures that even if the 'associated_control' field is missing, we find it.
        id_to_control = {
            "RSK-001": "MFA_Check",
            "RSK-003": "Phishing_Simulation_Training",
            "RSK-005": "Public_S3_Check",
            "RSK-007": "API_Key_Management"
        }

        updated_count = 0
        for risk in risks:
            rid = risk.get('risk_id')
            # Look for the control name via ID mapping first, then the JSON field
            control_name = id_to_control.get(rid, risk.get('associated_control'))

            if control_name in scan_lookup:
                status = scan_lookup[control_name]
                risk['control_status'] = status
                
                if status == "Compliant":
                    risk['likelihood'] = 2  # This is what causes the drop!
                    risk['status'] = "✅ Stable"
                else:
                    risk['likelihood'] = 5
                    risk['status'] = "⚠️ ACTION REQUIRED"
                
                risk['residual_risk'] = risk['impact'] * risk['likelihood']
                updated_count += 1

        # 3. Save it back
        with open('data/risk_register.json', 'w') as f:
            json.dump(risks, f, indent=4)
        
        print(f"SUCCESS: Risk Engine processed {updated_count} risks.")

    except Exception as e:
        print(f"CRITICAL ERROR: {e}")

if __name__ == "__main__":
    update_risk_register()