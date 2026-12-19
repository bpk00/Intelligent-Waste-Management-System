# Receives collection requests from the Monitoring Agent and makes decisions based on waste levels.
class DecisionAgent:

    def prioritize_bins(self, collection_requests):

        prioritized_bins = []

        for bin_data in collection_requests:

            waste_level = bin_data["waste_level"]

            if waste_level >= 90:
                priority = "Urgent"

            elif waste_level >= 80:
                priority = "High"

            elif waste_level >= 60:
                priority = "Medium"

            else:
                priority = "Low"

            bin_data["priority"] = priority

            prioritized_bins.append(bin_data)

        # Sort bins by priority
        priority_order = {
            "Urgent": 1,
            "High": 2,
            "Medium": 3,
            "Low": 4
        }

        prioritized_bins.sort(
            key=lambda x: priority_order[x["priority"]]
        )

        return prioritized_bins