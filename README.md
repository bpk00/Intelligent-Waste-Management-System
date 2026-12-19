# ♻️ Intelligent Waste Management System (IWMS)

An intelligent multi-agent system for monitoring waste bins, prioritising waste collection, coordinating collection vehicles, planning collection routes, and recovering from vehicle failures.

---

## 📌 1. Project Overview

The **Intelligent Waste Management System (IWMS)** is a simulation-based waste management solution developed using multi-agent system concepts.

Traditional waste collection systems often depend on fixed schedules and manual decisions. This system introduces intelligent agents that monitor waste levels, make collection decisions, coordinate vehicles, and adapt to unexpected situations.

The system uses simulated sensor readings to monitor waste bins across different locations. Based on the collected information, agents determine collection priorities and assign suitable vehicles.

It also supports backup vehicle activation and task recovery when a vehicle fails during operation.

A Streamlit dashboard provides a visual interface for monitoring waste levels, vehicle assignments, collection routes, system status, and AI-generated operational explanations.

---

## 🎯 2. Main Objectives

- Monitor waste levels in multiple collection bins.
- Identify bins that require waste collection.
- Prioritise collection tasks based on waste levels.
- Allocate collection tasks to suitable vehicles.
- Coordinate vehicles based on their available capacity.
- Activate backup vehicles when necessary.
- Recover pending collection tasks after vehicle failures.
- Generate collection routes using simulated distance information.
- Validate vehicle assignments and collection tasks.
- Provide understandable operational explanations using Gemini AI.

---

## 🏗️ 3. System Architecture

The system follows a multi-agent architecture in which specialised agents perform different responsibilities and cooperate to complete waste collection operations.

### 🔄 Agent Workflow

```text
          Simulated Waste Sensors
                    |
                    v
           Monitoring Agent
                    |
                    v
            Decision Agent
                    |
                    v
       Vehicle Coordination Agent
                    |
                    v
          Vehicle Bid Agent
                    |
                    v
          Vehicle Allocation
                    |
                    v
           Collection Routes
                    |
                    v
          Vehicle Failure?
                    |
             Yes    |    No
               |    |
               v    |
          Recovery Agent
               |    |
               v    v
          Validation Agent
                    |
                    v
             Final Results
                    |
                    v
          Streamlit Dashboard
                    |
                    v
          Gemini AI Explanation
```

---

## 🤖 4. Intelligent Agents and Responsibilities

### 📡 4.1 Monitoring Agent

The Monitoring Agent observes simulated waste sensor readings and identifies the current waste conditions of each bin.

**Responsibilities:**
- Read waste-level information.
- Monitor multiple waste bins.
- Identify bins that require collection.
- Generate collection requests based on waste levels.

### 🧠 4.2 Decision Agent

The Decision Agent analyses waste levels and determines collection priorities.

The system uses the following priority rules:

| Waste Level | Priority |
|---|---|
| 90% or above | Urgent |
| 80%–89% | High |
| 60%–79% | Medium |
| Below 60% | No Collection Required |

These rules allow the system to prioritise bins with higher waste levels.

### 🚛 4.3 Vehicle Coordination Agent

The Vehicle Coordination Agent manages available collection vehicles and allocates collection tasks.

**Responsibilities:**
- Identify available vehicles.
- Check vehicle capacity.
- Coordinate task allocation.
- Activate backup vehicles when normal vehicles cannot handle a task.
- Continue allocating other possible tasks when some tasks cannot be assigned.

The system uses a greedy best-fit allocation approach to select a suitable vehicle for each collection task.

### 🤝 4.4 Vehicle Bid Agent

The Vehicle Bid Agent evaluates potential vehicle assignments.

It considers the remaining vehicle capacity after accepting a collection task and generates a bid score to support vehicle selection.

This allows the coordination process to select a suitable vehicle instead of assigning tasks randomly.

### 🔧 4.5 Recovery Agent

The Recovery Agent handles unexpected vehicle failures.

When a vehicle failure is simulated, the agent:

