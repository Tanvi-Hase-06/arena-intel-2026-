import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
import json
from google import genai
from google.genai import types

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION & THEME
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="ArenaIntel 2026 | FIFA World Cup Smart Stadium",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium CSS for Rank 1 Appearance
st.markdown("""
    <style>
    .main { background-color: #0d1117; color: #c9d1d9; }
    .stMetric { background-color: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 15px; }
    div[data-testid="stMetricValue"] { color: #58a6ff; font-weight: bold; }
    .stSidebar { background-color: #161b22 !important; border-right: 1px solid #30363d; }
    h1, h2, h3 { color: #f0f6fc; font-family: 'Inter', sans-serif; }
    .reportview-container .main .block-container{ padding-top: 2rem; }
    .status-badge { padding: 4px 8px; border-radius: 4px; font-weight: bold; font-size: 12px; }
    .badge-critical { background-color: #f85149; color: white; }
    .badge-optimal { background-color: #2ea043; color: white; }
    .badge-warning { background-color: #d29922; color: black; }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# API INITIALIZATION (GOOGLE GEMINI)
# -----------------------------------------------------------------------------
api_key = os.environ.get("GEMINI_API_KEY") or st.sidebar.text_input("Enter Google Gemini API Key", type="password")

def get_gemini_client():
    if not api_key:
        return None
    try:
        return genai.Client(api_key=api_key)
    except Exception as e:
        st.error(f"Failed to initialize Gemini Client: {e}")
        return None

client = get_gemini_client()

# -----------------------------------------------------------------------------
# MOCK DATA GENERATORS (SIMULATING LIVE STADIUM TELEMETRY)
# -----------------------------------------------------------------------------
def generate_stadium_metrics():
    zones = ['Zone A (North Gate)', 'Zone B (East Concourse)', 'Zone C (South Premium)', 'Zone D (West Transport Hub)']
    data = []
    for zone in zones:
        capacity = 20000
        current_occupancy = int(np.random.randint(12000, 19800))
        flow_rate = int(np.random.randint(45, 120))
        wait_time = int((current_occupancy / capacity) * np.random.randint(15, 45))
        sustainability_score = np.random.randint(75, 98)
        
        status = "Optimal"
        if current_occupancy > 18500 or wait_time > 30:
            status = "Critical"
        elif current_occupancy > 16000 or wait_time > 20:
            status = "Warning"
            
        data.append({
            "Zone": zone,
            "Occupancy": current_occupancy,
            "Capacity": capacity,
            "Flow Rate (p/m)": flow_rate,
            "Avg Wait Time (mins)": wait_time,
            "Eco Efficiency (%)": sustainability_score,
            "Status": status
        })
    return pd.DataFrame(data)

# -----------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
st.sidebar.image("https://img.icons8.com/fluent/96/000000/stadium.png", width=70)
st.sidebar.title("ArenaIntel 2026")
st.sidebar.caption("GenAI Stadium Optimization OS")
st.sidebar.markdown("---")

app_mode = st.sidebar.radio(
    "Select Operational Module",
    ["🎛️ Command Center Dash", "🤖 AI Multilingual Assistant", "🚦 Crowd & Transit AI Optimizer", "🌱 Eco & Operational Intel"]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Hackathon Tip:** Switch zones or trigger scenarios to demonstrate real-time dynamic GenAI prompt handling.")

# -----------------------------------------------------------------------------
# MODULE 1: COMMAND CENTER DASHBOARD
# -----------------------------------------------------------------------------
if app_mode == "🎛️ Command Center Dash":
    st.title("🏟️ FIFA World Cup 2026 — Live Operations Command Center")
    st.subheader("Real-Time Stadium Telemetry & GenAI System Diagnostics")
    
    df_metrics = generate_stadium_metrics()
    
    col1, col2, col3, col4 = st.columns(4)
    total_attendance = int(df_metrics['Occupancy'].sum())
    total_capacity = int(df_metrics['Capacity'].sum())
    avg_wait = float(df_metrics['Avg Wait Time (mins)'].mean())
    
    col1.metric("Total Live Attendance", f"{total_attendance:,}", f"+{np.random.randint(100,500)} Last 5m")
    col2.metric("Overall Venue Load Factor", f"{((total_attendance/total_capacity)*100):.1f}%", "Peak Status")
    col3.metric("System-wide Avg Wait Time", f"{avg_wait:.1f} mins", "-2.3m optimization")
    col4.metric("Renewable Grid Draw", "87.4%", "+4.2% solar blend")
    
    st.markdown("---")
    
    c1, c2 = st.columns([3, 2])
    
    with c1:
        st.markdown("### 📊 Live Perimeter and Zone Telemetry")
        st.dataframe(
            df_metrics.style.map(
                lambda v: 'color: #f85149; font-weight: bold;' if v == 'Critical' else ('color: #d29922;' if v == 'Warning' else 'color: #2ea043;'),
                subset=['Status']
            ),
            use_container_width=True,
            hide_index=True
        )
        
        fig = px.bar(
            df_metrics, x='Zone', y=['Occupancy', 'Capacity'], 
            barmode='group', title="Zone Occupancy vs Max Structural Safety Thresholds",
            color_discrete_sequence=['#58a6ff', '#30363d']
        )
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#c9d1d9')
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown("### 🧠 GenAI Live Operational Briefing")
        if not api_key:
            st.warning("Please enter your Google Gemini API Key in the sidebar to activate real-time GenAI decision intelligence.")
        else:
            with st.spinner("Gemini processing real-time venue state context..."):
                telemetry_payload = df_metrics.to_json(orient='records')
                prompt = f"""
                You are the Principal AI Director for the FIFA World Cup 2026 stadium operations command center.
                Analyze this live structural JSON telemetry: {telemetry_payload}.
                Provide a structured briefing containing:
                1. Immediate high-priority risks or bottleneck alerts.
                2. Actions for on-ground volunteers and crowd control staff.
                Keep it highly executive, actionable, concise, and professional. Use bullet points.
                """
                try:
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=prompt
                    )
                    st.success("GenAI Live Insight Generated")
                    st.markdown(f"> **Operational Directives:**\n\n{response.text}")
                except Exception as e:
                    st.error(f"GenAI pipeline error: {e}")

# -----------------------------------------------------------------------------
# MODULE 2: AI MULTILINGUAL ASSISTANT
# -----------------------------------------------------------------------------
elif app_mode == "🤖 AI Multilingual Assistant":
    st.title("🤖 Multilingual Copilot Interface")
    st.subheader("Context-Aware Assistant for Multi-National Fans, Staff, & Volunteers")
    
    user_role = st.selectbox("Select Access Persona Profile", ["Global Fan", "Stadium Volunteer / Marshall", "Emergency & Medical Staff"])
    target_lang = st.selectbox("Preferred Communication Language", ["English", "Español (Spanish)", "Français (French)", "العربية (Arabic)", "日本語 (Japanese)"])
    
    st.markdown("### Ask the Stadium Intelligence Node")
    default_queries = {
        "Global Fan": "Where is the nearest accessibility ramp to Block 4, and how long is the queue for transit buses?",
        "Stadium Volunteer / Marshall": "Gate C turnstiles are backing up due to a ticket scanner scanning delay. What is the emergency bypass procedure?",
        "Emergency & Medical Staff": "Reported heat exhaustion incident near Section 112. Best evacuation routing path to medical bay B?"
    }
    
    user_query = st.text_area("Input Speech or Text Request:", value=default_queries[user_role])
    
    if st.button("Execute GenAI Localization Pipeline"):
        if not api_key:
            st.warning("Please configure your Gemini API Key.")
        else:
            with st.spinner("Translating and resolving context..."):
                system_instruction = f"""
                You are the multi-tenant stadium copilot system for the FIFA World Cup 2026.
                The current user role is: '{user_role}'.
                You must formulate an accurate, empathetic response based on standard world-class stadium mechanics.
                CRITICAL requirement: Translate and output the final response completely in the following language: '{target_lang}'.
                """
                try:
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=user_query,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instruction,
                            temperature=0.3
                        )
                    )
                    st.markdown("---")
                    st.markdown("### 🌐 Output Matrix")
                    st.info(response.text)
                except Exception as e:
                    st.error(f"GenAI Execution Error: {e}")

# -----------------------------------------------------------------------------
# MODULE 3: CROWD & TRANSIT OPTIMIZER
# -----------------------------------------------------------------------------
elif app_mode == "🚦 Crowd & Transit AI Optimizer":
    st.title("🚦 Predictive Crowd Control & Dynamic Dispatch Engine")
    
    st.markdown("### Simulate Incident / Surge Event Trigger")
    c1, c2, c3 = st.columns(3)
    with c1:
        incident_type = st.selectbox("Select Scenario Trigger", ["Match Conclusion Surge", "Sudden Heavy Rain Delaying Transit", "Gate Access Terminal Outage"])
    with c2:
        affected_zone = st.selectbox("Primary Affected Node", ["Zone A North Gate", "Zone D West Transit Hub", "All Gates Gridlock"])
    with c3:
        severity = st.select_slider("Assessed Severity Index", options=["Low", "Medium", "High", "Critical Level 4"])
        
    st.markdown("---")
    
    if st.button("Generate Dynamic GenAI Mitigation Strategy"):
        if not api_key:
            st.warning("API Key missing.")
        else:
            with st.spinner("Running predictive models through Gemini..."):
                simulation_prompt = f"""
                CRITICAL LIVE STADIUM EVENT:
                Incident Type: {incident_type}
                Affected Sector: {affected_zone}
                Severity Profile: {severity}
                
                Act as the Senior Logistics Commander for the FIFA World Cup Operations Control Center.
                1. Outline an immediate structural crowd-rerouting action plan (smart indoor navigation instructions).
                2. Calculate dynamic asset relocation strategy (e.g., dispatching shuttle buses, moving volunteer columns).
                3. Design accessibility adjustments for disabled or elderly tournament attendees during this crisis.
                
                Be explicit, professional, and clear.
                """
                try:
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=simulation_prompt
                    )
                    
                    st.subheader("🔥 AI Real-Time Dispatch Mandate")
                    st.write(response.text)
                    
                    st.markdown("### 🗺️ Dynamic Relocation & Evacuation Graph Mapping")
                    np.random.seed(42)
                    map_data = pd.DataFrame(
                        np.random.randn(50, 2) / [50, 50] + [34.0522, -118.2437],
                        columns=['lat', 'lon']
                    )
                    st.map(map_data)
                    
                except Exception as e:
                    st.error(f"Error during optimization calculation: {e}")

# -----------------------------------------------------------------------------
# MODULE 4: ECO & OPERATIONAL INTELLIGENCE
# -----------------------------------------------------------------------------
elif app_mode == "🌱 Eco & Operational Intel":
    st.title("🌱 Eco-Performance & Sustainability Audit Node")
    st.subheader("GenAI-driven ESG Benchmarking and Energy Allocation Strategy")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Waste Diversion Rate", "91.2%", "+2.3% composting target")
    col2.metric("HVAC Efficiency Index", "0.82 kW/ton", "Optimal Sub-cooling")
    col3.metric("Rainwater Storage Level", "450,000 Liters", "Full Reserves")
    
    st.markdown("### Ask GenAI to Generate a Sustainability & Waste Strategy Audit Report")
    sustainability_query = st.text_area(
        "Define Audit Target Focus:", 
        "Generate a strategic waste mitigation and smart energy routing plan for a capacity crowd of 80,000 fans, considering high concession stands usage."
    )
    
    if st.button("Compile ESG Report"):
        if not api_key:
            st.warning("API Key missing.")
        else:
            with st.spinner("Compiling data models..."):
                try:
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=f"Context: FIFA World Cup 2026 Smart Stadium Environment. Act as an Expert Sustainable Venue Architect. {sustainability_query}"
                    )
                    st.markdown("---")
                    st.success("🟢 AI Operational Efficiency Strategy Ready")
                    st.info(response.text)
                except Exception as e:
                    st.error(f"Error compiling report: {e}")
