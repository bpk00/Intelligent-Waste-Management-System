
from workflows.waste_workflow import (
    run_waste_system,
    vehicle_agent
)

from agents.recovery_agent import RecoveryAgent


# Step 1: Run normal waste management workflow
result = run_waste_system()

assignments = result["assignments"]


# Step 2: Simulate V001 failure
failed_vehicle_id = "V001"

pending_assignments = [
    assignment
    for assignment in assignments
    if assignment.vehicle_id == failed_vehicle_id
]


# Step 3: Start recovery using actual vehicle capacities
recovery_agent = RecoveryAgent()

recovered, failed = recovery_agent.recover_tasks(
    failed_vehicle_id,
    pending_assignments,
    vehicle_agent.vehicle_agents
)


# Step 4: Display final results
print("\n--- FINAL RECOVERY RESULTS ---")

for assignment in recovered:
    print(
        assignment.bin_id,
        "->",
        assignment.vehicle_id
    )

print("Unassigned tasks:", failed)