1. Identifies the failed vehicle.
2. Marks the vehicle as unavailable.
3. Identifies the pending tasks assigned to that vehicle.
4. Searches for other available vehicles.
5. Checks whether alternative vehicles have sufficient remaining capacity.
6. Reassigns recoverable tasks.
7. Reports tasks that cannot be recovered.

This provides adaptability and fault recovery within the system.

### ✅ 4.6 Validation Agent

The Validation Agent checks the final vehicle assignments and collection results.

It verifies whether:

- Assigned vehicles are available.
- Vehicle capacity limits are respected.
- Collection tasks have valid assignments.
- Recovered tasks are assigned correctly.

The agent provides a validation result for the final system output.

---

## 🧩 5. Intelligent System Capabilities

The system demonstrates several intelligent system characteristics.

| Capability | Implementation |
|---|---|
| Monitoring | Observes simulated waste sensor readings. |
| Reasoning | Uses waste-level rules to determine collection priorities. |
| Decision-making | Selects suitable vehicles for collection tasks. |
| Coordination | Coordinates task allocation among vehicles. |
| Adaptation | Activates backup vehicles when required. |
| Recovery | Reassigns pending tasks after vehicle failures. |
| Validation | Checks final assignments and capacity constraints. |

---

## 🚚 6. Vehicle Management

The system includes normal collection vehicles and backup vehicles.

**Normal Vehicles**
- V001
- V002
- V003
- V005

**Backup Vehicles**
- V004
- V006

Backup vehicles are activated when normal vehicles cannot accommodate additional collection tasks.

Each vehicle has:

- Vehicle ID
- Collection capacity
- Current location
- Availability status
- Assigned collection tasks

The system checks available capacity before assigning collection tasks.

---

## 🗺️ 7. Collection Route Planning

The system generates collection routes based on vehicle starting locations and assigned collection stops.

A simulated distance matrix is used to calculate distances between locations.

The route information includes:

- Vehicle starting location.
- Assigned collection stops.
- Distance between consecutive locations.
- Total calculated route distance.
- Number of assigned collection tasks.

The dashboard presents the generated routes in a structured format.

**Note:** Route distances are calculated using the supplied simulated distance matrix. The map representation is illustrative and does not provide live GPS tracking or real road navigation.

---

## ⚠️ 8. Vehicle Failure Simulation

The system provides a facility to simulate vehicle failures.

Users can select a vehicle from the dashboard and execute the workflow with the selected failure scenario.

When a vehicle fails, the Recovery Agent attempts to reassign its pending collection tasks to other available vehicles.

This demonstrates fault tolerance and adaptive decision-making.

---

## 🖥️ 9. Streamlit Dashboard

The system includes an interactive dashboard developed using Streamlit.

### 📊 Dashboard Features

**1. Dashboard Overview**
- Displays important system information.
- Provides a summary of waste collection operations.

**2. Waste Bin Monitoring**
- Displays individual waste bins.
- Shows simulated waste levels.
- Displays collection priority levels.
- Allows users to adjust sensor readings.

**3. Vehicle Coordination**
- Displays normal and backup vehicles.
- Shows vehicle capacity and availability.
- Displays assigned waste and remaining capacity.
- Indicates failed and activated backup vehicles.

**4. Smart City Map**
- Displays simulated bin locations.
- Displays vehicle starting locations.
- Visualises collection routes.

**5. Collection Routes**
- Displays routes generated for each vehicle.
- Shows collection stops and distances.
- Displays total route distance and assigned tasks.

**6. Vehicle Failure and Recovery**
- Allows users to simulate vehicle failures.
- Displays recovered and pending tasks.

**7. System Validation**
- Displays the final validation result.

**8. AI Operator Explanation**
- Uses Gemini AI to explain system operations.
- Provides a natural-language summary of collection decisions.
- Explains vehicle allocation and recovery outcomes.
- Provides operational insights based on workflow results.
- Includes a fallback explanation when AI services are unavailable.

---

## 🛠️ 10. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive dashboard |
| Pandas | Data handling and processing |
| Pydantic | Data validation and structured models |
| LangGraph | Workflow coordination |
| Folium | Interactive map visualisation |
| Streamlit-Folium | Folium integration with Streamlit |
| Google Gemini API | AI-generated operational explanations |
| CSV | Simulated sensor, vehicle and distance data |

