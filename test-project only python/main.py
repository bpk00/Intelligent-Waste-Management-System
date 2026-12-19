from agents.monitoring_agent import MonitoringAgent
from agents.decision_agent import DecisionAgent
from agents.vehicle_agent import VehicleAgent


# Create agents
monitoring_agent = MonitoringAgent("data/bins.csv")
decision_agent = DecisionAgent()
vehicle_agent = VehicleAgent("data/vehicles.csv")


# Agent 1: Monitor waste bins
requests = monitoring_agent.monitor_bins()

print("\n--- MONITORING AGENT ---")
print("Collection requests:", len(requests))


# Agent 2: Prioritize collection requests
prioritized = decision_agent.prioritize_bins(requests)

print("\n--- DECISION AGENT ---")

for item in prioritized:
    print(item["bin_id"], "-", item["priority"])


# Agent 3: Allocate vehicles
assignments = vehicle_agent.allocate_vehicles(prioritized)

print("\n--- VEHICLE AGENT ---")

for item in assignments:
    print(
        item["bin_id"],
        "->",
        item["vehicle_id"]
    )


# Plan collection route
routes = vehicle_agent.plan_route(assignments)

print("\n--- COLLECTION ROUTES ---")

for vehicle_id, route in routes.items():

    print(vehicle_id, ":", " -> ".join(route))