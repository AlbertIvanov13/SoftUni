from collections import deque
from unittest import TestCase, main
from project.railway_station import RailwayStation

class RailwayStationTest(TestCase):
    def setUp(self):
        self.station = RailwayStation("Sofia")

    def test_init(self):
        self.assertEqual("Sofia", self.station.name)
        self.assertEqual(deque(), self.station.arrival_trains)
        self.assertEqual(deque(), self.station.departure_trains)

    def test_name_validations(self):
        with self.assertRaises(ValueError) as ex:
            self.station.name = "So"
        self.assertEqual("Name should be more than 3 symbols!", str(ex.exception))

        with self.assertRaises(ValueError) as ex2:
            self.station.name = "Sof"
        self.assertEqual("Name should be more than 3 symbols!", str(ex2.exception))

    def test_new_arrival_on_board(self):
        train_info = "Some info"
        self.station.new_arrival_on_board(train_info)

        new_info = "New info"
        self.station.new_arrival_on_board(new_info)

        self.assertEqual(2, len(self.station.arrival_trains))

    def test_train_has_arrived(self):
        train_info = "Some info"
        new_info = "Another info"
        self.station.new_arrival_on_board(train_info)
        self.station.new_arrival_on_board(new_info)
        result = self.station.train_has_arrived(new_info)
        self.assertEqual(f"There are other trains to arrive before {new_info}.", result)

        self.station.arrival_trains = deque()
        self.station.new_arrival_on_board(train_info)
        self.station.train_has_arrived("Some info")
        self.assertEqual(1, len(self.station.departure_trains))
        self.assertEqual(0, len(self.station.arrival_trains))

        self.station.arrival_trains = deque()
        self.assertEqual(0, len(self.station.arrival_trains))

        with self.assertRaises(IndexError) as ex:
            self.station.train_has_arrived(train_info)
        self.assertEqual("pop from an empty deque", str(ex.exception))

    def test_train_has_left(self):
        train_info = "Some info"
        self.station.new_arrival_on_board(train_info)
        result = self.station.train_has_arrived("Some info")
        self.assertEqual(1, len(self.station.departure_trains))
        self.assertEqual(f"{train_info} is on the platform and will leave in 5 minutes.", result)
        result = self.station.train_has_left(train_info)
        self.assertEqual(True, result)

        new_info = "Another info"
        self.station.new_arrival_on_board(train_info)
        self.station.train_has_arrived(train_info)

        result = self.station.train_has_left(new_info)
        self.assertEqual(False, result)

        self.station.departure_trains = deque()
        self.assertEqual(0, len(self.station.departure_trains))
        self.assertEqual(False, self.station.train_has_left(train_info))

if __name__ == '__main__':
    main()