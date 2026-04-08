import json
import matplotlib.pyplot as plt
import numpy as np
import os

def generate_heatmap():
    """Generates a 5x5 Heat Map of current risks."""
    if not os.path.exists('data/risk_register.json'):
        print("Error: risk_register.json not found. Skipping Heat Map.")
        return

    with open('data/risk_register.json', 'r') as f:
        risks = json.load(f)

    impacts = [r.get('impact', 0) for r in risks]
    likelihoods = [r.get('likelihood', 0) for r in risks]

    plt.figure(figsize=(8, 6))
    
    # Create background gradient
    x = np.linspace(0, 6, 100)
    y = np.linspace(0, 6, 100)
    X, Y = np.meshgrid(x, y)
    Z = X * Y
    plt.imshow(Z, interpolation='bilinear', origin='lower', cmap='RdYlGn_r', extent=[0.5, 5.5, 0.5, 5.5], alpha=0.3)

    plt.scatter(likelihoods, impacts, color='black', s=100, edgecolors='white', zorder=5)

    for r in risks:
        plt.text(r.get('likelihood', 0)+0.1, r.get('impact', 0)+0.1, r.get('risk_id', ''), fontsize=9, fontweight='bold')

    plt.title('Risk Register Heat Map')
    plt.xlabel('Likelihood')
    plt.ylabel('Impact')
    plt.xlim(0.5, 5.5)
    plt.ylim(0.5, 5.5)
    plt.grid(True, linestyle='--', alpha=0.6)
    
    plt.savefig('outputs/heatmap.png')
    plt.close()
    print("Heat Map generated: outputs/heatmap.png")

def generate_trend_line():
    """Generates a line graph showing total risk score over time."""
    if not os.path.exists('data/risk_history.json'):
        print("Note: No history found. Run pipeline again to see trends.")
        return

    with open('data/risk_history.json', 'r') as f:
        history = json.load(f)

    if not history: return

    dates = [entry['timestamp'] for entry in history]
    scores = [entry['total_risk'] for entry in history]

    plt.figure(figsize=(10, 4))
    plt.plot(dates, scores, marker='o', linestyle='-', color='#d9534f', linewidth=2)
    plt.fill_between(dates, scores, color='#d9534f', alpha=0.1)
    
    plt.title('Organizational Risk Trend (Total Residual Score)', fontsize=12)
    plt.ylabel('Aggregate Risk Score')
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    plt.savefig('outputs/trend_line.png')
    plt.close()
    print("Trend Line generated: outputs/trend_line.png")

def generate_risk_pie():
    """Generates a pie chart showing the distribution of risk statuses."""
    if not os.path.exists('data/risk_register.json'):
        return

    with open('data/risk_register.json', 'r') as f:
        risks = json.load(f)

    # Simplified status logic to match your specific status strings
    status_counts = {'Critical': 0, 'Warning': 0, 'Stable': 0}
    
    for r in risks:
        status_str = r.get('status', '').upper()
        if 'CRITICAL' in status_str or 'ACTION' in status_str:
            status_counts['Critical'] += 1
        elif 'WARNING' in status_str:
            status_counts['Warning'] += 1
        else:
            status_counts['Stable'] += 1

    # Remove categories with 0 counts for a cleaner pie
    labels = [k for k, v in status_counts.items() if v > 0]
    counts = [status_counts[k] for k in labels]
    
    color_map = {'Critical': '#d9534f', 'Warning': '#f0ad4e', 'Stable': '#5cb85c'}
    colors = [color_map[l] for l in labels]

    plt.figure(figsize=(6, 6))
    plt.pie(counts, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors, 
            wedgeprops={'edgecolor': 'white'}, textprops={'fontweight': 'bold'})
    plt.title('Risk Distribution by Status')
    
    os.makedirs('outputs', exist_ok=True)
    plt.savefig('outputs/risk_pie.png', transparent=True)
    plt.close()
    print("Risk Pie Chart generated: outputs/risk_pie.png")

if __name__ == "__main__":
    # The Triple-Threat Visualization Suite
    generate_heatmap()
    generate_trend_line()
    generate_risk_pie()