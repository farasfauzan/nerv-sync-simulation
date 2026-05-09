import streamlit as st
import numpy as np
import pandas as pd
import time
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="NERV STATUS MONITOR",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for NERV aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');

    html, body, [data-testid="stAppViewContainer"] {
        background-color: #0d0d0d;
        color: #ff9100;
        font-family: 'Share Tech Mono', monospace;
    }

    .stMetric {
        background-color: #1a1a1a;
        padding: 15px;
        border-left: 5px solid #ff6b00;
        border-radius: 2px;
        box-shadow: 0 0 10px rgba(255, 107, 0, 0.1);
    }

    [data-testid="stHeader"] {
        background-color: rgba(13, 13, 13, 0.9);
        border-bottom: 1px solid #ff6b00;
    }

    h1, h2, h3 {
        color: #ff6b00 !important;
        text-transform: uppercase;
        letter-spacing: 2px;
        border-bottom: 1px solid rgba(255, 107, 0, 0.3);
        padding-bottom: 5px;
    }

    .status-badge {
        padding: 5px 15px;
        border: 1px solid #ff6b00;
        border-radius: 0px;
        display: inline-block;
        margin-right: 10px;
        background: rgba(255, 107, 0, 0.05);
        font-weight: bold;
    }

    .alert-active {
        background: rgba(255, 0, 0, 0.1);
        border-color: #ff0000;
        color: #ff0000;
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.5; }
        100% { opacity: 1; }
    }

    /* Target specific streamlit elements */
    .stProgress > div > div > div > div {
        background-color: #ff6b00;
    }
</style>
""", unsafe_allow_html=True)

# Header Section
col1, col2 = st.columns([3, 1])
with col1:
    st.title("🛡️ MAGI SYSTEM: NERV HQ")
    st.markdown(f"**LOCATION:** TOKYO-3 | **CURRENT TIME:** {datetime.now().strftime('%H:%M:%S')}")

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="status-badge alert-active">PATTERN BLUE DETECTED</div>', unsafe_allow_html=True)
    st.markdown('<div class="status-badge">CONDITION: GREEN</div>', unsafe_allow_html=True)

st.divider()

# Main Dashboard Layout
m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric(label="EVA-01 SYNC RATIO", value="84.2%", delta="1.4%")
with m2:
    st.metric(label="INTERNAL POWER", value="4m 52s", delta="-0:05", delta_color="inverse")
with m3:
    st.metric(label="AT FIELD STRENGTH", value="98.1%", delta="0.2%")
with m4:
    st.metric(label="LCL PRESSURE", value="101.4 kPa", delta="-0.2 kPa")

st.markdown("<br>", unsafe_allow_html=True)

# Visualizations Row
c1, c2 = st.columns([2, 1])

with c1:
    st.subheader("📊 TACTICAL SYNC ANALYSIS")
    
    # Generate dummy data for sync levels
    chart_data = pd.DataFrame(
        np.random.randn(20, 3) * 0.5 + [80, 75, 90],
        columns=['EVA-01', 'EVA-00', 'EVA-02']
    )
    
    st.line_chart(chart_data, color=["#ff6b00", "#00d4ff", "#ff0044"])

with c2:
    st.subheader("⚙️ SYSTEM OVERRIDE")
    
    mode = st.radio("OPERATIONAL MODE", ["Normal", "Combat", "E-Emergency"])
    st.slider("POWER DISTRIBUTION", 0, 100, 75)
    st.checkbox("ENABLE DUMMY PLUG SYSTEM")
    
    if st.button("INITIATE SYNC"):
        with st.status("Establishing connection..."):
            st.write("Initializing LCL interface...")
            time.sleep(1)
            st.write("Calibrating Neural Link...")
            time.sleep(1)
            st.write("Sync established at 84.2%")
        st.success("Sync Complete")

# Footer
st.divider()
st.caption("NERV MAGI SYSTEM v3.1.2 | CONFIDENTIAL | FOR AUTHORIZED PERSONNEL ONLY")