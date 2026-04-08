import json
import os
from datetime import datetime

HISTORY_FILE = 'data/risk_history.json'

def record_trend():
    if not os.path.exists('data/risk_register.json'):
        return

    with open('data/risk_register.json', 'r') as f:
        risks = json.load(f)

    # Calculate Total Organizational Risk Score
    total_score = sum(r.get('residual_risk', 0) for r in risks)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Load existing history or start new
    history = []
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            history = json.load(f)

    # Add new snapshot
    history.append({"timestamp": timestamp, "total_risk": total_score})

    # Keep only last 30 entries to keep it clean
    history = history[-30:]

    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=4)
    
    print(f"Trend Recorded: Total Risk Score is {total_score}")

if __name__ == "__main__":
    record_trend()