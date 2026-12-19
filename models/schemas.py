
from pydantic import BaseModel, Field
from typing import Literal


class WasteBin(BaseModel):
    bin_id: str = Field(min_length=1)
    location: str = Field(min_length=1)
    waste_level: float = Field(ge=0, le=100)
    waste_kg: float = Field(gt=0)


class CollectionRequest(BaseModel):
    bin_id: str
    location: str
    waste_level: float
    waste_kg: float
    priority: Literal["Urgent", "High", "Medium", "Low"]


class Vehicle(BaseModel):
    vehicle_id: str
    capacity: float = Field(gt=0)
    current_location: str
    available: bool


class VehicleAssignment(BaseModel):
    bin_id: str
    vehicle_id: str
    location: str
    waste_kg: float
    priority: Literal["Urgent", "High", "Medium", "Low"]
