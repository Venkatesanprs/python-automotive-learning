"""
Dictionaries

Topics Covered:
- Creating Dictionaries
- Accessing Values
- Updating Values
- Adding New Keys
- Looping Through Dictionaries
"""

# ---------------------------------------
# Vehicle Dictionary
# ---------------------------------------

vehicle = {
    "model": "BMW iX",
    "speed": 120,
    "battery": 82,
    "temperature": 97
}

print("Vehicle Information")
print("-------------------")

print(f"Model        : {vehicle['model']}")
print(f"Speed        : {vehicle['speed']} km/h")
print(f"Battery      : {vehicle['battery']}%")
print(f"Temperature  : {vehicle['temperature']}°C")

print()

# ---------------------------------------
# Updating Dictionary Values
# ---------------------------------------

vehicle["speed"] = 125

print("Updated Speed")
print("-------------")

print(f"Speed : {vehicle['speed']} km/h")

print()

# ---------------------------------------
# Adding a New Key
# ---------------------------------------

vehicle["location"] = "Munich Test Track"

print("New Key Added")
print("-------------")

print(f"Location : {vehicle['location']}")

print()

# ---------------------------------------
# Looping Through Dictionary
# ---------------------------------------

print("Vehicle Details")
print("---------------")

for key, value in vehicle.items():
    print(f"{key:<12} : {value}")