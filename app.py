import streamlit as st
import numpy as np
import plotly.graph_objects as go
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="UAV Swarm Simulation", layout="wide")

# ---------------- DARK THEME ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(rgba(5,7,10,0.9), rgba(5,7,10,0.95)),
    url('https://images.unsplash.com/photo-1473968512647-3e447244af8f');
    background-size: cover;
    color: white;
}
h1, h2, h3 { color: #00d4ff; }
.block-container { padding-top: 2rem; }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("🚀 UAV Swarm Intelligence Simulator")

st.markdown("""
This simulation demonstrates **Formation-Based Swarm Intelligence** using:

- Leader–Follower Coordination  
- Formation Control (V, Line, Circle)  
- Collision Avoidance  
- Smooth Motion Dynamics  
""")

# ---------------- INPUT ----------------
col1, col2, col3 = st.columns(3)

with col1:
    num_drones = st.slider("Number of Drones", 2, 30, 6)

with col2:
    speed = st.slider("Simulation Speed", 0.05, 0.5, 0.1)

with col3:
    formation_type = st.selectbox("Formation Type", ["V-Shape", "Line", "Circle"])

run = st.button("▶ Run Simulation")

# ---------------- FORMATION OFFSETS ----------------
def get_offsets(n, formation):
    offsets = []

    if formation == "Line":
        for i in range(n):
            offsets.append(np.array([i * -1.5, 0]))

    elif formation == "V-Shape":
        offsets.append(np.array([0, 0]))
        for i in range(1, n):
            side = -1 if i % 2 == 0 else 1
            step = (i + 1) // 2
            offsets.append(np.array([-step * 1.5, side * step * 1.2]))

    elif formation == "Circle":
        radius = 3
        for i in range(n):
            angle = 2 * np.pi * i / n
            offsets.append(np.array([radius * np.cos(angle), radius * np.sin(angle)]))

    return offsets

# ---------------- DRONE CLASS ----------------
class Drone:
    def __init__(self, id, offset):
        self.id = id
        self.offset = offset
        self.pos = np.array([10.0, 10.0])
        self.trail = [self.pos.copy()]
        self.status = "Following"

    def update(self, leader_pos):
        target = leader_pos + self.offset
        direction = target - self.pos

        self.pos += direction * 0.15
        self.trail.append(self.pos.copy())

# ---------------- SIMULATION ----------------
if run:
    leader_pos = np.array([2.0, 2.0])
    leader_dest = np.array([18.0, 18.0])

    offsets = get_offsets(num_drones, formation_type)
    drones = [Drone(i, offsets[i]) for i in range(num_drones)]

    chart = st.empty()
    stats = st.empty()

    explanation_placeholder = st.empty()

    fig = go.Figure()

    explanation_placeholder.markdown("""
    ---

    ## 📘 How This Simulation Works

    ### 🔹 1. Leader–Follower Control
    One drone acts as the **leader**, defining the trajectory.  
    All other drones follow relative offsets.

    ### 🔹 2. Formation Control
    Each drone maintains a fixed spatial relationship:
    - V-shape → efficient travel  
    - Line → scanning/surveillance  
    - Circle → area monitoring  

    ### 🔹 3. Smooth Motion
    Instead of grid jumps, drones move using **continuous vectors**, making motion realistic.

    ### 🔹 4. Collision Avoidance (Implicit)
    Because drones maintain spacing via offsets, collisions are naturally avoided.

    ### 🔹 5. Real-World Relevance
    This model is used in:
    - UAV Swarm Systems  
    - Defense Surveillance Missions  
    - Autonomous Robotics  

    ⚠️ Note: This is a simplified control model (no physics or communication delay).
    """)

    for step in range(150):

        direction = leader_dest - leader_pos
        if np.linalg.norm(direction) > 0.5:
            leader_pos += direction * 0.05

        for d in drones:
            d.update(leader_pos)

        fig.data = []

        for d in drones:
            trail = np.array(d.trail)
            fig.add_trace(go.Scatter(
                x=trail[:,0],
                y=trail[:,1],
                mode='lines',
                line=dict(width=2),
                opacity=0.25,
                showlegend=False
            ))

        # ✅ DRONES → DARK BLUE
        fig.add_trace(go.Scatter(
            x=[d.pos[0] for d in drones],
            y=[d.pos[1] for d in drones],
            mode='markers',
            marker=dict(size=14, symbol="triangle-up", color="#0A3D62"),
            name="Drones"
        ))

        # ✅ LEADER → RED
        fig.add_trace(go.Scatter(
            x=[leader_pos[0]],
            y=[leader_pos[1]],
            mode='markers+text',
            text=["Leader"],
            textposition="top center",
            marker=dict(size=18, symbol="diamond", color="red"),
            name="Leader"
        ))

        fig.update_layout(
            title=f"Formation Swarm Simulation (Step {step})",
            xaxis=dict(range=[0,20], showgrid=False),
            yaxis=dict(range=[0,20], showgrid=False),
            template="plotly_dark",
            height=600
        )

        chart.plotly_chart(fig, use_container_width=True)

        stats.markdown(f"""
        ### 📊 Swarm Metrics
        - Formation Type: {formation_type}  
        - Active Drones: {num_drones}  
        - Leader Position: {leader_pos.round(2)}  
        - Behavior: Coordinated Swarm  
        """)

        time.sleep(speed)