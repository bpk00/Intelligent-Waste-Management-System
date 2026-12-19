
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
        self.backup_vehicle_ids = ["V004"]

    def allocate_vehicles(self, requests):

        print("\n--- VEHICLE COORDINATION AGENT ---")

        data = pd.read_csv(self.file_path)

        # Create and retain all vehicle agents
        self.vehicle_agents = []

        for _, row in data.iterrows():

            vehicle = Vehicle(
                vehicle_id=str(row["vehicle_id"]),
                capacity=float(row["capacity"]),
                current_location=str(row["current_location"]),
                available=str(row["available"]).lower() == "true"
            )

            self.vehicle_agents.append(
                VehicleBidAgent(vehicle)
            )

        # Exclude backup vehicles from normal allocation
        normal_vehicle_agents = [
            agent for agent in self.vehicle_agents
            if agent.vehicle.available
            and agent.vehicle.vehicle_id not in self.backup_vehicle_ids
        ]

        print(
            "Normal vehicles:",
            [a.vehicle.vehicle_id for a in normal_vehicle_agents]
        )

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

        selected_agents = {}
        successful_bids = {}

        # Backtracking negotiation process
        def negotiate(index):

            if index == len(tasks):
                return True

            request = tasks[index]
            bids = []

            # Collect bids from normal vehicles
            for agent in normal_vehicle_agents:

                bid = agent.submit_bid(request)

                if bid:
                    bids.append(bid)

            if not bids:
                return False

            # Select the best-fit bid first
            bids.sort(
                key=lambda bid: bid["bid_score"]
            )

            # Try each suitable vehicle
            for bid in bids:

                vehicle_id = bid["vehicle_id"]

                winning_agent = next(
                    agent for agent in normal_vehicle_agents
                    if agent.vehicle.vehicle_id == vehicle_id
                )

                # Temporarily award the task
                winning_agent.accept_task(request)

                selected_agents[index] = winning_agent
                successful_bids[index] = bids

                if negotiate(index + 1):
                    return True

                # Restore capacity if allocation fails
                winning_agent.remaining_capacity += request.waste_kg

                del selected_agents[index]
                del successful_bids[index]

            return False

        success = negotiate(0)

        if not success:
            print("Unable to allocate all tasks.")
            print("Additional vehicles or capacity are required.")
            return []

        assignments = []

        # Display successful negotiation results
        for index, request in enumerate(tasks):

            print("\nTask announced:", request.bin_id)

            for bid in successful_bids[index]:

                print(
                    bid["vehicle_id"],
                    "submitted bid:",
                    bid["bid_score"]
                )

            winner = selected_agents[index]

            print(
                "TASK AWARDED TO:",
                winner.vehicle.vehicle_id
            )

            assignment = VehicleAssignment(
                bin_id=request.bin_id,
                vehicle_id=winner.vehicle.vehicle_id,
                location=request.location,
                waste_kg=request.waste_kg,
                priority=request.priority
            )

            assignments.append(assignment)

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
