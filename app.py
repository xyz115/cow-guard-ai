import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import folium
import qrcode
import io
import random
import time
from datetime import datetime, timedelta
from streamlit_folium import st_folium


# ============================================================
# COWGUARD AI
# AI SMART COW SAFETY & HEALTH MONITORING SYSTEM
# Python + Streamlit Hackathon Prototype
# ============================================================


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="CowGuard AI",
    page_icon="🐄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

    .main {
        background-color: #f7faf8;
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
    }

    .brand {
        font-size: 30px;
        font-weight: 800;
        color: #166534;
    }

    .subtitle {
        color: #64748b;
        font-size: 14px;
    }

    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 18px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.04);
        min-height: 130px;
    }

    .metric-title {
        color: #64748b;
        font-size: 14px;
    }

    .metric-value {
        font-size: 30px;
        font-weight: 800;
        color: #0f172a;
        margin-top: 5px;
    }

    .healthy {
        color: #16a34a;
        font-weight: 700;
    }

    .warning {
        color: #d97706;
        font-weight: 700;
    }

    .critical {
        color: #dc2626;
        font-weight: 700;
    }

    .info {
        color: #2563eb;
        font-weight: 700;
    }

    .cow-card {
        background: white;
        border-radius: 18px;
        padding: 18px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.04);
        margin-bottom: 15px;
    }

    .cow-id {
        font-size: 20px;
        font-weight: 800;
        color: #0f172a;
    }

    .cow-name {
        color: #64748b;
        font-size: 14px;
    }

    .status-pill {
        padding: 5px 12px;
        border-radius: 30px;
        font-size: 12px;
        font-weight: 700;
    }

    .live {
        color: #16a34a;
        font-weight: 800;
    }

    .alert-box {
        padding: 18px;
        border-radius: 15px;
        margin-bottom: 12px;
    }

    .alert-critical {
        background: #fef2f2;
        border-left: 5px solid #dc2626;
    }

    .alert-warning {
        background: #fffbeb;
        border-left: 5px solid #f59e0b;
    }

    .ai-box {
        background: linear-gradient(135deg, #ecfdf5, #eff6ff);
        border-radius: 20px;
        padding: 25px;
        border: 1px solid #bbf7d0;
    }

    .score {
        font-size: 45px;
        font-weight: 900;
        color: #166534;
    }

    .section-title {
        font-size: 24px;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 5px;
    }

    .small-muted {
        color: #64748b;
        font-size: 13px;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# DEMO DATA
# ============================================================

BASE_COWS = [
    {
        "cowId": "COW1234",
        "name": "Gauri",
        "breed": "Gir",
        "age": 4,
        "gender": "Female",
        "weight": 470,
        "collarId": "CG-1001",
        "temperature": 38.4,
        "activity": "Normal",
        "battery": 87,
        "latitude": 23.1765,
        "longitude": 79.9864
    },
    {
        "cowId": "COW1235",
        "name": "Radha",
        "breed": "Sahiwal",
        "age": 5,
        "gender": "Female",
        "weight": 510,
        "collarId": "CG-1002",
        "temperature": 39.9,
        "activity": "Low",
        "battery": 72,
        "latitude": 23.1772,
        "longitude": 79.9872
    },
    {
        "cowId": "COW1236",
        "name": "Lakshmi",
        "breed": "Jersey",
        "age": 3,
        "gender": "Female",
        "weight": 430,
        "collarId": "CG-1003",
        "temperature": 38.2,
        "activity": "Normal",
        "battery": 91,
        "latitude": 23.1758,
        "longitude": 79.9854
    },
    {
        "cowId": "COW1237",
        "name": "Sita",
        "breed": "Holstein",
        "age": 6,
        "gender": "Female",
        "weight": 560,
        "collarId": "CG-1004",
        "temperature": 41.1,
        "activity": "Very Low",
        "battery": 64,
        "latitude": 23.1781,
        "longitude": 79.9881
    },
    {
        "cowId": "COW1238",
        "name": "Kamdhenu",
        "breed": "Gir",
        "age": 4,
        "gender": "Female",
        "weight": 490,
        "collarId": "CG-1005",
        "temperature": 38.7,
        "activity": "High",
        "battery": 78,
        "latitude": 23.1749,
        "longitude": 79.9849
    },
    {
        "cowId": "COW1239",
        "name": "Nandini",
        "breed": "Sahiwal",
        "age": 3,
        "gender": "Female",
        "weight": 445,
        "collarId": "CG-1006",
        "temperature": 38.5,
        "activity": "Normal",
        "battery": 83,
        "latitude": 23.1761,
        "longitude": 79.9885
    },
    {
        "cowId": "COW1240",
        "name": "Ganga",
        "breed": "Jersey",
        "age": 5,
        "gender": "Female",
        "weight": 500,
        "collarId": "CG-1007",
        "temperature": 39.8,
        "activity": "Low",
        "battery": 45,
        "latitude": 23.1790,
        "longitude": 79.9867
    },
    {
        "cowId": "COW1241",
        "name": "Yamuna",
        "breed": "Gir",
        "age": 4,
        "gender": "Female",
        "weight": 465,
        "collarId": "CG-1008",
        "temperature": 38.3,
        "activity": "Normal",
        "battery": 95,
        "latitude": 23.1750,
        "longitude": 79.9877
    }
]


# ============================================================
# SESSION STATE
# ============================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "cows" not in st.session_state:
    st.session_state.cows = [dict(c) for c in BASE_COWS]

if "alerts" not in st.session_state:
    st.session_state.alerts = []

if "selected_cow" not in st.session_state:
    st.session_state.selected_cow = None

if "history" not in st.session_state:
    st.session_state.history = {}

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

if "demo_mode" not in st.session_state:
    st.session_state.demo_mode = True

if "last_update" not in st.session_state:
    st.session_state.last_update = datetime.now()


# ============================================================
# INITIAL HISTORY
# ============================================================

for cow in st.session_state.cows:

    cow_id = cow["cowId"]

    if cow_id not in st.session_state.history:

        readings = []

        for i in range(24):
            readings.append({
                "time": datetime.now() - timedelta(hours=23-i),
                "temperature": round(
                    cow["temperature"] + random.uniform(-0.35, 0.35),
                    1
                ),
                "activity": random.randint(30, 95),
                "battery": max(
                    10,
                    cow["battery"] - random.randint(0, 8)
                )
            })

        st.session_state.history[cow_id] = readings


# ============================================================
# HEALTH AI ENGINE
# ============================================================

def analyze_health(cow):

    temp = cow["temperature"]
    activity = cow["activity"]
    battery = cow["battery"]

    reasons = []
    alerts = []

    risk = "Low"

    if temp > 40.5 and activity == "Very Low":
        risk = "Critical"
        reasons.append(
            f"Temperature: {temp:.1f}°C — significantly above normal"
        )
        reasons.append(
            "Activity: Very Low — possible abnormal inactivity"
        )
        alerts.append({
            "type": "High Temperature",
            "severity": "Critical",
            "message": "High body temperature and very low activity detected.",
            "recommendation": "Immediate physical inspection recommended."
        })

    elif temp > 40.5:
        risk = "Critical"
        reasons.append(
            f"Temperature: {temp:.1f}°C — above critical threshold"
        )
        alerts.append({
            "type": "High Temperature",
            "severity": "Critical",
            "message": "High body temperature detected.",
            "recommendation": "Check the cow immediately."
        })

    elif temp >= 39.5:
        risk = "Warning"
        reasons.append(
            f"Temperature: {temp:.1f}°C — above normal range"
        )
        alerts.append({
            "type": "Elevated Temperature",
            "severity": "Warning",
            "message": "Body temperature is elevated.",
            "recommendation": "Monitor the cow closely."
        })

    if activity == "Very Low":
        if risk != "Critical":
            risk = "Warning"

        reasons.append(
            "Activity: Very Low — unusual inactivity detected"
        )

        alerts.append({
            "type": "Unusual Inactivity",
            "severity": "Warning",
            "message": "Very low movement detected.",
            "recommendation": "Inspect the cow physically."
        })

    elif activity == "Low":
        if risk == "Low":
            risk = "Warning"

        reasons.append(
            "Activity: Low — movement below normal"
        )

    if battery < 15:
        reasons.append(
            f"Battery: {battery}% — critically low collar battery"
        )

        alerts.append({
            "type": "Low Battery",
            "severity": "Warning",
            "message": "Collar battery is critically low.",
            "recommendation": "Recharge or replace the collar battery."
        })

    if risk == "Low":
        score = random.randint(90, 98)
        recommendation = (
            "Cow appears healthy. Continue normal monitoring."
        )

    elif risk == "Warning":
        score = random.randint(65, 82)
        recommendation = (
            "Monitor this cow closely and consider physical inspection."
        )

    else:
        score = random.randint(25, 55)
        recommendation = (
            "Immediate physical inspection recommended."
        )

    return {
        "risk": risk,
        "score": score,
        "reasons": reasons,
        "alerts": alerts,
        "recommendation": recommendation
    }


# ============================================================
# HEALTH STATUS
# ============================================================

def get_status(cow):

    result = analyze_health(cow)

    if result["risk"] == "Critical":
        return "Critical"

    if result["risk"] == "Warning":
        return "Warning"

    return "Healthy"


# ============================================================
# SIMULATION ENGINE
# ============================================================

def simulate_data():

    for cow in st.session_state.cows:

        # Temperature changes slightly
        change = random.uniform(-0.12, 0.12)

        # Don't automatically destroy emergency simulation
        if cow.get("emergency", False):
            cow["temperature"] = 41.2
            cow["activity"] = "Very Low"

        else:
            cow["temperature"] = round(
                max(
                    37.2,
                    min(
                        41.5,
                        cow["temperature"] + change
                    )
                ),
                1
            )

            activities = [
                "High",
                "Normal",
                "Normal",
                "Normal",
                "Low"
            ]

            cow["activity"] = random.choice(activities)

        # Battery slowly decreases
        cow["battery"] = max(
            5,
            cow["battery"] - random.choice([0, 0, 1])
        )

        # GPS movement
        cow["latitude"] += random.uniform(-0.0003, 0.0003)
        cow["longitude"] += random.uniform(-0.0003, 0.0003)

        # Store history
        cow_id = cow["cowId"]

        st.session_state.history[cow_id].append({
            "time": datetime.now(),
            "temperature": cow["temperature"],
            "activity": {
                "High": 90,
                "Normal": 65,
                "Low": 35,
                "Very Low": 10
            }.get(cow["activity"], 50),
            "battery": cow["battery"]
        })

        # Keep last 50 readings
        st.session_state.history[cow_id] = \
            st.session_state.history[cow_id][-50:]

    st.session_state.last_update = datetime.now()


# ============================================================
# ALERT GENERATION
# ============================================================

def generate_alerts():

    for cow in st.session_state.cows:

        analysis = analyze_health(cow)

        for alert in analysis["alerts"]:

            # Don't continuously duplicate alerts
            recent = False

            for existing in st.session_state.alerts:

                if (
                    existing["cowId"] == cow["cowId"]
                    and existing["type"] == alert["type"]
                    and (
                        datetime.now() -
                        existing["timestamp"]
                    ).seconds < 60
                ):
                    recent = True
                    break

            if not recent:

                st.session_state.alerts.insert(
                    0,
                    {
                        "id": random.randint(100000, 999999),
                        "cowId": cow["cowId"],
                        "type": alert["type"],
                        "severity": alert["severity"],
                        "message": alert["message"],
                        "recommendation": alert["recommendation"],
                        "timestamp": datetime.now(),
                        "resolved": False
                    }
                )

    st.session_state.alerts = \
        st.session_state.alerts[:30]


# ============================================================
# EMERGENCY SIMULATION
# ============================================================

def simulate_emergency(cow_id):

    for cow in st.session_state.cows:

        if cow["cowId"] == cow_id:

            cow["temperature"] = 41.2
            cow["activity"] = "Very Low"
            cow["emergency"] = True

            alert = {
                "id": random.randint(100000, 999999),
                "cowId": cow_id,
                "type": "Emergency Health Risk",
                "severity": "Critical",
                "message": (
                    "Temperature 41.2°C with very low activity detected."
                ),
                "recommendation": (
                    "Immediate physical inspection recommended."
                ),
                "timestamp": datetime.now(),
                "resolved": False
            }

            st.session_state.alerts.insert(0, alert)

            st.session_state.selected_cow = cow_id

            break


# ============================================================
# NAVIGATION
# ============================================================

def navigate(page):

    st.session_state.page = page
    st.rerun()


# ============================================================
# LOGIN
# ============================================================

def login_page():

    st.markdown(
        "<div style='text-align:center; margin-top:70px;'>"
        "<div style='font-size:70px;'>🐄🛡️</div>"
        "<div class='brand'>CowGuard AI</div>"
        "<div class='subtitle'>"
        "AI-Powered Smart Cow Safety & Health Monitoring"
        "</div>"
        "</div>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        with st.container(border=True):

            st.subheader("Farmer Login")

            email = st.text_input(
                "Email",
                placeholder="farmer@example.com"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            if st.button(
                "🔐 Login",
                use_container_width=True,
                type="primary"
            ):

                st.session_state.logged_in = True
                st.session_state.page = "Dashboard"
                st.rerun()

            st.write("")

            if st.button(
                "🚀 Continue Demo",
                use_container_width=True
            ):

                st.session_state.logged_in = True
                st.session_state.page = "Dashboard"
                st.rerun()

            st.caption(
                "Demo Mode works without ESP32 hardware, database "
                "or external AI API."
            )


# ============================================================
# SIDEBAR
# ============================================================

def sidebar():

    with st.sidebar:

        st.markdown(
            "<div class='brand'>🐄 CowGuard AI</div>",
            unsafe_allow_html=True
        )

        st.caption(
            "Smart Agriculture • IoT • AI"
        )

        st.divider()

        if st.session_state.demo_mode:

            st.success("🟢 DEMO MODE: ON")

        st.markdown(
            "### Farm"
        )

        st.info(
            "🌱 Green Valley Dairy Farm"
        )

        pages = [
            ("🏠", "Dashboard"),
            ("🐄", "My Cows"),
            ("🗺️", "Live Tracking"),
            ("🧠", "AI Health"),
            ("🚨", "Alerts"),
            ("📊", "History"),
            ("📈", "Reports"),
            ("⚙️", "Settings")
        ]

        for icon, page in pages:

            if st.button(
                f"{icon} {page}",
                use_container_width=True,
                key=f"nav_{page}"
            ):

                navigate(page)

        st.divider()

        st.markdown("### Live System")

        st.markdown(
            f"""
            <div class='small-muted'>
            🟢 LIVE DATA<br>
            Last synchronized:<br>
            <b>{st.session_state.last_update.strftime("%H:%M:%S")}</b>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        if st.button(
            "🔄 Refresh Simulation",
            use_container_width=True
        ):

            simulate_data()
            generate_alerts()
            st.rerun()

        if st.button(
            "🚨 Simulate Emergency",
            use_container_width=True
        ):

            simulate_emergency("COW1237")
            st.rerun()

        st.divider()

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.logged_in = False
            st.rerun()


# ============================================================
# DASHBOARD
# ============================================================

def dashboard():

    # Simulation
    if st.session_state.demo_mode:

        simulate_data()
        generate_alerts()

    total = len(st.session_state.cows)

    statuses = [
        get_status(cow)
        for cow in st.session_state.cows
    ]

    healthy = statuses.count("Healthy")
    warning = statuses.count("Warning")
    critical = statuses.count("Critical")

    active_alerts = len([
        a for a in st.session_state.alerts
        if not a["resolved"]
    ])

    avg_temp = np.mean([
        cow["temperature"]
        for cow in st.session_state.cows
    ])

    avg_battery = np.mean([
        cow["battery"]
        for cow in st.session_state.cows
    ])

    st.markdown(
        "<div class='section-title'>Good Morning, Farmer 👋</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "Monitor your herd's health and safety in real time."
    )

    st.write("")

    # LIVE
    st.markdown(
        f"""
        <div class='live'>
        🟢 LIVE DATA
        &nbsp;&nbsp; Last synchronized:
        {datetime.now().strftime("%H:%M:%S")}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # Metrics
    cols = st.columns(7)

    metrics = [
        ("🐄", "Total Cows", total),
        ("🟢", "Healthy", healthy),
        ("🟡", "Warning", warning),
        ("🔴", "Critical", critical),
        ("🚨", "Active Alerts", active_alerts),
        ("🌡️", "Avg Temperature", f"{avg_temp:.1f}°C"),
        ("🔋", "Avg Battery", f"{avg_battery:.0f}%")
    ]

    for col, (icon, title, value) in zip(cols, metrics):

        with col:

            st.markdown(
                f"""
                <div class='metric-card'>
                    <div class='metric-title'>
                        {icon} {title}
                    </div>
                    <div class='metric-value'>
                        {value}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")

    # Herd overview
    left, right = st.columns([2, 1])

    with left:

        st.subheader("Herd Health Overview")

        data = pd.DataFrame({
            "Status": [
                "Healthy",
                "Warning",
                "Critical"
            ],
            "Cows": [
                healthy,
                warning,
                critical
            ]
        })

        fig = go.Figure(
            data=[
                go.Bar(
                    x=data["Status"],
                    y=data["Cows"],
                    text=data["Cows"],
                    textposition="auto"
                )
            ]
        )

        fig.update_layout(
            height=300,
            margin=dict(l=20, r=20, t=20, b=20),
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.subheader("System Status")

        st.success("🟢 IoT Simulator Online")
        st.success("🟢 AI Engine Online")
        st.success("🟢 GPS Tracking Online")
        st.success("🟢 Notification System Online")

    st.divider()

    st.subheader("🐄 Cows Requiring Attention")

    attention = [
        cow for cow in st.session_state.cows
        if get_status(cow) != "Healthy"
    ]

    if not attention:

        st.success(
            "All cows are currently healthy."
        )

    for cow in attention:

        status = get_status(cow)

        col1, col2, col3, col4, col5 = st.columns(
            [2, 1, 1, 1, 1]
        )

        with col1:

            st.markdown(
                f"**{cow['cowId']}**  \n"
                f"{cow['name']}"
            )

        with col2:
            st.write(f"**{status}**")

        with col3:
            st.write(f"{cow['temperature']:.1f}°C")

        with col4:
            st.write(cow["activity"])

        with col5:

            if st.button(
                "View",
                key=f"attention_{cow['cowId']}"
            ):

                st.session_state.selected_cow = cow["cowId"]
                navigate("Cow Details")


# ============================================================
# COW CARD
# ============================================================

def cow_card(cow):

    status = get_status(cow)

    if status == "Healthy":
        emoji = "🟢"
    elif status == "Warning":
        emoji = "🟡"
    else:
        emoji = "🔴"

    st.markdown(
        f"""
        <div class='cow-card'>
            <div style='font-size:42px;'>🐄</div>
            <div class='cow-id'>{cow['cowId']}</div>
            <div class='cow-name'>{cow['name']} • {cow['breed']}</div>
            <br>
            <div>{emoji} <b>{status}</b></div>
            <br>
            🌡️ <b>{cow['temperature']:.1f}°C</b><br>
            🏃 Activity: <b>{cow['activity']}</b><br>
            🔋 Battery: <b>{cow['battery']}%</b><br>
            📡 Collar: <b>Online</b>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "View Details",
        key=f"view_{cow['cowId']}",
        use_container_width=True
    ):

        st.session_state.selected_cow = cow["cowId"]
        navigate("Cow Details")


# ============================================================
# MY COWS
# ============================================================

def cows_page():

    st.markdown(
        "<div class='section-title'>My Cows 🐄</div>",
        unsafe_allow_html=True
    )

    st.caption(
        "Manage and monitor your complete herd."
    )

    search = st.text_input(
        "🔍 Search cow",
        placeholder="Search by ID, name or breed..."
    )

    filter_status = st.selectbox(
        "Filter by Health Status",
        [
            "All",
            "Healthy",
            "Warning",
            "Critical"
        ]
    )

    filtered = st.session_state.cows.copy()

    if search:

        search_lower = search.lower()

        filtered = [
            cow for cow in filtered
            if (
                search_lower in cow["cowId"].lower()
                or search_lower in cow["name"].lower()
                or search_lower in cow["breed"].lower()
            )
        ]

    if filter_status != "All":

        filtered = [
            cow for cow in filtered
            if get_status(cow) == filter_status
        ]

    st.write(
        f"Showing **{len(filtered)}** cows"
    )

    cols = st.columns(3)

    for index, cow in enumerate(filtered):

        with cols[index % 3]:

            cow_card(cow)

    st.divider()

    st.subheader("➕ Add New Cow")

    with st.expander("Add Cow"):

        col1, col2 = st.columns(2)

        with col1:

            new_id = st.text_input(
                "Cow ID",
                placeholder="COW1242"
            )

            new_name = st.text_input(
                "Name"
            )

            new_breed = st.selectbox(
                "Breed",
                [
                    "Gir",
                    "Sahiwal",
                    "Jersey",
                    "Holstein",
                    "Red Sindhi"
                ]
            )

            new_age = st.number_input(
                "Age",
                min_value=1,
                max_value=15,
                value=4
            )

        with col2:

            new_gender = st.selectbox(
                "Gender",
                ["Female", "Male"]
            )

            new_weight = st.number_input(
                "Weight (kg)",
                min_value=100,
                max_value=1000,
                value=450
            )

            new_collar = st.text_input(
                "Collar ID",
                placeholder="CG-1009"
            )

        if st.button(
            "Add Cow",
            type="primary"
        ):

            if not new_id:

                st.error("Please enter Cow ID.")

            else:

                new_cow = {
                    "cowId": new_id,
                    "name": new_name or "New Cow",
                    "breed": new_breed,
                    "age": new_age,
                    "gender": new_gender,
                    "weight": new_weight,
                    "collarId": new_collar or "CG-NEW",
                    "temperature": 38.4,
                    "activity": "Normal",
                    "battery": 100,
                    "latitude": 23.1760,
                    "longitude": 79.9860
                }

                st.session_state.cows.append(
                    new_cow
                )

                st.session_state.history[
                    new_id
                ] = []

                st.success(
                    f"{new_id} added successfully!"
                )

                st.rerun()


# ============================================================
# COW DETAILS
# ============================================================

def cow_details():

    cow_id = st.session_state.selected_cow

    cow = next(
        (
            c for c in st.session_state.cows
            if c["cowId"] == cow_id
        ),
        None
    )

    if cow is None:

        st.error("Cow not found.")

        if st.button("Back to Cows"):
            navigate("My Cows")

        return

    status = get_status(cow)
    analysis = analyze_health(cow)

    st.button(
        "← Back to My Cows",
        on_click=lambda: navigate("My Cows")
    )

    st.markdown(
        f"""
        <div class='section-title'>
        🐄 {cow['cowId']}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        f"{cow['name']} • {cow['breed']}"
    )

    # Basic info
    cols = st.columns(5)

    info = [
        ("Health", status),
        ("Temperature", f"{cow['temperature']:.1f}°C"),
        ("Activity", cow["activity"]),
        ("Battery", f"{cow['battery']}%"),
        ("Collar", "🟢 Online")
    ]

    for col, (title, value) in zip(cols, info):

        with col:

            st.metric(
                title,
                value
            )

    st.write("")

    left, right = st.columns([1, 2])

    with left:

        st.subheader("Cow Information")

        st.markdown(
            f"""
            **Cow ID:** {cow['cowId']}

            **Name:** {cow['name']}

            **Breed:** {cow['breed']}

            **Age:** {cow['age']} years

            **Gender:** {cow['gender']}

            **Weight:** {cow['weight']} kg

            **Collar ID:** {cow['collarId']}

            **GPS:** Connected
            """
        )

        # QR
        st.subheader("Cow QR Code")

        qr = qrcode.make(
            f"Cow ID: {cow['cowId']}"
        )

        buffer = io.BytesIO()

        qr.save(
            buffer,
            format="PNG"
        )

        st.image(
            buffer.getvalue(),
            width=180
        )

        st.caption(
            "Scan this QR code to identify the cow."
        )

    with right:

        st.subheader("🌡️ Body Temperature")

        history = pd.DataFrame(
            st.session_state.history[cow["cowId"]]
        )

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=history["time"],
                y=history["temperature"],
                mode="lines+markers",
                name="Temperature"
            )
        )

        fig.add_hline(
            y=39.5,
            line_dash="dash",
            annotation_text="Warning"
        )

        fig.add_hline(
            y=40.5,
            line_dash="dash",
            annotation_text="Critical"
        )

        fig.update_layout(
            height=350,
            xaxis_title="Time",
            yaxis_title="Temperature °C"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("🏃 Activity Monitoring")

        activity_map = {
            "High": 90,
            "Normal": 65,
            "Low": 35,
            "Very Low": 10
        }

        current_activity = activity_map.get(
            cow["activity"],
            50
        )

        st.progress(
            current_activity / 100
        )

        st.write(
            f"Current activity: **{cow['activity']}**"
        )

    st.divider()

    # AI
    st.subheader("🧠 AI Health Intelligence")

    ai_col1, ai_col2 = st.columns([1, 2])

    with ai_col1:

        st.markdown(
            f"""
            <div class='ai-box'>
                <div class='small-muted'>
                    HEALTH SCORE
                </div>
                <div class='score'>
                    {analysis['score']}/100
                </div>
                <b>Risk: {analysis['risk']}</b>
            </div>
            """,
            unsafe_allow_html=True
        )

    with ai_col2:

        st.markdown(
            f"""
            <div class='ai-box'>
                <h4>AI Recommendation</h4>
                <p>{analysis['recommendation']}</p>
                <hr>
                <b>Why this analysis?</b>
            </div>
            """,
            unsafe_allow_html=True
        )

        if analysis["reasons"]:

            for reason in analysis["reasons"]:

                st.write(
                    f"• {reason}"
                )

        else:

            st.write(
                "• Temperature is within normal range"
            )

            st.write(
                "• Activity is normal"
            )

    st.divider()

    st.subheader("📍 Current GPS Location")

    st.write(
        f"Latitude: `{cow['latitude']:.6f}`"
    )

    st.write(
        f"Longitude: `{cow['longitude']:.6f}`"
    )


# ============================================================
# LIVE TRACKING MAP
# ============================================================

def tracking_page():

    st.markdown(
        "<div class='section-title'>Live Tracking 🗺️</div>",
        unsafe_allow_html=True
    )

    st.caption(
        "Real-time simulated GPS locations of your herd."
    )

    center_lat = np.mean([
        cow["latitude"]
        for cow in st.session_state.cows
    ])

    center_lon = np.mean([
        cow["longitude"]
        for cow in st.session_state.cows
    ])

    farm_map = folium.Map(
        location=[
            center_lat,
            center_lon
        ],
        zoom_start=16
    )

    for cow in st.session_state.cows:

        status = get_status(cow)

        if status == "Healthy":
            color = "green"
        elif status == "Warning":
            color = "orange"
        else:
            color = "red"

        popup = folium.Popup(
            f"""
            <b>{cow['cowId']}</b><br>
            Status: {status}<br>
            Temperature: {cow['temperature']:.1f}°C<br>
            Battery: {cow['battery']}%<br>
            Activity: {cow['activity']}
            """,
            max_width=250
        )

        folium.Marker(
            [
                cow["latitude"],
                cow["longitude"]
            ],
            popup=popup,
            tooltip=cow["cowId"],
            icon=folium.Icon(
                color=color,
                icon="paw",
                prefix="fa"
            )
        ).add_to(farm_map)

    st_folium(
        farm_map,
        width=None,
        height=550
    )

    st.info(
        "🛰️ GPS positions are simulated for the hackathon demo. "
        "The same interface can later receive real ESP32/GPS data."
    )


# ============================================================
# AI HEALTH PAGE
# ============================================================

def ai_health_page():

    st.markdown(
        "<div class='section-title'>AI Health Intelligence 🧠</div>",
        unsafe_allow_html=True
    )

    st.caption(
        "Explainable sensor-based AI risk analysis."
    )

    cow_id = st.selectbox(
        "Select Cow",
        [
            cow["cowId"]
            for cow in st.session_state.cows
        ]
    )

    cow = next(
        cow for cow in st.session_state.cows
        if cow["cowId"] == cow_id
    )

    analysis = analyze_health(cow)

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Health Score",
            f"{analysis['score']}/100"
        )

    with col2:

        st.metric(
            "Risk Level",
            analysis["risk"]
        )

    with col3:

        st.metric(
            "Temperature",
            f"{cow['temperature']:.1f}°C"
        )

    st.write("")

    st.markdown(
        f"""
        <div class='ai-box'>

        <h3>🤖 AI Analysis</h3>

        <p>
        The current prototype uses explainable,
        sensor-based risk analysis.
        </p>

        <h4>Recommendation</h4>

        <p>
        {analysis['recommendation']}
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.subheader("Why this alert / score?")

    if analysis["reasons"]:

        for reason in analysis["reasons"]:

            st.warning(
                reason
            )

    else:

        st.success(
            "No abnormal sensor pattern detected."
        )

    st.divider()

    st.subheader("AI Decision Logic")

    st.code("""
IF temperature > 40.5°C
    → Critical Risk

IF temperature 39.5°C–40.5°C
    → Warning

IF activity = Very Low
    → Unusual inactivity warning

IF temperature > 40.5°C
AND activity = Very Low
    → Critical health risk

IF battery < 15%
    → Low battery warning
""")

    st.caption(
        "This is a hackathon prototype and not a medical-grade "
        "diagnostic system. A trained ML model can replace this "
        "rule engine in the future."
    )


# ============================================================
# ALERTS PAGE
# ============================================================

def alerts_page():

    st.markdown(
        "<div class='section-title'>Alerts 🚨</div>",
        unsafe_allow_html=True
    )

    active = [
        a for a in st.session_state.alerts
        if not a["resolved"]
    ]

    st.write(
        f"**{len(active)} active alerts**"
    )

    if not active:

        st.success(
            "🎉 No active alerts. Your herd looks good."
        )

    for alert in active:

        if alert["severity"] == "Critical":

            st.markdown(
                f"""
                <div class='alert-box alert-critical'>
                    <h3>🚨 Critical Alert</h3>
                    <b>{alert['type']}</b><br><br>
                    <b>Cow:</b> {alert['cowId']}<br>
                    <b>Message:</b> {alert['message']}<br>
                    <b>Time:</b> {alert['timestamp'].strftime("%H:%M:%S")}<br><br>
                    <b>Recommendation:</b>
                    {alert['recommendation']}
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f"""
                <div class='alert-box alert-warning'>
                    <h3>🟡 Warning</h3>
                    <b>{alert['type']}</b><br><br>
                    <b>Cow:</b> {alert['cowId']}<br>
                    <b>Message:</b> {alert['message']}<br>
                    <b>Time:</b> {alert['timestamp'].strftime("%H:%M:%S")}<br><br>
                    <b>Recommendation:</b>
                    {alert['recommendation']}
                </div>
                """,
                unsafe_allow_html=True
            )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                f"View {alert['cowId']}",
                key=f"alert_view_{alert['id']}"
            ):

                st.session_state.selected_cow = \
                    alert["cowId"]

                navigate("Cow Details")

        with col2:

            if st.button(
                "✓ Resolve",
                key=f"resolve_{alert['id']}"
            ):

                alert["resolved"] = True

                st.rerun()


# ============================================================
# HISTORY
# ============================================================

def history_page():

    st.markdown(
        "<div class='section-title'>Health History 📊</div>",
        unsafe_allow_html=True
    )

    cow_id = st.selectbox(
        "Select Cow",
        [
            cow["cowId"]
            for cow in st.session_state.cows
        ]
    )

    period = st.selectbox(
        "Date Range",
        [
            "Today",
            "7 Days",
            "30 Days"
        ]
    )

    history = pd.DataFrame(
        st.session_state.history.get(
            cow_id,
            []
        )
    )

    if history.empty:

        st.info(
            "No history available yet."
        )

        return

    st.subheader("Temperature History")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=history["time"],
            y=history["temperature"],
            mode="lines+markers"
        )
    )

    fig.update_layout(
        xaxis_title="Time",
        yaxis_title="Temperature °C",
        height=350
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Activity History")

    fig2 = go.Figure()

    fig2.add_trace(
        go.Bar(
            x=history["time"],
            y=history["activity"]
        )
    )

    fig2.update_layout(
        xaxis_title="Time",
        yaxis_title="Activity Level",
        height=300
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.subheader("Battery History")

    fig3 = go.Figure()

    fig3.add_trace(
        go.Scatter(
            x=history["time"],
            y=history["battery"],
            mode="lines+markers"
        )
    )

    fig3.update_layout(
        xaxis_title="Time",
        yaxis_title="Battery %",
        height=300
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )


# ============================================================
# REPORTS
# ============================================================

def reports_page():

    st.markdown(
        "<div class='section-title'>Reports & Analytics 📈</div>",
        unsafe_allow_html=True
    )

    cows = st.session_state.cows

    temperatures = [
        cow["temperature"]
        for cow in cows
    ]

    statuses = [
        get_status(cow)
        for cow in cows
    ]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Average Temperature",
            f"{np.mean(temperatures):.1f}°C"
        )

    with col2:
        st.metric(
            "Healthy %",
            f"{statuses.count('Healthy') / len(cows) * 100:.0f}%"
        )

    with col3:
        st.metric(
            "Warning Cows",
            statuses.count("Warning")
        )

    with col4:
        st.metric(
            "Critical Cows",
            statuses.count("Critical")
        )

    st.divider()

    st.subheader("Herd Temperature")

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=[
                cow["cowId"]
                for cow in cows
            ],
            y=temperatures,
            text=[
                f"{x:.1f}°C"
                for x in temperatures
            ],
            textposition="auto"
        )
    )

    fig.add_hline(
        y=39.5,
        line_dash="dash"
    )

    fig.update_layout(
        height=400,
        yaxis_title="Temperature °C"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Health Status Distribution")

    status_df = pd.DataFrame({
        "Status": [
            "Healthy",
            "Warning",
            "Critical"
        ],
        "Count": [
            statuses.count("Healthy"),
            statuses.count("Warning"),
            statuses.count("Critical")
        ]
    })

    fig2 = go.Figure(
        data=[
            go.Pie(
                labels=status_df["Status"],
                values=status_df["Count"],
                hole=0.5
            )
        ]
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # CSV REPORT
    report = pd.DataFrame([
        {
            "Cow ID": cow["cowId"],
            "Name": cow["name"],
            "Breed": cow["breed"],
            "Temperature": cow["temperature"],
            "Activity": cow["activity"],
            "Battery": cow["battery"],
            "Health Status": get_status(cow),
            "Health Score": analyze_health(cow)["score"]
        }
        for cow in cows
    ])

    csv = report.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "📥 Generate CSV Report",
        csv,
        "cowguard_ai_report.csv",
        "text/csv",
        use_container_width=True
    )


# ============================================================
# SETTINGS
# ============================================================

def settings_page():

    st.markdown(
        "<div class='section-title'>Settings ⚙️</div>",
        unsafe_allow_html=True
    )

    st.subheader("Farm Profile")

    farm_name = st.text_input(
        "Farm Name",
        "Green Valley Dairy Farm"
    )

    farmer_name = st.text_input(
        "Farmer Name",
        "Demo Farmer"
    )

    phone = st.text_input(
        "Contact Number",
        "+91 98765 43210"
    )

    st.divider()

    st.subheader("Alert Settings")

    temp_threshold = st.number_input(
        "High Temperature Threshold °C",
        value=40.5,
        step=0.1
    )

    battery_threshold = st.number_input(
        "Low Battery Threshold %",
        value=15,
        step=1
    )

    inactivity = st.number_input(
        "Inactivity Duration Minutes",
        value=45,
        step=5
    )

    st.divider()

    st.subheader("System")

    demo = st.toggle(
        "Demo / Simulation Mode",
        value=st.session_state.demo_mode
    )

    st.session_state.demo_mode = demo

    dark = st.toggle(
        "Dark Mode",
        value=st.session_state.dark_mode
    )

    st.session_state.dark_mode = dark

    notifications = st.toggle(
        "Emergency Notifications",
        value=True
    )

    st.write("")

    st.success(
        "Settings saved for the current demo session."
    )


# ============================================================
# MAIN APPLICATION
# ============================================================

if not st.session_state.logged_in:

    login_page()

else:

    sidebar()

    page = st.session_state.page

    if page == "Dashboard":

        dashboard()

    elif page == "My Cows":

        cows_page()

    elif page == "Cow Details":

        cow_details()

    elif page == "Live Tracking":

        tracking_page()

    elif page == "AI Health":

        ai_health_page()

    elif page == "Alerts":

        alerts_page()

    elif page == "History":

        history_page()

    elif page == "Reports":

        reports_page()

    elif page == "Settings":

        settings_page()