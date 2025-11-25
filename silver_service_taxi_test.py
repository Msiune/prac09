"""
CP1404/CP5632 Practical
test silverservicetaxi class
"""

from silver_service_taxi import SilverServiceTaxi


# initialise a Silver Service Taxi
new_taxi = SilverServiceTaxi("Hummer",100,2)
print(new_taxi)

new_taxi.drive(18)
assert new_taxi.get_fare() == 48.80
print(new_taxi.get_fare())
print(new_taxi)