---

## 📁 11. Project Structure

```text
Intelligent-Waste-Management-System/
│
├── agents/
│   ├── monitoring_agent.py
│   ├── decision_agent.py
│   ├── vehicle_agent.py
│   ├── vehicle_bid_agent.py
│   ├── recovery_agent.py
│   └── validation_agent.py
│
├── models/
│   └── schemas.py
│
├── workflows/
│   └── waste_workflow.py
│
├── services/
│   └── gemini_service.py
│
├── data/
│   ├── bins.csv
│   ├── vehicles.csv
│   └── distances.csv
│
├── images/
│   ├── SmartCityRecyclingatDawn.png
│   └── Chatbot.png
│
├── logs/
│
├── .env
├── app.py
├── test_workflow.py
└── README.md
```

---

## ⚙️ 12. Installation and Setup

### 📋 Prerequisites

- Python 3.10 or later
- pip
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd Intelligent-Waste-Management-System
```

Alternatively, download and extract the project folder.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install streamlit pandas pydantic langgraph folium streamlit-folium google-genai python-dotenv
```

### Step 4: Configure Gemini API

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Keep the `.env` file private. Do not upload API keys to a public repository.

The system also provides a fallback explanation when Gemini AI is unavailable.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

---

## 🧪 13. Running the Workflow Tests

To execute the workflow independently of the dashboard, run:

```bash
python test_workflow.py
```

This allows the agent workflow, vehicle allocation, recovery process and validation results to be tested.

### Simulating Waste Sensor Readings

The system also supports custom sensor readings through the workflow.

**Example:**

```python
from workflows.waste_workflow import run_waste_system

run_waste_system(
    sensor_readings={
        "B001": 95,
        "B002": 95,
        "B003": 95,
        "B004": 95,
        "B005": 95,
        "B006": 95
    }
)
```

This example simulates a situation where all six waste bins have high waste levels.

---

## 🔍 14. Example System Scenarios

### Scenario 1: Normal Waste Collection

- The Monitoring Agent reads waste levels.
- The Decision Agent determines collection priorities.
- The Vehicle Coordination Agent allocates tasks.
- The Vehicle Bid Agent supports vehicle selection.
- Collection routes are generated.
- The Validation Agent checks the results.

### Scenario 2: All Bins Have High Waste Levels

When all bins reach high waste levels, the system generates collection requests for all eligible bins.

Normal vehicles are allocated first. Backup vehicles are activated when additional capacity is required.

### Scenario 3: Vehicle Failure

When a vehicle fails, the Recovery Agent identifies its pending tasks and attempts to reassign them to other available vehicles.

If no suitable vehicle is available, the system reports the affected tasks.

### Scenario 4: Insufficient Vehicle Capacity

When no available vehicle has sufficient remaining capacity, the affected task remains unassigned and the system reports the reason.

The system does not discard other successful vehicle assignments.

---

## ⚠️ 15. Project Limitations

- Waste sensor readings are simulated rather than collected from physical IoT devices.
- Vehicle locations are predefined rather than obtained through live GPS.
- Collection distances are based on a simulated distance matrix.
- The system does not perform live traffic analysis.
- Vehicle allocation uses a greedy best-fit approach rather than a globally optimal route optimisation algorithm.
- Gemini explanations depend on API availability and internet connectivity.

---

## 🚀 16. Future Improvements

- Integrate real IoT waste-level sensors.
- Introduce live GPS-based vehicle tracking.
- Use real road network distances and route optimisation.
- Predict future waste levels using machine learning.
- Include fuel consumption and collection costs in vehicle allocation.
- Develop a database for storing historical waste collection information.
- Add user authentication and role-based access.

---

## 🎓 17. Academic Project Information

**Project Name:** Intelligent Waste Management System (IWMS)

**Module:** Intelligent Systems and Agent Technology

**Project Type:** Multi-Agent Intelligent System

**Implementation:** Python-based simulation with an interactive Streamlit dashboard

---

## 🖼️ Project Images

### IWMS Dashboard

![IWMS Dashboard](images/dashboard.png)


---

**♻️ IWMS – Intelligent decisions for smarter waste collection.**