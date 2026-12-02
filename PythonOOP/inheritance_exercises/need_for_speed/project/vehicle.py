class Vehicle:

    DEFAULT_FUEL_CONSUMPTION: float = 1.25

    def __init__(self, fuel: int, horse_power: int):
        self.fuel = fuel
        self.fuel_consumption: float = self.DEFAULT_FUEL_CONSUMPTION
        self.horse_power = horse_power

    def drive(self, kilometers: int):
        if kilometers * self.fuel_consumption <= self.fuel:
            self.fuel -= kilometers * self.fuel_consumption