
from agents.monitoring_agent import MonitoringAgent

monitoring_agent = MonitoringAgent("data/bins.csv")

requests = monitoring_agent.monitor_bins()

print("\n--- GENERATED COLLECTION REQUESTS ---")

for request in requests:
    print(request)
