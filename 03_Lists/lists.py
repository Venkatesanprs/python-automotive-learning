"""
Lists

Topics Covered:
- Creating Lists
- Accessing Elements
- Updating Elements
- append()
- len()
"""

# Battery levels of today's BMW test vehicles

battery_levels = [90, 86, 75, 92, 81]

print("Battery Levels")
print("--------------")
print(battery_levels)

print()

print(f"First Vehicle Battery : {battery_levels[0]}%")
print(f"Last Vehicle Battery  : {battery_levels[-1]}%")

print()

battery_levels[2] = 78

print("After Updating Third Vehicle")
print("----------------------------")
print(battery_levels)

print()

battery_levels.append(95)

print("After Adding New Vehicle")
print("------------------------")
print(battery_levels)

print()

print(f"Total Vehicles : {len(battery_levels)}")