import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(page_title="AI Insider Threat Dashboard", layout="wide")

st.markdown("<h1 style='text-align: center; color: red;'>🔴 LIVE AI Insider Threat Detection</h1>", unsafe_allow_html=True)
st.markdown("---")

# Create session state for storing data
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["login_time", "files_accessed", "Threat_Prediction"])

# Function to generate fake activity
def generate_activity():
    login_time = time.strftime("%H:%M:%S")
    files_accessed = random.randint(1, 50)
    
    # Simple logic: if files > 30 then Threat
    if files_accessed > 30:
        prediction = "Threat"
    else:
        prediction = "Normal"

    new_row = {
        "login_time": login_time,
        "files_accessed": files_accessed,
        "Threat_Prediction": prediction
    }

    st.session_state.data = pd.concat(
        [st.session_state.data, pd.DataFrame([new_row])],
        ignore_index=True
    )

# Sidebar control
st.sidebar.header("⚙️ Controls")

start = st.sidebar.button("▶ Start Simulation")
stop = st.sidebar.button("⏹ Stop Simulation")

# Metrics
col1, col2 = st.columns(2)

threat_count = (st.session_state.data["Threat_Prediction"] == "Threat").sum()
normal_count = (st.session_state.data["Threat_Prediction"] == "Normal").sum()

col1.metric("🚨 Threat Count", threat_count)
col2.metric("✅ Normal Count", normal_count)

st.markdown("---")

# Display Data
st.subheader("📡 Live User Activity")
st.dataframe(st.session_state.data, use_container_width=True)

st.subheader("📊 Live Threat Distribution")
if not st.session_state.data.empty:
    st.bar_chart(st.session_state.data["Threat_Prediction"].value_counts())

# Alert
if threat_count > 0:
    st.error("⚠️ LIVE ALERT: Suspicious Activity Detected!")
else:
    st.success("✅ System Monitoring... No active threats.")

# Auto refresh simulation
if start:
    for i in range(20):  # generate 20 activities
        generate_activity()
        time.sleep(1)
        st.rerun()
