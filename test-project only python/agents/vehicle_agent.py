import pandas as pd

# 1. Read available vehicles.
# 2. Check whether a vehicle has enough capacity.
# 3. Select a suitable vehicle.
# 4. Plan a collection route.

class VehicleAgent:

    def __init__(self, file_path):
        self.vehicles = pd.read_csv(file_path)

    def allocate_vehicles(self, prioritized_bins):

        assignments = []

        # Track the remaining capacity of each vehicle
        remaining_capacity = {
            row["vehicle_id"]: row["capacity"]
            for _, row in self.vehicles.iterrows()
        }

        for bin_data in prioritized_bins:

            suitable_vehicles = []

            for _, vehicle in self.vehicles.iterrows():

                vehicle_id = vehicle["vehicle_id"]

                if (
                    remaining_capacity[vehicle_id]
                    >= bin_data["waste_kg"]
                ):
                    suitable_vehicles.append(vehicle)

            if not suitable_vehicles:
                print("No suitable vehicle for", bin_data["bin_id"])
                continue

            # Select the vehicle with the smallest remaining capacity
            selected_vehicle = min(
                suitable_vehicles,
                key=lambda v: remaining_capacity[v["vehicle_id"]]
            )

            vehicle_id = selected_vehicle["vehicle_id"]

            assignment = {
                "bin_id": bin_data["bin_id"],
                "location": bin_data["location"],
                "priority": bin_data["priority"],
                "waste_kg": bin_data["waste_kg"],
                "vehicle_id": vehicle_id
            }

            assignments.append(assignment)

            # Reduce the vehicle's remaining capacity
            remaining_capacity[vehicle_id] -= bin_data["waste_kg"]

        return assignments

    def plan_route(self, assignments):

        routes = {}

        for assignment in assignments:

            vehicle_id = assignment["vehicle_id"]

            if vehicle_id not in routes:
                routes[vehicle_id] = []

            routes[vehicle_id].append(assignment["location"])

        return routes