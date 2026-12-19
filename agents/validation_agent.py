class ValidationAgent:

    def validate_assignments(self, requests, assignments, vehicles):

        print("\n--- VALIDATION AGENT ---")

        errors = []

        # Check whether every request is assigned
        if len(requests) != len(assignments):
            errors.append("Not all requests are assigned.")

        # Check duplicate assignments
        assigned_bins = [a.bin_id for a in assignments]

        if len(assigned_bins) != len(set(assigned_bins)):
            errors.append("Duplicate task assignments found.")

        # Check vehicle capacities
        for vehicle in vehicles:

            used_capacity = sum(
                a.waste_kg
                for a in assignments
                if a.vehicle_id == vehicle.vehicle_id
            )

            if used_capacity > vehicle.capacity:
                errors.append(
                    f"{vehicle.vehicle_id} exceeds capacity."
                )

        if errors:
            print("Validation failed.")

            for error in errors:
                print(error)

            return False

        print("All assignments are valid.")
        return True