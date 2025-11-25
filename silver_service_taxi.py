
"""
CP1404/CP5632 Practical
Car class
"""
from taxi import Taxi


class SilverServiceTaxi(Taxi):
    """Specialised version of a Car that includes fare costs."""
    flagfall = 4.50

    def __init__(self,name,fuel,fanciness):
     """Initialise the SilverServiceTaxi instance."""
     super().__init__(name,fuel)
     self.price_per_km = Taxi.price_per_km * fanciness

    def __str__(self):
        return f"{super().__str__()} plus the flagfall of $4.50"

    def get_fare(self):
        """Return the price for the SilverServiceTaxi."""
        return super().get_fare() + SilverServiceTaxi.flagfall