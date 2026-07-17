with open("05_file_handling/vehicle_logs.txt", "r") as file:
    logs     = file.read()
    vehicles = logs.split("\n")
   # first_vehicle = vehicles[0]
    #print(first_vehicle)
for vehicle in vehicles:
    details = vehicle.split(",")
    model= details[0]
    battery = details[1]
    temperature = details[2]
    print(f"Model      :{model}")   
    print(f"Battery    :{battery}%")
    print(f"Temperature:{temperature}°C")
    print()