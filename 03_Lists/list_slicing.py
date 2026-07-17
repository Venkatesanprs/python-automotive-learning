"""
List Slicing

Topics Covered:
- Basic Slicing
- Start Index
- End Index
- Skip First Element
- Exclude Last Element
"""

# Battery levels of BMW test vehicles

battery_levels = [88, 90, 86, 78, 92, 81, 95]

print("Original Battery Levels")
print("-----------------------")
print(battery_levels)

print()

print("Vehicles from Index 1 to 3")
print("--------------------------")
print(battery_levels[1:4])

print()

print("Skip First Vehicle")
print("------------------")
print(battery_levels[1:])

print()

print("Exclude Last Vehicle")
print("--------------------")
print(battery_levels[:-1])

print()

print("Exclude Last Two Vehicles")
print("-------------------------")
print(battery_levels[:-2])