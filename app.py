
"""
import streamlit as st
import numpy as np
import sys
import os

sys.path.append(os.path.abspath("src"))

from predict import predict_fault

st.title("Sensor Fault Detection (LSTM)")

st.write("Enter last 10 temperature readings:")

inputs = []
for i in range(10):
    val = st.number_input(f"Temp {i+1}", value=25.0)
    inputs.append(val)

if st.button("Predict Fault"):
    result = predict_fault(inputs)
    
    if result == 1:
        st.error("⚠️ Fault Detected!")
    else:
        st.success("✅ Sensor Normal")


"""

import streamlit as st
import numpy as np
import time
from collections import deque
import pandas as pd

from predict import predict_fault
from generate_stream import sensor_stream
import plotly.graph_objects as go
from alerts import send_email_alert, send_sms_alert

st.title("🔥 Real-Time Sensor Monitoring (LSTM)")

# 👉 Add this block here
if "running" not in st.session_state:
    st.session_state.running = False

if st.button("Start Monitoring"):
    st.session_state.running = True

if st.button("Stop Monitoring"):
    st.session_state.running = False

# ✅ Prevent multiple alerts (session-based)
if "alert_sent" not in st.session_state:
    st.session_state.alert_sent = False

window = deque(maxlen=10)

chart = st.empty()
status = st.empty()

stream = sensor_stream()

temps = []
fault_flags = []

while st.session_state.running:
    temp = next(stream)
    window.append(temp)
    temps.append(temp)

    # Default: no fault
    fault = 0

    # Predict only when window is ready
    if len(window) == 10:
        fault = predict_fault(list(window))

    fault_flags.append(fault)

    # 🔥 Plotly Visualization
    fig = go.Figure()

    # 🔵 Temperature line
    fig.add_trace(go.Scatter(
        y=temps,
        mode='lines',
        name='Temperature'
    ))

    # 🔴 Fault points
    fault_x = [i for i, f in enumerate(fault_flags) if f == 1]
    fault_y = [temps[i] for i in fault_x]

    fig.add_trace(go.Scatter(
        x=fault_x,
        y=fault_y,
        mode='markers',
        marker=dict(color='red', size=10),
        name='Fault'
    ))

    chart.plotly_chart(fig, use_container_width=True)

    # 🚨 ALERT LOGIC (ADDED)
    if fault == 1:
        status.error(f"⚠️ Fault Detected! Temp: {temp}")

        # ✅ Send alert only once (avoid spam)
        if not st.session_state.alert_sent:
            alert_msg = f"""
🚨 SENSOR FAULT ALERT

Temperature: {temp}
Time Step: {len(temps)}
Status: Fault Detected

Immediate inspection required.
"""
            try:
                send_email_alert(alert_msg)
                send_sms_alert(alert_msg)
                st.warning("📩 Alert sent via Email & SMS")
                st.session_state.alert_sent = True
            except Exception as e:
                st.error(f"Alert failed: {e}")

    else:
        status.success(f"✅ Normal | Temp: {temp}")

        # 🔄 Reset alert when system becomes normal again
        st.session_state.alert_sent = False

    time.sleep(1)