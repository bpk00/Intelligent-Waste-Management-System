# 1. Receive collection requests.
# 2. Evaluate the urgency of each request.
# 3. Assign a priority.
# 4. Rank requests so urgent bins are handled first.


class DecisionAgent:

    def prioritize_requests(self, requests):

        print("\n--- DECISION AGENT ---")

        prioritized_requests = []

        for request in requests:

            # Reason about the waste level
            if request.waste_level >= 90:
                priority = "Urgent"

            elif request.waste_level >= 80:
                priority = "High"

            elif request.waste_level >= 60:
                priority = "Medium"

            else:
                priority = "Low"

            # Update the request with the selected priority
            updated_request = request.model_copy(
                update={"priority": priority}
            )

            prioritized_requests.append(updated_request)

            print(
                updated_request.bin_id,
                "-",
                updated_request.priority
            )

        # Rank requests by priority
        priority_order = {
            "Urgent": 1,
            "High": 2,
            "Medium": 3,
            "Low": 4
        }

        prioritized_requests.sort(
            key=lambda request: priority_order[request.priority]
        )

        return prioritized_requests
