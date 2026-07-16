"""
Sorting and Filtering

Topics Covered:
- Sorting Lists of Dictionaries
- Lambda Functions
- Filtering Data
"""

# ---------------------------------------
# Fleet Data
# ---------------------------------------

fleet = [
    {"model": "BMW iX", "speed": 90, "battery": 82, "temperature": 88},
    {"model": "Mercedes EQS", "speed": 132, "battery": 76, "temperature": 97},
    {"model": "Volvo XC90", "speed": 58, "battery": 18, "temperature": 84},
    {"model": "Jaguar I-PACE", "speed": 110, "battery": 48, "temperature": 92},
    {"model": "BMW i4", "speed": 128, "battery": 14, "temperature": 101}
]

# ---------------------------------------
# Sort by Battery (Highest First)
# ---------------------------------------

print("Vehicles Sorted by Battery")
print("--------------------------")

sorted_fleet = sorted(
    fleet,
    key=lambda vehicle: vehicle["battery"],
    reverse=True
)

for vehicle in sorted_fleet:
    print(f"{vehicle['model']:<15} {vehicle['battery']}%")

print()

# ---------------------------------------
# Filter Critical Battery Vehicles
# ---------------------------------------

print("Critical Battery Vehicles")
print("-------------------------")

critical_vehicles = list(
    filter(
        lambda vehicle: vehicle["battery"] < 20,
        fleet
    )
)

for vehicle in critical_vehicles:
    print(f"{vehicle['model']:<15} {vehicle['battery']}%")

print("High Temperature Vehicles")
print("-------------------------")

high_temperature_vehicles = list( 
    filter(
        lambda vehicle: vehicle["temperature"] >95,
        fleet
    )
)

for vehicle in high_temperature_vehicles:
    print(f"{vehicle['model']:<15} {vehicle['temperature']}°C")