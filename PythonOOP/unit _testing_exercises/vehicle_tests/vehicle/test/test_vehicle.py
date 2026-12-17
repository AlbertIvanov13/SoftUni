from unittest import TestCase, main
from project.vehicle import Vehicle

class VehicleTestCase(TestCase):
    def test_init(self):
        car = Vehicle(50.5, 100.50)

        self.assertEqual(car.fuel, 50.5)
        self.assertEqual(car.horse_power, 100.50)
        self.assertEqual(car.capacity, 50.5)
        self.assertEqual(car.fuel_consumption, 1.25)

    def test_drive_raises_exception(self):
        car = Vehicle(50.5, 100.50)

        with self.assertRaises(Exception) as ex:
            car.drive(70)
        self.assertEqual("Not enough fuel", str(ex.exception))

    def test_drive_passes(self):
        car = Vehicle(100.8, 100.50)

        car.drive(70)
        remaining_fuel = round(float(car.fuel), 1)
        self.assertEqual(remaining_fuel, 13.3)

    def test_refuel_raises_exception(self):
        car = Vehicle(50.5, 100.50)

        with self.assertRaises(Exception) as ex:
            car.refuel(40)
        self.assertEqual("Too much fuel", str(ex.exception))

    def test_refueling_is_successful(self):
        car = Vehicle(100.8, 100.50)

        car.drive(70)

        car.refuel(30)

        self.assertEqual(car.fuel, 43.3)

    def test_str_method(self):
        car = Vehicle(50.5, 100.50)

        test_string = f"The vehicle has {100.50} " \
               f"horse power with {50.5} fuel left and {1.25} fuel consumption"

        self.assertEqual(str(car), test_string)

if __name__ == '__main__':
    main()