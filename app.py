import streamlit as st
import pandas as pd
import re
import os
import streamlit.components.v1 as components

# ===== HELPER FUNCTIONS =====
def validate_test_number(test_no):
    """
    Validates format: Letter + Month Number (1-12) - 2-digit Year - 2-digit Test Number
    Examples: J1-26-01, J6-26-01, O10-26-02
    """
    pattern = r'^[JFMASONDjfsond](1[0-2]|[1-9])-\d{2}-\d{2}$'
    return bool(re.match(pattern, test_no.strip()))

def generate_report_card(serial_no, test_no, student_data):
    """Renders exact Report Card design dynamically."""
    
    # Extract values with clean fallback handling
    name = student_data.get('name', 'N/A')
    roll_no = student_data.get('roll_no', 'N/A')
    test_score = student_data.get('test_score', 'N/A')
    subject = student_data.get('subject', 'CHEMISTRY')
    percentage = student_data.get('percentage', 'N/A')
    cls = student_data.get('class', 'X')
    rank = student_data.get('class_rank', 'N/A')
    section = student_data.get('section', 'N/A')
    
    card_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                background-color: #0d0d0d;
                font-family: 'Arial Black', 'Arial', sans-serif;
                display: flex;
                flex-direction: column;
                align-items: center;
                margin: 0;
                padding: 10px;
            }}
            .report-card {{
                background-color: #000000;
                color: #ffffff;
                width: 100%;
                max-width: 480px;
                border: 4px solid #d4af37;
                border-radius: 12px;
                padding: 25px;
                box-sizing: border-box;
                text-align: center;
                box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
            }}
            .logo-box {{
                margin-bottom: 10px;
            }}
            .logo-text {{
                color: #d4af37;
                font-size: 36px;
                font-weight: 900;
                letter-spacing: 2px;
                line-height: 1;
                margin: 0;
            }}
            .sub-logo {{
                color: #ffffff;
                font-size: 11px;
                letter-spacing: 3px;
                margin-top: 5px;
            }}
            .school-header {{
                color: #ffffff;
                font-size: 13px;
                font-weight: bold;
                letter-spacing: 1px;
                margin: 15px 0;
                text-transform: uppercase;
                border-bottom: 1px solid #333;
                padding-bottom: 10px;
            }}
            .card-title {{
                color: #d4af37;
                font-size: 22px;
                letter-spacing: 2px;
                margin: 10px 0 20px 0;
            }}
            .info-grid {{
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 12px;
                text-align: left;
                font-size: 13px;
            }}
            .info-item {{
                background-color: #141414;
                padding: 10px;
                border-radius: 6px;
                border-left: 3px solid #d4af37;
            }}
            .label {{
                color: #888888;
                font-size: 10px;
                text-transform: uppercase;
                letter-spacing: 1px;
                display: block;
                margin-bottom: 3px;
            }}
            .value {{
                color: #ffffff;
                font-weight: bold;
                font-size: 14px;
            }}
            .print-btn {{
                background: linear-gradient(135deg, #d4af37 0%, #aa820a 100%);
                color: #000;
                border: none;
                padding: 12px 25px;
                font-size: 14px;
                font-weight: bold;
                border-radius: 6px;
                cursor: pointer;
                margin-top: 20px;
                letter-spacing: 1px;
                text-transform: uppercase;
                width: 100%;
            }}
            @media print {{
                .print-btn {{ display: none; }}
                body {{ background: black; }}
                .report-card {{ border: 2px solid #d4af37; box-shadow: none; }}
            }}
        </style>
    </head>
    <body>
        <div class="report-card">
            <!-- LOGO HEADER -->
            <div class="logo-box">
                <div class="logo-text">ML</div>
                <div class="sub-logo">MANISH LOHANA</div>
            </div>
            
            <div class="school-header">
                GOVT BOYS HIGHER SECONDARY SCHOOL TANDO BAGO
            </div>
            
            <div class="card-title">REPORT CARD</div>
            
            <!-- DATA GRID -->
            <div class="info-grid">
                <div class="info-item">
                    <span class="label">Book Serial No</span>
                    <span class="value">{serial_no}</span>
                </div>
                <div class="info-item">
                    <span class="label">Test Code</span>
                    <span class="value">{test_no}</span>
                </div>
                <div class="info-item">
                    <span class="label">Roll No</span>
                    <span class="value">{roll_no}</span>
                </div>
                <div class="info-item">
                    <span class="label">Name</span>
                    <span class="value">{name}</span>
                </div>
                <div class="info-item">
                    <span class="label">Test Score</span>
                    <span class="value">{test_score}</span>
                </div>
                <div class="info-item">
                    <span class="label">Subject</span>
                    <span class="value">{subject}</span>
                </div>
                <div class="info-item">
                    <span class="label">Percentage</span>
                    <span class="value">{percentage}</span>
                </div>
                <div class="info-item">
                    <span class="label">Class</span>
                    <span class="value">{cls}</span>
                </div>
                <div class="info-item">
                    <span class="label">Class Rank</span>
                    <span class="value">{rank}</span>
                </div>
                <div class="info-item">
                    <span class="label">Section</span>
                    <span class="value">{section}</span>
                </div>
            </div>
            
            <button class="print-btn" onclick="window.print()">️ Print / Save Report Card</button>
        </div>
    </body>
    </html>
    """
    components.html(card_html, height=650)

# ===== PAGE SETUP =====
st.set_page_config(page_title="Digital Report Card Portal", layout="centered")
st.title("Student Results Portal")
st.caption("by: MANISH LOHANA")

# ===== MAIN APP =====
test_input = st.text_input("Enter Test Number:", placeholder="e.g., J6-26-01")

if test_input:
    cleaned_test = test_input.strip().upper()
    
    if validate_test_number(cleaned_test):
        file_name = f"{cleaned_test}.xlsx"
        
        if os.path.exists(file_name):
            st.success(f"✓ Test session {cleaned_test} active.")
            
            serial_input = st.text_input("Enter Book Serial Number:", placeholder="e.g., MGM75000002")
            
            if serial_input:
                cleaned_serial = serial_input.strip().upper()
                
                try:
                    df = pd.read_excel(file_name)
                    
                    # Clean header column names (handle spaces, lowercases, and underscores)
                    df.columns = df.columns.astype(str).str.strip().str.lower().str.replace(' ', '_')
                    
                    if 'serial_number' in df.columns:
                        result = df[df['serial_number'].astype(str).str.strip().str.upper() == cleaned_serial]
                        
                        if len(result) > 0:
                            raw_row = result.iloc[0].to_dict()
                            
                            # Sanitize row data against NaN values
                            student_row = {
                                k: ("N/A" if pd.isna(v) else str(v).strip()) 
                                for k, v in raw_row.items()
                            }
                            
                            st.balloons()
                            
                            # Render custom Report Card
                            generate_report_card(
                                serial_no=cleaned_serial,
                                test_no=cleaned_test,
                                student_data=student_row
                            )
                        else:
                            st.error(f"❌ Serial Number '{cleaned_serial}' not found in Test {cleaned_test}.")
                    else:
                        st.error("❌ Excel file must contain 'serial_number' header.")
                except Exception as e:
                    st.error(f"Error reading test file: {e}")
        else:
            st.error(f"❌ No records found for Test '{cleaned_test}'. (Expected file: {file_name})")
    else:
        st.error("❌ Invalid Test Number format! Use format: Letter+Month-YY-TT (e.g., J6-26-01)")

