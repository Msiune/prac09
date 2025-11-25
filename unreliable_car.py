"""
CP1404/CP5632 Practical
unreliable car
"""

from car import Car
from random import randint


class UnreliableCar(Car):
    """unreliable car object"""

    def __init__(self, name: str, fuel: int,reliablity:float):
        """
        initialise Unreliable Car instance

        """
        super().__init__(name, fuel)
        self.reliability = reliablity

    def drive(self, distance):
        """
        Drives the car if the random number is less than the reliability

        Drive the car a given distance.
        Drive given distance if car has enough fuel
        or drive until fuel runs out return the distance actually driven.

        """
        if self.reliability > randint(0,100):
            if distance > self.fuel:
                distance = self.fuel
                self.fuel = 0
            else:
                self.fuel -= distance
            self.odometer += distance
            return distance
        else:
            return 0