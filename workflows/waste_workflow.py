
from typing import TypedDict

import pandas as pd
from langgraph.graph import StateGraph, START, END

from agents.monitoring_agent import MonitoringAgent
from agents.decision_agent import DecisionAgent
from agents.vehicle_agent import VehicleCoordinationAgent
from agents.validation_agent import ValidationAgent
from agents.recovery_agent import RecoveryAgent

from models.schemas import Vehicle
from services.gemini_service import GeminiService


# Shared information between agents
class WasteSystemState(TypedDict):

    sensor_readings: dict
    requests: list
    prioritized_requests: list
    assignments: list
    routes: dict
    validation_result: bool
    recovered_assignments: list
    failed_tasks: list
    failed_task_reasons: dict
    final_assignments: list
    final_routes: dict
    final_validation_result: bool
    failed_vehicle_id: str
    operator_explanation: str


# Create agent objects
monitoring_agent = MonitoringAgent("data/bins.csv")
decision_agent = DecisionAgent()
vehicle_agent = VehicleCoordinationAgent("data/vehicles.csv")
validation_agent = ValidationAgent()
recovery_agent = RecoveryAgent()
gemini_service = GeminiService()


# Load vehicle information for validation
def load_vehicles():

    data = pd.read_csv("data/vehicles.csv")
    vehicles = []

    for _, row in data.iterrows():

        vehicle = Vehicle(
            vehicle_id=str(row["vehicle_id"]),
            capacity=float(row["capacity"]),
            current_location=str(row["current_location"]),
            available=str(row["available"]).lower() == "true"
        )

        vehicles.append(vehicle)

    return vehicles


# Node 1: Monitoring Agent
def monitoring_node(state):

    requests = monitoring_agent.monitor_bins(
        state["sensor_readings"]
    )

    return {"requests": requests}


# Node 2: Decision Agent
def decision_node(state):

    prioritized = decision_agent.prioritize_requests(
        state["requests"]
    )

    return {"prioritized_requests": prioritized}


# Node 3: Vehicle Coordination Agent
def vehicle_node(state):

    assignments = vehicle_agent.allocate_vehicles(
        state["prioritized_requests"]
    )

    return {"assignments": assignments}


# Node 4: Initial Route Planner
def route_node(state):

    routes = vehicle_agent.plan_routes(
        state["assignments"]
    )

    return {"routes": routes}


# Node 5: Initial Validation Agent
def validation_node(state):

    result = validation_agent.validate_assignments(
        state["requests"],
        state["assignments"],
        load_vehicles()
    )

    return {"validation_result": result}


# Node 6: Failure Simulation and Recovery Agent
def recovery_node(state):

    print("\n--- VEHICLE FAILURE SIMULATION ---")

    failed_vehicle_id = state["failed_vehicle_id"]

    pending_assignments = [
        assignment
        for assignment in state["assignments"]
        if assignment.vehicle_id == failed_vehicle_id
    ]

    recovered, failed, failed_reasons = (
        recovery_agent.recover_tasks(
            failed_vehicle_id,
            pending_assignments,
            vehicle_agent.vehicle_agents
        )
    )

    unaffected_assignments = [
        assignment
        for assignment in state["assignments"]
        if assignment.vehicle_id != failed_vehicle_id
    ]

    final_assignments = unaffected_assignments + recovered

    return {
        "recovered_assignments": recovered,
        "failed_tasks": failed,
        "failed_task_reasons": failed_reasons,
        "final_assignments": final_assignments
    }

# Node 7: Updated Route Planner
def final_route_node(state):

    print("\n--- UPDATED ROUTES AFTER RECOVERY ---")

    routes = vehicle_agent.plan_routes(
        state["final_assignments"]
    )

    return {"final_routes": routes}


# Node 8: Final Validation Agent
def final_validation_node(state):

    print("\n--- FINAL SYSTEM VALIDATION ---")

    result = validation_agent.validate_assignments(
        state["requests"],
        state["final_assignments"],
        load_vehicles()
    )

    # Check the actual failed vehicle, not a hardcoded vehicle ID
    failed_vehicle_id = state["failed_vehicle_id"]

    failed_vehicle_tasks = [
        assignment
        for assignment in state["final_assignments"]
        if assignment.vehicle_id == failed_vehicle_id
    ]

    if failed_vehicle_tasks:
        print("Validation failed: Failed vehicle still has tasks.")
        result = False

    if state["failed_tasks"]:
        print("Validation failed: Some tasks remain unassigned.")
        result = False

    if result:
        print("Final system validation successful.")

    return {"final_validation_result": result}


