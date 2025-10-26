# traffic_dashboard.py
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Smart Traffic Management System", layout="wide")

st.title("🚦 AI-Powered Smart Traffic Management System")
st.markdown("Predict traffic congestion and optimize signal timings in Indian cities.")

# --- Step 1: Simulate Traffic Data ---
junctions = ['J1', 'J2', 'J3', 'J4']
hours = list(range(24))

data = []
for hour in hours:
    for j in junctions:
        vehicles = np.random.randint(10, 60)
        avg_speed = np.random.randint(15, 45)
        emergency = np.random.choice([0, 1], p=[0.9, 0.1])
        data.append([hour, j, vehicles, avg_speed, emergency])

df = pd.DataFrame(data, columns=['Hour', 'Junction', 'Vehicles', 'Avg_Speed', 'Emergency'])

# --- Step 2: Predict Congestion ---
def congestion_level(row):
    if row['Vehicles'] > 50 or row['Avg_Speed'] < 20:
        return 'High'
    elif row['Vehicles'] > 30 or row['Avg_Speed'] < 30:
        return 'Medium'
    else:
        return 'Low'

df['Congestion'] = df.apply(congestion_level, axis=1)

# --- Step 3: Sidebar Filters ---
st.sidebar.header("Simulation Settings")
selected_junction = st.sidebar.selectbox("Select Junction", junctions)
selected_hour = st.sidebar.slider("Select Hour", 0, 23, 8)

subset = df[(df['Junction'] == selected_junction) & (df['Hour'] == selected_hour)]

# --- Step 4: Display Data & Congestion ---
st.subheader(f"Traffic Data for {selected_junction} at Hour {selected_hour}:00")
st.table(subset)

congestion = subset['Congestion'].values[0]
color = {"Low": "green", "Medium": "orange", "High": "red"}[congestion]

st.markdown(f"**Predicted Congestion:** <span style='color:{color}; font-size:24px'>{congestion}</span>", unsafe_allow_html=True)

# --- Step 5: Visualizations ---
st.subheader("Traffic Overview for All Junctions at Selected Hour")
hour_subset = df[df['Hour'] == selected_hour]

st.bar_chart(hour_subset[['Junction', 'Vehicles', 'Avg_Speed']].set_index('Junction'))

# Optional: Color-coded congestion chart
st.subheader("Congestion Levels (Color-coded)")
hour_subset['Color'] = hour_subset['Congestion'].map({"Low": "green", "Medium": "orange", "High": "red"})
st.write(hour_subset[['Junction', 'Congestion', 'Color']])

# --- Step 6: Future Vision ---
st.markdown("""
### 🚀 Next Steps / Scaling
- Real-time sensor integration from IoT devices
- Emergency vehicle prioritization
- City-wide traffic prediction and optimization
- Interactive traffic heatmaps
""")
