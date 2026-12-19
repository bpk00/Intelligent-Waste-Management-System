
from workflows.waste_workflow import run_waste_system

# Select the vehicle to simulate failure
# result = run_waste_system("V001")
result = run_waste_system("V002")

print("\n--- FINAL SYSTEM SUMMARY ---")

print("Collection requests:", len(result["requests"]))
print("Prioritized tasks:", len(result["prioritized_requests"]))
print("Initial assignments:", len(result["assignments"]))
print("Recovered tasks:", len(result["recovered_assignments"]))
print("Final assignments:", len(result["final_assignments"]))
print("Vehicles used after recovery:", len(result["final_routes"]))

print("Unassigned tasks:", result["failed_tasks"])
print("Final validation:", result["final_validation_result"])

print("\n--- GEMINI EXPLANATION RESULT ---")
print(result["operator_explanation"])