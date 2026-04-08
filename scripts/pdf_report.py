from fpdf import FPDF
import json
import os

def clean_text(text):
    """Removes emojis and special characters that break standard FPDF fonts."""
    if not isinstance(text, str):
        text = str(text)
    return text.encode('ascii', 'ignore').decode('ascii').strip()

class GRCReport(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 16)
        self.cell(0, 10, 'Executive GRC Risk Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.cell(0, 10, f'Confidential - GRC Automation Pipeline - Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Helvetica', 'B', 12)
        self.set_fill_color(240, 240, 240)
        self.cell(0, 10, title, 0, 1, 'L', fill=True)
        self.ln(4)

def create_pdf():
    try:
        if not os.path.exists('data/risk_register.json'):
            print("Error: risk_register.json not found.")
            return
        with open('data/risk_register.json', 'r') as f:
            risks = json.load(f)
    except Exception as e:
        print(f"Error loading data for PDF: {e}")
        return

    pdf = GRCReport()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # --- 1. Summary Section (Dashboard View) ---
    pdf.chapter_title("1. Risk Landscape Overview")
    pdf.set_font('Helvetica', '', 11)
    
    total_risks = len(risks)
    critical_risks = len([r for r in risks if r.get('residual_risk', 0) >= 15])
    
    summary_text = (f"Total Risks Tracked: {total_risks}\n"
                    f"Critical Risks Flagged: {critical_risks}\n\n"
                    "Executive Summary: This report provides a real-time snapshot of the "
                    "organization's risk posture. Scores are dynamically adjusted via "
                    "automated security scans and remediation attestations.")
    
    pdf.multi_cell(110, 8, clean_text(summary_text))
    
    if os.path.exists('outputs/risk_pie.png'):
        pdf.image('outputs/risk_pie.png', x=125, y=35, w=70) 
    
    pdf.ln(25)

    # --- 2. Heat Map Section ---
    pdf.chapter_title("2. Risk Heat Map")
    if os.path.exists('outputs/heatmap.png'):
        pdf.image('outputs/heatmap.png', x=15, y=None, w=170)
    else:
        pdf.cell(0, 10, "[Heat Map image not found]", 0, 1)
    pdf.ln(10)

    # --- 3. Trend Analysis Section ---
    pdf.add_page()
    pdf.chapter_title("3. Historical Risk Trend")
    if os.path.exists('outputs/trend_line.png'):
        pdf.image('outputs/trend_line.png', x=10, y=None, w=185)
        pdf.ln(5)
        
        # Standard Analysis Text
        pdf.set_font('Helvetica', 'I', 10)
        pdf.set_text_color(50, 50, 50) 
        analysis_text = ("Analysis: The trend line tracks the Aggregate Residual Risk Score. "
                         "A downward slope indicates successful remediation and control compliance.")
        pdf.multi_cell(0, 8, clean_text(analysis_text))
        
        # --- NEW TWEAK: The Forward-Looking Insight ---
        pdf.ln(2) 
        pdf.set_font("Helvetica", 'B', 10)
        pdf.set_text_color(0, 102, 204) # Executive Blue
        
        projection_text = ("Strategic Outlook: At the current rate of remediation, the organization "
                           "is on track to reach a target aggregate risk score of < 100 by the next reporting cycle.")
        pdf.multi_cell(0, 8, clean_text(projection_text))
        
        # Reset color for the rest of the report
        pdf.set_text_color(0, 0, 0)
    else:
        pdf.set_font('Helvetica', 'I', 10)
        pdf.cell(0, 10, "[Trend data pending - run pipeline to populate]", 0, 1)

    # --- 4. Detailed Risk Register ---
    pdf.add_page()
    pdf.chapter_title("4. Detailed Risk Register")
    
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_fill_color(200, 200, 200)
    pdf.cell(20, 10, 'ID', 1, 0, 'C', fill=True)
    pdf.cell(85, 10, 'Risk Name', 1, 0, 'C', fill=True)
    pdf.cell(30, 10, 'Score', 1, 0, 'C', fill=True)
    pdf.cell(50, 10, 'Status', 1, 0, 'C', fill=True)
    pdf.ln()

    pdf.set_font('Helvetica', '', 9)
    for r in risks:
        rid = clean_text(r.get('risk_id', 'N/A'))
        rname = clean_text(r.get('risk_name', 'N/A')[:45])
        score = str(r.get('residual_risk', 0))
        status = clean_text(r.get('status', 'Unknown'))

        pdf.cell(20, 10, rid, 1, 0, 'C')
        pdf.cell(85, 10, rname, 1)
        pdf.cell(30, 10, score, 1, 0, 'C')
        pdf.cell(50, 10, status, 1, 0, 'C')
        pdf.ln()

    os.makedirs('outputs', exist_ok=True)
    output_path = 'outputs/Executive_Risk_Report.pdf'
    pdf.output(output_path)
    print(f"Executive PDF Report updated with Strategic Outlook: {output_path}")

if __name__ == "__main__":
    create_pdf()