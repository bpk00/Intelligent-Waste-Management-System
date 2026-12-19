
import pandas as pd

from models.schemas import Vehicle, CollectionRequest
from agents.vehicle_bid_agent import VehicleBidAgent


# Load vehicle data
data = pd.read_csv("data/vehicles.csv")

vehicle_agents = []

for _, row in data.iterrows():

    vehicle = Vehicle(
        vehicle_id=str(row["vehicle_id"]),
        capacity=float(row["capacity"]),
        current_location=str(row["current_location"]),
        available=str(row["available"]).lower() == "true"
    )

    agent = VehicleBidAgent(vehicle)
    vehicle_agents.append(agent)


# Create a collection task
request = CollectionRequest(
    bin_id="B001",
    location="Town Hall",
    waste_level=95,
    waste_kg=95,
    priority="Urgent"
)


print("\n--- VEHICLE BIDDING TEST ---")

bids = []

for agent in vehicle_agents:

    bid = agent.submit_bid(request)

    if bid:
        bids.append(bid)

        print(
            bid["vehicle_id"],
            "submitted bid:",
            bid["bid_score"]
        )

    else:
        print(
            agent.vehicle.vehicle_id,
            "cannot handle this task"
        )


# Select the winning bid
if bids:

    winner = min(
        bids,
        key=lambda bid: bid["bid_score"]
    )

    print("\n--- WINNING BID ---")
    print("Selected vehicle:", winner["vehicle_id"])

else:
    print("No vehicle submitted a bid.")
