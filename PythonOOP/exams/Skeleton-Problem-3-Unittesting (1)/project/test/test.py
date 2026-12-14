from unittest import TestCase, main
from project.furniture import Furniture

class FurnitureTest(TestCase):
    def setUp(self):
        self.furniture = Furniture(
            "Sofa", 200.50, (90, 80, 90))

    def test_init_(self):
        self.assertEqual("Sofa", self.furniture.model)
        self.assertEqual(200.50, self.furniture.price)
        self.assertEqual((90, 80, 90), self.furniture.dimensions)
        self.assertEqual(True, self.furniture.in_stock)
        self.assertEqual(None, self.furniture.weight)

    def test_model_validation(self):
        error = "Model must be a non-empty string with a maximum length of 50 characters."
        with self.assertRaises(ValueError) as e:
            self.furniture.model = ""
        self.assertEqual(error, str(e.exception))

        with self.assertRaises(ValueError) as e2:
            self.furniture.model = " "
        self.assertEqual(error, str(e2.exception))

        with self.assertRaises(ValueError) as e3:
            self.furniture.model = "asdwqq" * 10
        self.assertEqual(error, str(e3.exception))

    def test_price_validation(self):
        error = "Price must be a non-negative number."
        with self.assertRaises(ValueError) as e:
            self.furniture.price = -10.8
        self.assertEqual(error, str(e.exception))

    def test_dimensions_validation(self):
        len_error = "Dimensions tuple must contain 3 integers."
        with self.assertRaises(ValueError) as e:
            self.furniture.dimensions = (10, 10)
        self.assertEqual(len_error, str(e.exception))

        with self.assertRaises(ValueError) as e2:
            self.furniture.dimensions = (10, 10, 20, 20)
        self.assertEqual(len_error, str(e2.exception))

        less_than_zero_error = "Dimensions tuple must contain integers greater than zero."
        with self.assertRaises(ValueError) as e3:
            self.furniture.dimensions = (10, -5, 10)
        self.assertEqual(less_than_zero_error, str(e3.exception))

        with self.assertRaises(ValueError) as e4:
            self.furniture.dimensions = (10, 10, 0)
        self.assertEqual(less_than_zero_error, str(e4.exception))

    def test_weight_validation(self):
        error = "Weight must be greater than zero."
        with self.assertRaises(ValueError) as e:
            self.furniture.weight = -1
        self.assertEqual(error, str(e.exception))

        with self.assertRaises(ValueError) as e2:
            self.furniture.weight = 0.0
        self.assertEqual(error, str(e2.exception))

    def test_get_available_status(self):
        result = self.furniture.get_available_status()
        expected = (f"Model: Sofa is currently "
                f"{'in stock'}.")

        self.assertEqual(expected, result)

        self.furniture.in_stock = False
        expected = (f"Model: Sofa is currently "
                    f"{'unavailable'}.")
        self.assertEqual(expected, self.furniture.get_available_status())

    def test_get_specifications(self):
        self.furniture.weight = 100
        expected = (f"Model: Sofa has the following dimensions: "
                f"{90}mm x {80}mm x {90}mm and weighs: {100}")
        self.assertEqual(expected, self.furniture.get_specifications())

        self.furniture.weight = None
        expected = (f"Model: Sofa has the following dimensions: "
                f"{90}mm x {80}mm x {90}mm and weighs: N/A")
        self.assertEqual(expected, self.furniture.get_specifications())


if __name__ == '__main__':
    main()