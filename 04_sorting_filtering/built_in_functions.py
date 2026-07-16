"""
Built-in Functions

Topics Covered:
- len()
- sum()
- max()
- min()
- any()
- all()
- map()
- Average Calculation
"""

# ---------------------------------------
# Fleet Data
# ---------------------------------------

fleet = [
    {"model": "BMW iX", "speed": 90, "battery": 82},
    {"model": "Mercedes EQS", "speed": 132, "battery": 76},
    {"model": "Volvo XC90", "speed": 58, "battery": 18},
    {"model": "Jaguar I-PACE", "speed": 110, "battery": 48},
    {"model": "BMW i4", "speed": 128, "battery": 14}
]

# ---------------------------------------
# Fleet Summary
# ---------------------------------------

print("Fleet Summary")
print("-------------")

print(f"Total Vehicles : {len(fleet)}")

print()

# ---------------------------------------
# Total Battery
# ---------------------------------------

total_battery = sum(
    vehicle["battery"] for vehicle in fleet
)

print(f"Total Battery Level : {total_battery}%")

print()

# ---------------------------------------
# Average Battery
# ---------------------------------------

average_battery = total_battery / len(fleet)

print(f"Average Battery : {average_battery:.2f}%")

print()

# ---------------------------------------
# Highest Speed
# ---------------------------------------

highest_speed = max(
    vehicle["speed"] for vehicle in fleet
)

print(f"Highest Speed : {highest_speed} km/h")

print()

# ---------------------------------------
# Lowest Battery
# ---------------------------------------

lowest_battery = min(
    vehicle["battery"] for vehicle in fleet
)

print(f"Lowest Battery : {lowest_battery}%")

print()

# ---------------------------------------
# Any Critical Battery?
# ---------------------------------------

critical_battery = any(
    vehicle["battery"] < 20
    for vehicle in fleet
)

print(f"Any Critical Battery? : {critical_battery}")

print()

# ---------------------------------------
# All Vehicles Healthy?
# ---------------------------------------

healthy_fleet = all(
    vehicle["battery"] >= 20
    for vehicle in fleet
)

print(f"All Vehicles Healthy? : {healthy_fleet}")

print()

# ---------------------------------------
# Highest Battery Vehicle
# ---------------------------------------

highest_battery_vehicle = max(
    fleet,
    key=lambda vehicle: vehicle["battery"]
)

print("Highest Battery Vehicle")
print("-----------------------")

print(
    f"{highest_battery_vehicle['model']:<15} "
    f"{highest_battery_vehicle['battery']}%"
)

print()

# ---------------------------------------
# Lambda with map()
# ---------------------------------------

battery_levels = list(
    map(lambda vehicle: vehicle["battery"], fleet)
)

print("Battery Levels")
print("--------------")

print(battery_levels)