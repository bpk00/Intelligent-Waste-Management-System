# 1. Observe waste-bin information from bins.csv.
# 2. Identify bins that need collection.
# 3. Validate the bin information using Pydantic.
# 4. Send collection requests to the Decision Agent.


import pandas as pd

from models.schemas import WasteBin, CollectionRequest


class MonitoringAgent:

    def __init__(self, file_path):
        self.file_path = file_path

    def monitor_bins(self, sensor_readings=None):

        print("\n--- MONITORING AGENT ---")

        # Read original bin information
        data = pd.read_csv(self.file_path)

        collection_requests = []

        # Apply updated simulated sensor readings
        if sensor_readings:
            for index, row in data.iterrows():

                bin_id = str(row["bin_id"])

                if bin_id in sensor_readings:
                    new_level = float(sensor_readings[bin_id])

                    data.at[index, "waste_level"] = new_level

                    # Follow the existing dataset's kg simulation
                    data.at[index, "waste_kg"] = new_level

        # Observe and validate each bin
        for _, row in data.iterrows():

            bin_data = WasteBin(
                bin_id=str(row["bin_id"]),
                location=str(row["location"]),
                waste_level=float(row["waste_level"]),
                waste_kg=float(row["waste_kg"])
            )

            # Identify bins requiring collection
            if bin_data.waste_level >= 60:

                request = CollectionRequest(
                    bin_id=bin_data.bin_id,
                    location=bin_data.location,
                    waste_level=bin_data.waste_level,
                    waste_kg=bin_data.waste_kg,
                    priority="Medium"
                )

                collection_requests.append(request)

        print("Bins observed:", len(data))
        print("Collection requests:", len(collection_requests))

        return collection_requests