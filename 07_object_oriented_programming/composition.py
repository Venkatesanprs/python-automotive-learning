"""
Module Name:
    composition.py

Description:
    Demonstrates composition using a Vehicle
    and Battery relationship.

Topics Covered:
    - Composition
    - HAS-A Relationship

Author:
    Venkatesan PRS
"""


class Battery:
    """
    Represents a vehicle battery.
    """

    def __init__(self, percentage):
        """
        Initialize the battery.
        """
        self.__percentage = percentage

    def status(self):
        """
        Display battery status.
        """
        print(f"Battery : {self.__percentage}%")


class Vehicle:
    """
    Represents a generic vehicle.
    """

    def __init__(self, model, battery):
        """
        Initialize a vehicle with a Battery object.
        """
        self.model = model
        self.battery = battery

    def display(self):
        """
        Display vehicle information.
        """
        print(f"Vehicle : {self.model}")
        self.battery.status()


# ----------------------------------------------------
# Create Objects
# ----------------------------------------------------

battery = Battery(82)

bmw = Vehicle("BMW iX", battery)


# ----------------------------------------------------
# Demonstration
# ----------------------------------------------------

print("Composition Demo")
print("----------------")

bmw.display()