"""
Functions

Topics Covered:
- Function Definition
- Parameters
- Return Values
- Reusable Functions
- Calling Functions
"""

# ---------------------------------------
# Battery Status Function
# ---------------------------------------

def check_battery(battery_level):
    """Returns battery health status."""

    if battery_level >= 80:
        return "Excellent"

    elif battery_level >= 50:
        return "Good"

    elif battery_level >= 20:
        return "Low"

    else:
        return "Critical"


# ---------------------------------------
# Temperature Status Function
# ---------------------------------------

def check_temperature(temperature):
    """Returns temperature condition."""

    if temperature < 90:
        return "Normal"

    elif temperature <= 100:
        return "Warm"

    else:
        return "Overheating"

# ---------------------------------------
# Vehicle Health Report
# ---------------------------------------

def vehicle_health_report(model, battery_level, temperature):
    """Displays a complete vehicle health report."""

    print()
    print("Vehicle Health Report")
    print("---------------------")
    print(f"Model               : {model}")
    print(f"Battery             : {battery_level}%")
    print(f"Battery Status      : {check_battery(battery_level)}")
    print(f"Temperature         : {temperature}°C")
    print(f"Temperature Status  : {check_temperature(temperature)}")

# ---------------------------------------
# Function Calls
# ---------------------------------------



vehicle_health_report("BMW iX", 82, 97)