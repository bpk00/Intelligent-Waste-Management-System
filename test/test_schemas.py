
from models.schemas import WasteBin

bin_data = WasteBin(
    bin_id="B001",
    location="Town Hall",
    waste_level=95,
    waste_kg=95
)

print(bin_data)
print("Data validation successful!")
