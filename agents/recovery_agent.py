
from models.schemas import VehicleAssignment


class RecoveryAgent:

    def recover_tasks(
        self,
        failed_vehicle_id,
        pending_assignments,
        vehicle_agents
    ):

        print("\n--- RECOVERY AGENT ---")
        print("Vehicle failure detected:", failed_vehicle_id)

        recovered_assignments = []
        failed_tasks = []
        failed_task_reasons = {}

        affected_tasks = [
            assignment
            for assignment in pending_assignments
            if assignment.vehicle_id == failed_vehicle_id
        ]

        for agent in vehicle_agents:
            if agent.vehicle.vehicle_id == failed_vehicle_id:
                agent.vehicle.available = False

        print("Affected tasks:", len(affected_tasks))

        for task in affected_tasks:

            print("\nRecovery required for:", task.bin_id)

            bids = []

            for agent in vehicle_agents:

                if agent.vehicle.vehicle_id == failed_vehicle_id:
                    continue

                if not agent.vehicle.available:
                    continue

                bid = agent.submit_bid(task)

                if bid:
                    bids.append(bid)

            if not bids:

                available_vehicles = [
                    agent for agent in vehicle_agents
                    if agent.vehicle.available
                    and agent.vehicle.vehicle_id != failed_vehicle_id
                ]

                if not available_vehicles:
                    reason = "No available vehicles for recovery."
                else:
                    reason = "Insufficient remaining vehicle capacity."

                print("Recovery failed:", reason)

                failed_tasks.append(task.bin_id)
                failed_task_reasons[task.bin_id] = reason
                continue

            winner = min(
                bids,
                key=lambda bid: bid["bid_score"]
            )

            selected_agent = next(
                agent for agent in vehicle_agents
                if agent.vehicle.vehicle_id == winner["vehicle_id"]
            )

            selected_agent.accept_task(task)

            new_assignment = VehicleAssignment(
                bin_id=task.bin_id,
                vehicle_id=winner["vehicle_id"],
                location=task.location,
                waste_kg=task.waste_kg,
                priority=task.priority
            )

            recovered_assignments.append(new_assignment)

            print(
                task.bin_id,
                "reassigned to",
                winner["vehicle_id"]
            )

        print("\n--- RECOVERY SUMMARY ---")
        print("Recovered tasks:", len(recovered_assignments))
        print("Unassigned tasks:", failed_tasks)

        return (
            recovered_assignments,
            failed_tasks,
            failed_task_reasons
        )
