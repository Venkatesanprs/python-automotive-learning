with open("05_file_handling/vehicle_logs.txt", "r") as file:
    logs     = file.read()
    vehicles = logs.split("\n")
   # first_vehicle = vehicles[0]
    #print(first_vehicle)
    #collecting problems
    alerts= []
    #measuring problems
    alert_count=0
    #health count
    healthy_count =0 

for vehicle in vehicles[1:]:
    details = vehicle.split(",")
    model= details[0]
    battery = int(details[1])
    temperature = int(details[2])
    vehicle_has_issue = False

    
    if battery < 20:
        alerts.append(f"{model} - Needs Charging")
        alert_count +=1
        vehicle_has_issue = True
    if temperature > 95:
        alerts.append(f"{model} - High Temperature")
        alert_count +=1
        vehicle_has_issue = True
    if vehicle_has_issue == False:
        healthy_count +=1 
print("Vehicle Health Report")
print("---------------------")

for alert in alerts:
    print(alert)
with open("05_file_handling/report.txt", "w") as file:
        file.write("Vehicle Health Report\n")
        file.write("---------------------\n")
        for alert in alerts:
             file.write(alert +"\n")

"""
print(f"Total Alerts:{alert_count}")
print(f"Total Healthy Vehicles:{healthy_count}")
print()
for alert in alerts:
    print(alert)
"""