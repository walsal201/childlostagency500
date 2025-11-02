import streamlit as st
import random
from datetime import datetime
import pandas as pd
import pydeck as pdk

# Configuration
CONFIG = {
    "droneSwarmSize": 20,
    "maxFlightRadius": 2000,
    "recoveryThreshold": 0.90
}

# Page setup
st.set_page_config(page_title="Child Lost Agency", page_icon="👶", layout="wide")

# Sidebar controls
st.sidebar.header("🛠 Drone Tracking Controls")
CONFIG["droneSwarmSize"] = st.sidebar.slider("Drone Swarm Size", 5, 50, CONFIG["droneSwarmSize"])
CONFIG["recoveryThreshold"] = st.sidebar.slider("Recovery Threshold", 0.5, 1.0, CONFIG["recoveryThreshold"], 0.01)
alert_filter = st.sidebar.selectbox("Filter Alert Type", ["All", "lost_child", "battery_low", "out_of_zone"])

# Simulated alert generator
def get_lost_children():
    alerts = []
    for i in range(random.randint(1, 3)):
        alert_type = random.choice(["lost_child", "battery_low", "out_of_zone"])
        alerts.append({
            "device_id": f"DEV-{random.randint(1000,9999)}",
            "child_name": f"Child {i+1}",
            "alert_type": alert_type,
            "latitude": random.uniform(-60, 60),
            "longitude": random.uniform(-150, 150),
            "battery_level": round(random.uniform(10, 100), 2),
            "last_seen": datetime.now().isoformat()
        })
    return alerts

# Tracking protocol logic
def get_tracking_protocol(alert_type):
    protocols = {
        "lost_child": {"mode": "Emergency Search", "protocol": "Child-Safe Approach"},
        "battery_low": {"mode": "Battery Monitor", "protocol": "Low Power Mode"},
        "out_of_zone": {"mode": "Zone Monitoring", "protocol": "Boundary Alert"}
    }
    return protocols.get(alert_type, protocols["lost_child"])

# Tracking result simulation
def track_child(protocol):
    return "Located ✅" if random.random() < CONFIG["recoveryThreshold"] else "Searching 🔍"

# Main app
st.title("👶 Child Lost Agency")
st.markdown("""
Welcome to the Child Lost Agency — a smart child safety service using wearable GPS chips embedded in **bracelets, clothing tags, shoe chips, rings, and ear pieces**.  
Mini drones with cameras respond to alerts and track children in real-time.  
Parents can register when their baby is born or anytime after.
""")

# Registration form
with st.form("registration_form"):
    st.subheader("📝 Sign Up for Tracking Service")
    col1, col2 = st.columns(2)
    with col1:
        parent_name = st.text_input("Parent/Guardian Name")
        child_name = st.text_input("Child Name")
        phone = st.text_input("Phone Number")
    with col2:
        birthdate = st.date_input("Child Date of Birth")
        devices = st.multiselect("Select Tracking Devices", ["Bracelet", "Shoe Chip", "Clothing Tag", "Ring", "Ear Piece"])
        emergency_contact = st.text_input("Emergency Contact")
    submitted = st.form_submit_button("Register")

    if submitted:
        st.success(f"✅ {child_name} has been registered for tracking.")
        st.info(f"Devices selected: {', '.join(devices)}")

# Manual alert simulation
st.subheader("🚨 Simulate Alert")
if st.button("Trigger Alert"):
    child = get_lost_children()[0]
    st.json(child)

    protocol = get_tracking_protocol(child["alert_type"])
    result = track_child(protocol)
    st.success(f"Tracking Result: {result}")
    st.caption(f"Mode: {protocol['mode']} | Protocol: {protocol['protocol']}")

# Live tracking map
st.subheader("🗺️ Live Drone Tracking")
if st.button("Update Map"):
    children = get_lost_children()
    df = pd.DataFrame(children)

    if alert_filter != "All":
        df = df[df["alert_type"] == alert_filter]

    st.pydeck_chart(pdk.Deck(
        map_style="mapbox://styles/mapbox/light-v11",
        initial_view_state=pdk.ViewState(latitude=0, longitude=0, zoom=1, pitch=50),
        layers=[
            pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position="[longitude, latitude]",
                get_color="[200, 30, 0, 160]",
                get_radius=1000,
            )
        ]
    ))

    st.dataframe(df)
