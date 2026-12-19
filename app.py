import os
from pathlib import Path

import pandas as pd
import streamlit as st

# --------------------------------------------------
# PROJECT SETUP
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

from workflows.waste_workflow import run_waste_system

st.set_page_config(
    page_title="IWMS | Intelligent Waste Management",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    font-size: 20px !important;
}

.stApp {
    background-color: #f3f6fc;
}

/* Main content */

.block-container {
    max-width: 1450px;
    padding-top: 1rem;
    padding-bottom: 2rem;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102b55, #174477);
}

/* Sidebar default text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: white !important;
}

/*   VEHICLE FAILURE DROPDOWN */

/* Force blue dropdown border on hover, focus and open */
[data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover,
[data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus,
[data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within {
    border: 1px solid #2d65bd !important;
    box-shadow: 0 0 0 1px #2d65bd !important;
    outline: none !important;
}

/* Override BaseWeb focus state */
[data-testid="stSidebar"] [data-baseweb="select"]:focus-within > div {
    border-color: #2d65bd !important;
    box-shadow: 0 0 0 1px #2d65bd !important;
}

/* Titles */

.main-title {
    color: #102b55;
    font-size: 35px;
    font-weight: 800;
    margin-bottom: 0;
}

.subtitle {
    color: #718096;
    font-size: 25px;
    margin-bottom: 25px;
}

.section-title {
    color: #102b55;
    font-size: 25px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 12px;
}

/* Remove Streamlit top header */
header[data-testid="stHeader"] {
    display: none;
}

/* Hide Streamlit toolbar */
[data-testid="stToolbar"] {
    display: none !important;
}

/* Hide Deploy button */
.stDeployButton {
    display: none !important;
}

/* Hide Main Menu */
#MainMenu {
    visibility: hidden;
}

/* Hide Streamlit footer */
footer {
    visibility: hidden;
}

/* Metric cards */

.metric-card {
    background: white;
    padding: 18px;
    border-radius: 13px;
    border: 1px solid #e1e8f2;
    box-shadow: 0 2px 7px rgba(16, 43, 85, 0.04);
}

.metric-label {
    color: #718096;
    
    font-weight: 600;
}

.metric-value {
    color: #102b55;
    
    font-weight: 800;
    margin-top: 5px;
}

/* Information panels */

.panel {
    background: white;
    border: 1px solid #e1e8f2;
    border-radius: 13px;
    padding: 16px;
    margin-bottom: 12px;
}

/* AI explanation */

.ai-panel {
    background: linear-gradient(135deg, #edf4ff, #ffffff);
    border: 1px solid #b9cff5;
    border-left: 5px solid #2864c5;
    border-radius: 13px;
    padding: 20px;
    margin-top: 10px;
}

.ai-heading {
    color: #174477;
    
    font-weight: 800;
    margin-bottom: 8px;
}

.ai-caption {
    color: #64748b;
    
    margin-bottom: 12px;
}

/* Buttons */

div.stButton > button {
    border-radius: 9px;
    font-weight: 650;
    min-height: 43px;
}

/* Run button */
div.stButton > button[kind="primary"] {
    background-color: #C53948 !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    
    font-weight: 700 !important;
    min-height: 48px !important;
}

div.stButton > button[kind="primary"]:hover {
    border: 1px solid white !important;
    border-color: white !important;
}

/* Reset button */
div.stButton > button[kind="secondary"] {
    background-color: #ffffff !important;
    color: black !important;
    border: 1px solid #C53948 !important;
    border-radius: 9px !important;
    font-weight: 650 !important;
    min-height: 43px !important;
}

div.stButton > button[kind="secondary"]:hover {
    background-color: #e8f0fc !important;
    color: black !important;
    border-color: #C53948 !important;
}

/* Force black text inside sidebar Reset button */
[data-testid="stSidebar"] div.stButton > button[kind="secondary"],
[data-testid="stSidebar"] div.stButton > button[kind="secondary"] * {
    color: black !important;
}

/* Progress bars */

.stProgress > div > div > div > div {
    background-color: #2864c5;
}

/* Data text */

.small-note {
    color: #718096;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    bins = pd.read_csv(BASE_DIR / "data" / "bins.csv")
    vehicles = pd.read_csv(BASE_DIR / "data" / "vehicles.csv")

    distances = pd.read_csv(
        BASE_DIR / "data" / "distances.csv",
        index_col="location"
    )

    return bins, vehicles, distances


try:
    bins_data, _, distance_data = load_data()

    # Always load the latest vehicle information
    vehicles_data = pd.read_csv(
        BASE_DIR / "data" / "vehicles.csv"
    )

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "system_result" not in st.session_state:
    st.session_state.system_result = None

if "last_run_vehicle" not in st.session_state:
    st.session_state.last_run_vehicle = None

if "last_run_readings" not in st.session_state:
    st.session_state.last_run_readings = None


# Initialize sensor widgets

for row in bins_data.itertuples():

    key = f"sensor_{row.bin_id}"

    if key not in st.session_state:
        st.session_state[key] = int(row.waste_level)


# --------------------------------------------------
# RESET FUNCTION
# --------------------------------------------------

def reset_dashboard():

    st.session_state.system_result = None
    st.session_state.last_run_vehicle = None
    st.session_state.last_run_readings = None

    for row in bins_data.itertuples():

        st.session_state[f"sensor_{row.bin_id}"] = int(
            row.waste_level
        )


# --------------------------------------------------
# RUN WORKFLOW
# --------------------------------------------------

def execute_workflow(failed_vehicle):

    readings = {
        str(row.bin_id): int(
            st.session_state[f"sensor_{row.bin_id}"]
        )
        for row in bins_data.itertuples()
    }

    try:

        with st.spinner("Agents are monitoring bins, prioritizing requests and coordinating vehicles..."):

            result = run_waste_system(
                failed_vehicle_id=failed_vehicle,
                sensor_readings=readings
            )

            st.session_state.system_result = result
            st.session_state.last_run_vehicle = failed_vehicle
            st.session_state.last_run_readings = readings.copy()

    except Exception as error:

        st.session_state.system_result = None
        st.error(f"Workflow error: {error}")


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.image(
        BASE_DIR / "images" / "SmartCityRecyclingatDawn.png",
        use_container_width=True
    )

    st.markdown(
        """
        <div style="text-align:center;">
            <h2 style="margin:0;">♻️ IWMS</h2>
            <p style="font-size:30px; font-weight:bold;">
                INTELLIGENT WASTE OPERATIONS
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("▤ Waste Sensor Simulator")

    st.caption("Adjust the simulated waste levels of the bins.")

    for row in bins_data.itertuples():

        st.slider(
            f"{row.bin_id} | {row.location}",
            min_value=0,
            max_value=100,
            key=f"sensor_{row.bin_id}"
        )

    st.divider()

    st.subheader("⚠ Vehicle Failure")

    vehicle_options = vehicles_data["vehicle_id"].astype(str).tolist()

    default_index = (
        vehicle_options.index("V003")
        if "V003" in vehicle_options
        else 0
    )

    failed_vehicle = st.selectbox(
        "Select vehicle to simulate failure",
        vehicle_options,
        index=default_index
    )

    st.caption(
        "The selected vehicle will be treated as failed "
        "during the simulation."
    )

    run_clicked = st.button(
        "▶ Run Waste Management System",
        type="primary",
        use_container_width=True,
        key="run_system"
    )

    st.button(
        "↻ Reset Dashboard",
        type="secondary",
        use_container_width=True,
        on_click=reset_dashboard,
        key="reset_dashboard"
    )

    st.divider()

    st.caption("Python | Streamlit | LangGraph")
    st.caption("Pydantic | Gemini AI")


if run_clicked:
    execute_workflow(failed_vehicle)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">♻ Intelligent Waste Management</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle" style="font-size:20px;">
        Multi-Agent Waste Monitoring, Intelligent Collection,
        Vehicle Coordination and Recovery
    </div>
    """,
    unsafe_allow_html=True
)

result = st.session_state.system_result


# --------------------------------------------------
# DASHBOARD OVERVIEW
# --------------------------------------------------

st.markdown(
    '<div class="section-title">▦ Dashboard Overview</div>',
    unsafe_allow_html=True
)

if result:

    metrics = [
        (len(bins_data), "Total Waste Bins", "▤"),
        (len(result.get("requests", [])), "Collection Requests", "♻"),
        (len(result.get("final_assignments", [])), "Final Assignments", "🚛"),
        (len(result.get("failed_tasks", [])), "Unassigned After Recovery", "!")
    ]

else:

    metrics = [
        (len(bins_data), "Total Waste Bins", "▤"),
        ("—", "Collection Requests", "♻"),
        ("—", "Final Assignments", "🚛"),
        ("—", "Recovered Tasks", "↻")
    ]


columns = st.columns(4)

for column, (value, label, symbol) in zip(columns, metrics):

    with column:

        st.markdown(
            f"""
            <div class="metric-card">
                <div style="">{symbol}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


if result is None:

    st.info(
        "Adjust the sensor readings from the sidebar "
        "and click Run Waste Management System to begin."
    )


# --------------------------------------------------
# WASTE BIN MONITORING
# --------------------------------------------------

st.markdown(
    '<div class="section-title">▤ Waste Bin Monitoring</div>',
    unsafe_allow_html=True
)

priority_lookup = {}

if result:

    priority_lookup = {
        item.bin_id: item.priority
        for item in result.get("prioritized_requests", [])
    }


# Readings used in the latest simulation

if result:

    display_readings = st.session_state.last_run_readings

else:

    display_readings = {
        str(row.bin_id): st.session_state[f"sensor_{row.bin_id}"]
        for row in bins_data.itertuples()
    }


# Detect changed sensor values

current_readings = {
    str(row.bin_id): st.session_state[f"sensor_{row.bin_id}"]
    for row in bins_data.itertuples()
}

if result and current_readings != st.session_state.last_run_readings:

    st.warning(
        "Sensor values have changed since the last simulation. "
        "Run the system again to update the results."
    )


columns = st.columns(3)

for index, row in enumerate(bins_data.itertuples()):

    bin_id = str(row.bin_id)
    level = display_readings[bin_id]

    if result:

        priority = priority_lookup.get(
            bin_id,
            "No collection required"
        )

    else:

        if level >= 90:
            priority = "Urgent"

        elif level >= 80:
            priority = "High"

        elif level >= 60:
            priority = "Medium"

        else:
            priority = "No collection required"


    with columns[index % 3]:

        with st.container(border=True):

            st.markdown(f"**▤ {bin_id} - {row.location}**")

            st.progress(level / 100)

            st.write(f"Waste Level: **{level}%**")

            if priority == "Urgent":

                st.error("● URGENT")

            elif priority == "High":

                st.warning("● HIGH")

            elif priority == "Medium":

                st.info("● MEDIUM")

            else:

                st.success("✓ No collection required")


# --------------------------------------------------
# VEHICLE COORDINATION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🚛 Vehicle Coordination</div>',
    unsafe_allow_html=True
)

if result:

    final_assignments = result.get("final_assignments", [])

    columns = st.columns(2)

    for index, vehicle in enumerate(vehicles_data.itertuples()):

        vehicle_id = str(vehicle.vehicle_id)
        capacity = float(vehicle.capacity)

        assigned = [
            item for item in final_assignments
            if item.vehicle_id == vehicle_id
        ]

        used = sum(
            float(item.waste_kg)
            for item in assigned
        )

        failed = vehicle_id == st.session_state.last_run_vehicle
        is_backup = vehicle_id in ["V004", "V006"]

        with columns[index % 2]:

            with st.container(border=True):

                st.markdown(f"**🚛 Vehicle {vehicle_id}**")

                if failed:

                    st.error("✕ Failed (Simulated)")
                    st.caption("Tasks transferred to other available vehicles where possible.")

                    st.write("Vehicle unavailable.")

                elif is_backup:

                    if assigned:

                        st.warning("◆ Backup Vehicle Activated")

                    else:

                        st.info("◆ Backup Vehicle Available")

                    st.write(f"Capacity: **{capacity:.0f} kg**")
                    st.write(f"Assigned waste: **{used:.0f} kg**")
                    st.write(f"Remaining capacity: **{capacity-used:.0f} kg**")

                    st.progress(min(used / capacity, 1.0))

                else:

                    if assigned:

                        st.success("✓ Assigned to collection tasks")

                    else:

                        st.info("Available")

                    st.write(f"Capacity: **{capacity:.0f} kg**")

                    st.write(f"Assigned waste: **{used:.0f} kg**")

                    st.write(
                        f"Remaining capacity: **{capacity-used:.0f} kg**"
                    )

                    st.progress(min(used / capacity, 1.0))

else:

    st.info("Vehicle information will appear after running the system.")


# --------------------------------------------------
# COLLECTION ROUTES
# --------------------------------------------------

st.markdown(
    '<div class="section-title">⌖ Collection Routes</div>',
    unsafe_allow_html=True
)

if result:

    routes = result.get("final_routes", {})

    vehicle_locations = {
        str(row.vehicle_id): str(row.current_location)
        for row in vehicles_data.itertuples()
    }

    if routes:

        for vehicle_id, route in routes.items():

            start = vehicle_locations.get(
                vehicle_id,
                "Unknown"
            )

            current = start
            total_distance = 0

            route_data = []

            # Starting location
            route_data.append({
                "Stop": "START",
                "Location": start,
                "Distance from Previous": "—",
                "Type": "Vehicle Starting Point"
            })

            # Collection stops
            for number, stop in enumerate(route, start=1):

                try:
                    distance = float(
                        distance_data.loc[current, stop]
                    )
                except (KeyError, TypeError, ValueError):
                    distance = 0

                total_distance += distance

                route_data.append({
                    "Stop": number,
                    "Location": stop,
                    "Distance from Previous": f"{distance:.1f} km",
                    "Type": "Waste Collection"
                })

                current = stop

            # Calculate total route distance

            route_df = pd.DataFrame(route_data)

            with st.container(border=True):

                st.markdown(f"### Vehicle {vehicle_id}")

                col1, col2, col3 = st.columns(3)

                assigned_count = sum(
                    1 for item in result.get("final_assignments", [])
                    if item.vehicle_id == vehicle_id
                )

                with col1:
                    st.metric("Collection Stops", len(route))

                with col2:
                    st.metric("Total Distance", f"{total_distance:.1f} km")

                with col3:
                    st.metric("Assigned Tasks", assigned_count)

                st.dataframe(
                    route_df,
                    use_container_width=True,
                    hide_index=True
                )

                if route:

                    st.caption(
                        f"Route: {' → '.join([start] + list(route))}"
                    )

                else:

                    st.caption("No collection stops assigned.")

    else:

        st.info("No collection routes were generated.")

else:

    st.info("Collection routes will appear after running the system.")
    

# --------------------------------------------------
# VEHICLE FAILURE AND RECOVERY
# --------------------------------------------------

st.markdown(
    '<div class="section-title">↻ Vehicle Failure and Recovery</div>',
    unsafe_allow_html=True
)

if result:

    recovered = result.get("recovered_assignments", [])
    failed_tasks = result.get("failed_tasks", [])
    reasons = result.get("failed_task_reasons", {})

    if recovered:

        st.success("✓ Recovery Agent successfully reassigned tasks.")

        for item in recovered:

            st.markdown(
                f"""
                <div class="panel">
                    <b>♻ {item.bin_id} - {item.location}</b><br>
                    <span style="color:#64748b;">
                        Reassigned to
                    </span>
                    <b>{item.vehicle_id}</b>
                    &nbsp; | &nbsp;
                    {item.waste_kg:.0f} kg
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.info("No tasks required vehicle failure recovery.")

    if failed_tasks:

        st.error("⚠ Some tasks could not be recovered.")

        for task in failed_tasks:

            st.write(
                f"• {task}: {reasons.get(task, 'Reason not provided')}"
            )

    else:

        st.success("✓ All affected tasks were successfully recovered.")


    # Show any initial tasks that were not assigned

    initial_assignments = result.get("assignments", [])

    assigned_bin_ids = {
        item.bin_id for item in initial_assignments
    }

    requested_bin_ids = {
        item.bin_id for item in result.get("prioritized_requests", [])
    }

    initially_unassigned = requested_bin_ids - assigned_bin_ids

    if initially_unassigned:

        st.warning(
            "Some collection requests were not assigned "
            "during the initial vehicle coordination."
        )

        for bin_id in sorted(initially_unassigned):

            st.write(f"• {bin_id}")

else:

    st.info("Recovery information will appear after running the system.")


# --------------------------------------------------
# SYSTEM VALIDATION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">✓ System Validation</div>',
    unsafe_allow_html=True
)

if result:

    initial_valid = bool(
        result.get("validation_result", False)
    )

    final_valid = bool(
        result.get("final_validation_result", False)
    )

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown("**Initial Validation**")

            if initial_valid:

                st.success("✓ PASSED")

            else:

                st.error("✕ FAILED")


    with col2:

        with st.container(border=True):

            st.markdown("**Final Validation**")

            if final_valid:

                st.success("✓ PASSED")

            else:

                st.error("✕ FAILED")

else:

    st.info("Validation results will appear after running the system.")


# --------------------------------------------------
# GEMINI AI OPERATOR EXPLANATION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">✦ AI Operator Explanation</div>',
    unsafe_allow_html=True
)

if result:

    explanation = result.get("operator_explanation", "")

    if explanation:

        # AI Assistant Panel
        with st.container(border=True):

            st.markdown(
                """
                <div class="ai-heading">
                    ✦ Gemini AI Analysis
                </div>
                <div class="ai-caption">
                    Intelligent system summary and operational recommendations
                </div>
                """,
                unsafe_allow_html=True
            )

            left, center, right = st.columns([1, 2, 1])

            with center:
                st.image(
                    BASE_DIR / "images" / "Chatbot.png",
                    use_container_width=True
                )

        # AI Explanation
        with st.container(border=True):
            st.markdown("### Operational Analysis")
            st.markdown(explanation)

    else:
        st.warning("No AI explanation was returned.")

else:
    st.info("The AI operator explanation will appear after running the system.")

    
# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#718096;">
        ♻ IWMS | Intelligent Waste Management System<br>
        Multi-Agent Simulation | Python | LangGraph | Gemini AI
    </div>
    """,
    unsafe_allow_html=True
)
