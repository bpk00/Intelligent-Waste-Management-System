import pandas as pd

# 1. Reads waste-bin information from bins.csv.
# 2. Checks each bin's waste level.
# 3. Identifies bins with at least 60% waste.
# 4. Sends collection requests to the next agent.

class MonitoringAgent:

    def __init__(self, file_path):
        self.bins = pd.read_csv(file_path)

    def monitor_bins(self):
        collection_requests = []

        for _, bin_data in self.bins.iterrows():

            if bin_data["waste_level"] >= 60:

                request = {
                    "bin_id": bin_data["bin_id"],
                    "location": bin_data["location"],
                    "waste_level": bin_data["waste_level"],
                    "waste_kg": bin_data["waste_kg"]
                }

                collection_requests.append(request)

        return collection_requests