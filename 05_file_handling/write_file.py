"""
Module 05 - Write to File

Automotive Example:
Generate a Vehicle Health Report and save it to a text file.

"""

# ----------------------------------------
# Create Vehicle Health Report
# ----------------------------------------

with open("05_file_handling/report.txt", "w") as file:

    file.write("Vehicle Health Report\n")
    file.write("---------------------\n")
    file.write("BMW iX - High Temperature\n")
    file.write("Volvo XC90 - Needs Charging\n")
    file.write("BMW i4 - Needs Charging, High Temperature\n")

# ----------------------------------------
# Confirmation
# ----------------------------------------

print("Vehicle Health Report has been saved successfully.")