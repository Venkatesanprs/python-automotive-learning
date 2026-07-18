"""
Module 05 - File Handling

Automotive Example:
Read vehicle telemetry logs, identify unhealthy vehicles,
and generate a Vehicle Health Report.

"""

# ----------------------------------------
# Read Vehicle Log
# ----------------------------------------

with open("05_file_handling/vehicle_logs.txt", "r") as file:
    log_data = file.read()
    vehicle_records = log_data.split("\n")

# ----------------------------------------
# Initialize Variables
# ----------------------------------------

alerts = []
alert_count = 0
healthy_count = 0

# ----------------------------------------
# Process Vehicle Data
# ----------------------------------------

for vehicle in vehicle_records[1:]:

    details = vehicle.split(",")

    model = details[0]
    battery = int(details[1])
    temperature = int(details[2])

    vehicle_has_issue = False

    # Check Battery Status
    if battery < 20:
        alerts.append(f"{model} - Needs Charging")
        alert_count += 1
        vehicle_has_issue = True

    # Check Temperature
    if temperature > 95:
        alerts.append(f"{model} - High Temperature")
        alert_count += 1
        vehicle_has_issue = True

    # Count Healthy Vehicles
    if not vehicle_has_issue:
        healthy_count += 1

# ----------------------------------------
# Display Vehicle Health Report
# ----------------------------------------

print("Vehicle Health Report")
print("---------------------")

for alert in alerts:
    print(alert)

# ----------------------------------------
# Save Report to File
# ----------------------------------------

with open("05_file_handling/report.txt", "w") as file:

    file.write("Vehicle Health Report\n")
    file.write("---------------------\n")

    for alert in alerts:
        file.write(alert + "\n")

"""
Optional Summary

print(f"Total Alerts           : {alert_count}")
print(f"Total Healthy Vehicles : {healthy_count}")
"""