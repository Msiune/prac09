"""
CP1404/CP5632 Practical
Unreliable Car test
"""

from unreliable_car import UnreliableCar


my_car = UnreliableCar("brokenCar",100,20)

# test the cars reliablity
test_drives = 0
for i in range(100):
    if my_car.drive(100) > 0:
        test_drives += 1
        my_car.add_fuel(100)
print(f"your car has driven {test_drives} times")