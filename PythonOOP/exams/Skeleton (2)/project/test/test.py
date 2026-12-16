from unittest import TestCase, main
from project.trip import Trip

class TripTest(TestCase):
    def setUp(self):
        self.trip = Trip(2500.50, 50, True)

    def test_init(self):
        self.assertEqual(2500.50, self.trip.budget)
        self.assertEqual(50, self.trip.travelers)
        self.assertEqual(True, self.trip.is_family)

    def test_travelers_validation(self):
        result = "At least one traveler is required!"
        with self.assertRaises(ValueError) as e:
            self.trip.travelers = 0
        self.assertEqual(result, str(e.exception))

    def test_is_family_validation(self):
        self.trip.travelers = 1
        self.trip.is_family = True
        self.assertEqual(False, self.trip.is_family)

    def test_book_a_trip_missing_destination(self):
        destination = "Greece"
        expected = "This destination is not in our offers, please choose a new one!"
        result = self.trip.book_a_trip(destination)
        self.assertEqual(expected, result)

    def test_not_enough_budget_to_book(self):
        destination = "Brazil"
        self.budget = 250
        expected = "Your budget is not enough!"
        result = self.trip.book_a_trip(destination)
        self.assertEqual(expected, result)

    def test_successful_booking(self):
        destination = "Brazil"
        self.trip.budget = 300_000
        expected = "Successfully booked destination Brazil! Your budget left is 21000.00"
        result = self.trip.book_a_trip(destination)
        self.assertEqual(expected, result)

        self.assertEqual(1, len(self.trip.booked_destinations_paid_amounts))

    def test_booking_status(self):
        self.trip.budget = 1_000_000
        self.trip.booked_destinations_paid_amounts = {}
        expected = f"No bookings yet. Budget: 1000000.00"
        result = self.trip.booking_status()
        self.assertEqual(expected, result)
        destination = "Brazil"
        destination_two = "Australia"
        destination_three = "New Zealand"
        self.trip.book_a_trip(destination)
        self.trip.book_a_trip(destination_two)
        self.trip.book_a_trip(destination_three)
        expected = []

        expected.append(f"""Booked Destination: Australia
Paid Amount: 256500.00""")
        expected.append(f"""Booked Destination: Brazil
Paid Amount: 279000.00""")
        expected.append(f"""Booked Destination: New Zealand
Paid Amount: 337500.00""")
        expected.append(f"""Number of Travelers: 50
Budget Left: 127000.00""")
        result = self.trip.booking_status()
        self.assertEqual("\n".join(expected), result)


if __name__ == '__main__':
    main()