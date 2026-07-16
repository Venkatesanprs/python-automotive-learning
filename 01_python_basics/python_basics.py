"""
Python Basics

Topics Covered:
- Variables
- Data Types
- Lists
- For Loops
- If / Else
- Formatted Output
"""

# Vehicle information

vehicle_model = "BMW iX"
vehicle_speed = 120
battery_level = 82
is_ev = True

print("Vehicle Information")
print("--------------------")
print(f"Model        : {vehicle_model}")
print(f"Speed        : {vehicle_speed} km/h")
print(f"Battery      : {battery_level}%")
print(f"Electric     : {is_ev}")

print()

# List Example

vehicles = [
    "BMW iX",
    "Mercedes EQS",
    "Volvo XC90"
]

print("Vehicle List")
print("------------")

for vehicle in vehicles:
    print(vehicle)

print()

# Decision Making

print("Speed Check")
print("-----------")

if vehicle_speed > 100:
    print("Status : Overspeed")
else:
    print("Status : Safe Speed")