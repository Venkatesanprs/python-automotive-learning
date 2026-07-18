"""
Module 05 - Unhealthy Vehicle Report

Automotive Example:
Read vehicle telemetry logs and display only the
vehicles that require attention.

"""

# ----------------------------------------
# Read Vehicle Log
# ----------------------------------------

with open("05_file_handling/vehicle_logs.txt", "r") as file:
    log_data = file.read()
    vehicle_records = log_data.split("\n")

# ----------------------------------------
# Display Report Header
# ----------------------------------------

print("Unhealthy Vehicles Report")
print("-------------------------")

# ----------------------------------------
# Process Vehicle Records
# ----------------------------------------

for vehicle in vehicle_records[1:]:

    details = vehicle.split(",")

    model = details[0]
    battery = int(details[1])
    temperature = int(details[2])

    issues = []

    # Check Battery Status

    if battery < 20:
        issues.append("Needs Charging")

    # Check Temperature

    if temperature > 95:
        issues.append("High Temperature")

    # Display Unhealthy Vehicles

    if len(issues) > 0:
        print(model)
        print(f"Issue: {', '.join(issues)}")
        print()