"""
Module Name:
    inheritance.py

Description:
    Demonstrates the concept of inheritance using
    automotive vehicle examples.

Topics Covered:
    - Parent Class
    - Child Class
    - Code Reusability

Author:
    Venkatesan PRS
"""


class Vehicle:
    """
    Represents a generic vehicle.
    """

    def __init__(self, model):
        """
        Initialize a vehicle object.
        """
        self.model = model

    def display(self):
        """
        Display vehicle information.
        """
        print(f"Vehicle Model : {self.model}")


class ElectricVehicle(Vehicle):
    """
    Represents an electric vehicle.
    """

    def charge(self):
        """
        Simulate charging the vehicle.
        """
        print(f"{self.model} is Charging...")


class PetrolVehicle(Vehicle):
    """
    Represents a petrol vehicle.
    """

    def refuel(self):
        """
        Simulate refueling the vehicle.
        """
        print(f"{self.model} is Refueling...")


# ----------------------------------------------------
# Create Vehicle Objects
# ----------------------------------------------------

bmw = ElectricVehicle("BMW iX")
audi = PetrolVehicle("Audi A6")


# ----------------------------------------------------
# Demonstration
# ----------------------------------------------------

print("Inheritance Demo")
print("----------------")

bmw.display()
bmw.charge()

print()

audi.display()
audi.refuel()