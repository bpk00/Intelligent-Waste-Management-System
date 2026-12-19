
from agents.monitoring_agent import MonitoringAgent
from agents.decision_agent import DecisionAgent
from agents.vehicle_agent import VehicleCoordinationAgent

# Agent 1: Monitor bins
monitor = MonitoringAgent("data/bins.csv")
requests = monitor.monitor_bins()

# Agent 2: Prioritize requests
decision = DecisionAgent()
prioritized_requests = decision.prioritize_requests(requests)

# Agent 3: Allocate vehicles
vehicle_agent = VehicleCoordinationAgent("data/vehicles.csv")

assignments = vehicle_agent.allocate_vehicles(
    prioritized_requests
)

# Generate collection routes
routes = vehicle_agent.plan_routes(assignments)

