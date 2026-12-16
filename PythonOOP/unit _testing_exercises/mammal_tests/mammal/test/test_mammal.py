import unittest
from unittest import TestCase
from project.mammal import Mammal


class TestMammalSkeleton(TestCase):
    def test_init(self):
        mammal = Mammal("Leon", "Lion", "Roar")

        self.assertEqual("Leon", mammal.name)
        self.assertEqual("Lion", mammal.type)
        self.assertEqual("Roar", mammal.sound)
        self.assertEqual("animals", mammal.get_kingdom())

    def test_make_sound(self):
        mammal = Mammal("Leon", "Lion", "Roar")

        mammal.make_sound()

        self.assertEqual(f"{mammal.name} makes {mammal.sound}", mammal.make_sound())

    def test_get_kingdom(self):
        mammal = Mammal("Leon", "Lion", "Roar")

        mammal.get_kingdom()

        self.assertEqual("animals", mammal.get_kingdom())

    def test_info(self):
        mammal = Mammal("Leon", "Lion", "Roar")

        mammal.info()

        self.assertEqual(f"{mammal.name} is of type {mammal.type}", mammal.info())


if __name__ == '__main__':
    unittest.main()