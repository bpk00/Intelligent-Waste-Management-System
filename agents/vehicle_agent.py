
# Vehicle Coordination Agent
# 1. Check available vehicles.
# 2. Check remaining vehicle capacity.
# 3. Collect bids from suitable vehicles.
# 4. Coordinate assignments without exceeding capacity.
# 5. Generate optimised collection routes.

import pandas as pd

from models.schemas import Vehicle, VehicleAssignment
from agents.vehicle_bid_agent import VehicleBidAgent


class VehicleCoordinationAgent:

    def __init__(self, file_path):
        self.file_path = file_path
        self.vehicle_agents = []
        self.backup_vehicle_ids = ["V004", "V006"]


    def allocate_vehicles(self, requests):

        print("\n--- VEHICLE COORDINATION AGENT ---")

        data = pd.read_csv(self.file_path)

        # Create vehicle agents
        self.vehicle_agents = []

        for _, row in data.iterrows():

            vehicle = Vehicle(
                vehicle_id=str(row["vehicle_id"]),
                capacity=float(row["capacity"]),
                current_location=str(row["current_location"]),
                available=str(row["available"]).lower() == "true"
            )

            self.vehicle_agents.append(VehicleBidAgent(vehicle))

        # Separate normal and backup vehicles
        normal_agents = [
            agent for agent in self.vehicle_agents
            if agent.vehicle.available
            and agent.vehicle.vehicle_id not in self.backup_vehicle_ids
        ]

        backup_agents = [
            agent for agent in self.vehicle_agents
            if agent.vehicle.available
            and agent.vehicle.vehicle_id in self.backup_vehicle_ids
        ]

        print("Normal vehicles:", [
            a.vehicle.vehicle_id for a in normal_agents
        ])

        print("Backup vehicles:", [
            a.vehicle.vehicle_id for a in backup_agents
        ])

        priority_order = {
            "Urgent": 1,
            "High": 2,
            "Medium": 3,
            "Low": 4
        }

        # Prioritize urgent and heavier tasks
        tasks = sorted(
            requests,
            key=lambda request: (
                priority_order[request.priority],
                -request.waste_level
            )
        )

        assignments = []

        # Allocate each task
        for request in tasks:

            print("\nTask announced:", request.bin_id)

            # First request bids from normal vehicles
            bids = []

            for agent in normal_agents:

                bid = agent.submit_bid(request)

                if bid:
                    bids.append((agent, bid))

            # Activate backup vehicles if normal vehicles cannot handle it
            if not bids:

                print("Normal vehicles cannot handle this task.")
                print("Activating backup vehicles...")

                for agent in backup_agents:

                    bid = agent.submit_bid(request)

                    if bid:
                        bids.append((agent, bid))

            # No suitable vehicle available
            if not bids:

                print("TASK NOT ASSIGNED:", request.bin_id)
                print("Reason: Insufficient available vehicle capacity.")
                continue

            # Select best-fit vehicle
            bids.sort(key=lambda item: item[1]["bid_score"])

            winner, winning_bid = bids[0]

            winner.accept_task(request)

            assignment = VehicleAssignment(
                bin_id=request.bin_id,
                vehicle_id=winner.vehicle.vehicle_id,
                location=request.location,
                waste_kg=request.waste_kg,
                priority=request.priority
            )

            assignments.append(assignment)

            print("TASK AWARDED TO:", winner.vehicle.vehicle_id)

        print("\n--- ALLOCATION SUMMARY ---")
        print("Total requests:", len(tasks))
        print("Assigned tasks:", len(assignments))
        print("Unassigned tasks:", len(tasks) - len(assignments))

        return assignments

    
    # Route Planning using Nearest Neighbour Algorithm
    def plan_routes(self, assignments):

        print("\n--- OPTIMISED COLLECTION ROUTES ---")

        # Load simulated distance data
        distance_data = pd.read_csv(
            "data/distances.csv",
            index_col="location"
        )

        routes = {}

        # Group collection tasks by vehicle
        vehicle_tasks = {}

        for assignment in assignments:

            if assignment.vehicle_id not in vehicle_tasks:
                vehicle_tasks[assignment.vehicle_id] = []

            vehicle_tasks[assignment.vehicle_id].append(
                assignment.location
            )

        # Optimise each vehicle's route
        for vehicle_id, locations in vehicle_tasks.items():

            # Find the vehicle agent
            vehicle_agent = next(
                agent for agent in self.vehicle_agents
                if agent.vehicle.vehicle_id == vehicle_id
            )

            current_location = vehicle_agent.vehicle.current_location

            unvisited = locations.copy()
            route = []
            total_distance = 0

            # Nearest Neighbour Algorithm
            while unvisited:

                nearest_location = min(
                    unvisited,
                    key=lambda location: distance_data.loc[
                        current_location, location
                    ]
                )

                distance = distance_data.loc[
                    current_location, nearest_location
                ]

                total_distance += distance

                route.append(nearest_location)

                unvisited.remove(nearest_location)

                current_location = nearest_location

            routes[vehicle_id] = route

            print("\nVehicle:", vehicle_id)
            print("Starting location:", vehicle_agent.vehicle.current_location)
            print("Route:", " -> ".join(route))
            print("Total distance:", total_distance, "km")

        return routes
