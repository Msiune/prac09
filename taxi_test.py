"""
CP1404/CP5632 Practical
Create object in taxi class
"""

from taxi import Taxi


# initialize the taxi object
my_taxi = Taxi("Prius 1",100)

# drive 40km
my_taxi.drive(40)

# print taxi and fare details
print(my_taxi)
print(my_taxi.get_fare())

# restart and drive 100km
my_taxi.start_fare()
my_taxi.drive(100)

# this will print taxi and fare details
print(my_taxi)
print(my_taxi.get_fare())