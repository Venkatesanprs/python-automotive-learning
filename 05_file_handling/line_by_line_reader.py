"""
Module 05 - Line by Line File Reading

Demonstrates:
- for line in file
- strip()
- startswith()

"""

print("Vehicle Log")
print("-----------")

with open("05_file_handling/vehicle_logs.txt", "r") as file:

    for line in file:

        line = line.strip()

        if line.startswith("Model"):
            continue

        print(line)