# Node 9: Gemini AI Explanation Agent
def gemini_explanation_node(state):

    print("\n--- GEMINI AI EXPLANATION AGENT ---")

    # Prepare actual workflow results for Gemini
    priority_summary = [
        f"{r.bin_id}: {r.waste_level}% full, Priority: {r.priority}"
        for r in state["prioritized_requests"]
    ]

    initial_assignments = [
        f"{a.bin_id} - {a.location} -> {a.vehicle_id} ({a.waste_kg} kg)"
        for a in state["assignments"]
    ]

    final_assignments = [
        f"{a.bin_id} - {a.location} -> {a.vehicle_id} ({a.waste_kg} kg)"
        for a in state["final_assignments"]
    ]

    recovered_assignments = [
        f"{a.bin_id} - {a.location} -> {a.vehicle_id} ({a.waste_kg} kg)"
        for a in state["recovered_assignments"]
    ]

    system_results = f"""
INTELLIGENT WASTE MANAGEMENT SYSTEM RESULTS

COLLECTION PRIORITIES:
{priority_summary}

INITIAL VEHICLE ASSIGNMENTS:
{initial_assignments}

INITIAL ROUTES:
{state["routes"]}

FAILED VEHICLE:
{state["failed_vehicle_id"]}

RECOVERED ASSIGNMENTS:
{recovered_assignments}

UNASSIGNED TASKS:
{state["failed_tasks"]}

RECOVERY FAILURE REASONS:
{state["failed_task_reasons"]}

FINAL VEHICLE ASSIGNMENTS:
{final_assignments}

UPDATED ROUTES:
{state["final_routes"]}

INITIAL VALIDATION:
{state["validation_result"]}

FINAL VALIDATION:
{state["final_validation_result"]}
"""

    explanation = gemini_service.generate_explanation(
        system_results
    )

    print("\n--- AI OPERATOR EXPLANATION ---")
    print(explanation)

    return {"operator_explanation": explanation}


# Create LangGraph workflow
workflow = StateGraph(WasteSystemState)

workflow.add_node("monitoring", monitoring_node)
workflow.add_node("decision", decision_node)
workflow.add_node("vehicle", vehicle_node)
workflow.add_node("route", route_node)
workflow.add_node("validation", validation_node)
workflow.add_node("recovery", recovery_node)
workflow.add_node("final_route", final_route_node)
workflow.add_node("final_validation", final_validation_node)
workflow.add_node("gemini_explanation", gemini_explanation_node)


# Define execution order
workflow.add_edge(START, "monitoring")
workflow.add_edge("monitoring", "decision")
workflow.add_edge("decision", "vehicle")
workflow.add_edge("vehicle", "route")
workflow.add_edge("route", "validation")
workflow.add_edge("validation", "recovery")
workflow.add_edge("recovery", "final_route")
workflow.add_edge("final_route", "final_validation")
workflow.add_edge("final_validation", "gemini_explanation")
workflow.add_edge("gemini_explanation", END)


# Compile workflow
waste_app = workflow.compile()


# Run the complete system
def run_waste_system(
    failed_vehicle_id="V001",
    sensor_readings=None
):

    print("\n--------------------------------")
    print(" INTELLIGENT WASTE MANAGEMENT ")
    print("--------------------------------")

    print("Selected failed vehicle:", failed_vehicle_id)

    initial_state = {
        "sensor_readings": sensor_readings or {},
        "requests": [],
        "prioritized_requests": [],
        "assignments": [],
        "routes": {},
        "validation_result": False,
        "recovered_assignments": [],
        "failed_tasks": [],
        "failed_task_reasons": {},
        "final_assignments": [],
        "final_routes": {},
        "final_validation_result": False,
        "failed_vehicle_id": failed_vehicle_id,
        "operator_explanation": ""
    }

    result = waste_app.invoke(initial_state)

    print("\n--- WORKFLOW COMPLETED ---")

    print(
        "Initial validation:",
        result["validation_result"]
    )

    print(
        "Final validation:",
        result["final_validation_result"]
    )

    return result
