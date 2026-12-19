
from agents.monitoring_agent import MonitoringAgent
from agents.decision_agent import DecisionAgent

# Agent 1: Monitor waste bins
monitoring_agent = MonitoringAgent("data/bins.csv")
requests = monitoring_agent.monitor_bins()

# Agent 2: Prioritize collection requests
decision_agent = DecisionAgent()
prioritized_requests = decision_agent.prioritize_requests(requests)

print("\n--- FINAL PRIORITY ORDER ---")

for request in prioritized_requests:
    print(
        request.bin_id,
        request.location,
        request.waste_level,
        request.priority
    )
