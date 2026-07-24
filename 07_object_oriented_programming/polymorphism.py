"""
Module Name:
    polymorphism.py

Description:
    Demonstrates method overriding and polymorphism
    using different types of vehicles.

Topics Covered:
    - Method Overriding
    - Polymorphism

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
        Display generic vehicle information.
        """
        print(f"Vehicle : {self.model}")


class ElectricVehicle(Vehicle):
    """
    Represents an electric vehicle.
    """

    def display(self):
        """
        Display electric vehicle information.
        """
        print(f"Electric Vehicle : {self.model}")


class PetrolVehicle(Vehicle):
    """
    Represents a petrol vehicle.
    """

    def display(self):
        """
        Display petrol vehicle information.
        """
        print(f"Petrol Vehicle : {self.model}")


class HybridVehicle(Vehicle):
    """
    Represents a hybrid vehicle.
    """

    def display(self):
        """
        Display hybrid vehicle information.
        """
        print(f"Hybrid Vehicle : {self.model}")


# ----------------------------------------------------
# Create Vehicle Objects
# ----------------------------------------------------

vehicles = [
    ElectricVehicle("BMW iX"),
    PetrolVehicle("Audi A6"),
    HybridVehicle("Toyota Prius")
]


# ----------------------------------------------------
# Demonstration
# ----------------------------------------------------

print("Polymorphism Demo")
print("-----------------")

for vehicle in vehicles:
    vehicle.display()