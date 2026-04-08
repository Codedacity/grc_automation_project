import csv
import os
from datetime import datetime

AUDIT_LOG_FILE = 'logs/compliance_audit_trail.csv'

def log_changes(old_risks, new_risks):
    """Compares two risk register states and logs differences to a CSV."""
    
    # 1. Ensure logs directory exists
    os.makedirs('logs', exist_ok=True)

    # 2. Initialize the log file with headers if it doesn't exist
    if not os.path.exists(AUDIT_LOG_FILE):
        with open(AUDIT_LOG_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'Risk_ID', 'Field', 'Old_Value', 'New_Value', 'Reason'])

    changes_found = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 3. Create a lookup for old risks for faster comparison
    old_lookup = {r.get('risk_id'): r for r in old_risks if r.get('risk_id')}

    for new_risk in new_risks:
        r_id = new_risk.get('risk_id')
        if not r_id:
            continue
            
        old_risk = old_lookup.get(r_id)

        if old_risk:
            # Compare critical fields only
            for field in ['residual_risk', 'control_status', 'status']:
                # Use .get() to prevent KeyErrors if a field is missing in one version
                old_val = old_risk.get(field)
                new_val = new_risk.get(field)
                
                if old_val != new_val:
                    change = [
                        timestamp,
                        r_id,
                        field,
                        str(old_val), # Stringify to handle None or Int safely
                        str(new_val),
                        "Automated Scan Update"
                    ]
                    changes_found.append(change)

    #