"""
Module Name:
    vehicle_class.py

Description:
    Demonstrates the fundamentals of Object-Oriented Programming (OOP)
    using a simple automotive example.

Topics Covered:
    - Classes & Objects
    - Constructors (__init__)
    - Attributes
    - Methods
    - Encapsulation
    - Getters & Setters

"""


class Vehicle:
    """
    Represents a generic vehicle with basic health information.

    Attributes:
        _model (str): Vehicle model name.
        __battery (int): Battery percentage (private).
        _temperature (int): Vehicle temperature in °C.
    """

    def __init__(self, model, battery, temperature):
        """
        Initialize a Vehicle object.

        Args:
            model (str): Vehicle model.
            battery (int): Battery percentage.
            temperature (int): Vehicle temperature in °C.
        """
        self._model = model
        self.__battery = battery
        self._temperature = temperature

    def get_battery(self):
        """
        Return the current battery percentage.

        Returns:
            int: Battery percentage.
        """
        return self.__battery

    def set_battery(self, battery):
        """
        Update the battery percentage after validation.

        Args:
            battery (int): New battery percentage.
        """
        if 0 <= battery <= 100:
            self.__battery = battery
        else:
            print("Invalid Battery Value")

    def display(self):
        """
        Return formatted vehicle information.

        Returns:
            str: Vehicle details.
        """
        return (
            f"Model       : {self._model}\n"
            f"Battery     : {self.__battery}%\n"
            f"Temperature : {self._temperature}°C"
        )

    def check_health(self):
        """
        Check the vehicle health based on battery and temperature.

        Returns:
            list: List of detected issues.
        """
        issues = []

        if self.__battery < 20:
            issues.append("Needs Charging")

        if self._temperature > 95:
            issues.append("High Temperature")

        return issues


# ------------------------------------------------------------------
# Create Vehicle Objects
# ------------------------------------------------------------------

bmw = Vehicle("BMW iX", 82, 97)
volvo = Vehicle("Volvo XC90", 18, 84)


# ------------------------------------------------------------------
# Display Vehicle Information
# ------------------------------------------------------------------

print("Vehicle Information")
print("-------------------")

print(bmw.display())
print()

print(volvo.display())
print()


# ------------------------------------------------------------------
# Vehicle Health Report
# ------------------------------------------------------------------

print("Vehicle Health Report")
print("---------------------")

for vehicle in [bmw, volvo]:

    issues = vehicle.check_health()

    if issues:
        print(vehicle._model)
        print(f"Issues : {', '.join(issues)}")
    else:
        print(f"{vehicle._model} is Healthy")

    print()


# ------------------------------------------------------------------
# Getter & Setter Demonstration
# ------------------------------------------------------------------

print("Getter & Setter Demo")
print("--------------------")

print(f"Battery Before Update : {bmw.get_battery()}")

bmw.set_battery(90)

print(f"Battery After Update  : {bmw.get_battery()}")

bmw.set_battery(-500)

print(f"Final Battery         : {bmw.get_battery()}")