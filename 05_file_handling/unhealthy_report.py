"""""
with open("05_file_handling/vehicle_logs.txt", "r") as file:
    logs = file.read()
    vehicles = logs.split("\n")


print("Unhealthy Vehicles Report")
print("-------------------------")

for vehicle in vehicles[1:]:

    # Get model, battery and temperature
    details = vehicle.split(',')
    model = details[0]
    battery = int(details[1])
    temperature = int(details[2])
    
    # Create an empty issues list
    issues =[]

    # Check battery
    # If battery is below 20, add "Needs Charging"
    if battery <20:  
        issues.append("Needs Charging")      
    # Check temperature
    # If temperature is above 95, add "High Temperature"
    if temperature > 95:
        issues.append("High Temperature")
    # If this vehicle has at least one issue:
    if len(issues) > 0:
    #   Print model
        print(model)
    #   Print "Issue: " followed by all issues joined together
        print(f"Issue:{', '.join(issues)}")
    #   Print a blank line
        print()
    
"""

with open("05_file_handling/vehicle_logs.txt", "r") as file:
    print("Unhealthy Vehicles Report")
    print("-------------------------")   
    for line in file:
     line = line.strip()
     if line.startswith("Model"):
        continue
     print(line)
