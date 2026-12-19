
class VehicleBidAgent:

    def __init__(self, vehicle):
        self.vehicle = vehicle
        self.remaining_capacity = vehicle.capacity

    def submit_bid(self, request):

        # Check whether the vehicle can handle the task
        if not self.vehicle.available:
            return None

        if self.remaining_capacity < request.waste_kg:
            return None

        # Calculate a suitability score
        capacity_after_assignment = (
            self.remaining_capacity - request.waste_kg
        )

        # Prefer vehicles with less unused capacity after assignment
        bid_score = capacity_after_assignment

        return {
            "vehicle_id": self.vehicle.vehicle_id,
            "bid_score": bid_score,
            "request_id": request.bin_id
        }

    def accept_task(self, request):

        self.remaining_capacity -= request.waste_kg

        return True
