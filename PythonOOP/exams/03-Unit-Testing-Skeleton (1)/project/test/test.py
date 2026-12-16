from unittest import TestCase, main
from project.climbing_robot import ClimbingRobot

class ClimbingRobotTest(TestCase):
    def setUp(self):
        self.robot = ClimbingRobot("Indoor", "Down", 50, 100)

    def test_init(self):
        self.assertEqual("Indoor", self.robot.category)
        self.assertEqual("Down", self.robot.part_type)
        self.assertEqual(50, self.robot.capacity)
        self.assertEqual(100, self.robot.memory)
        self.assertEqual([], self.robot.installed_software)
        categories = ['Mountain', 'Alpine', 'Indoor', 'Bouldering']
        self.assertEqual(categories, self.robot.ALLOWED_CATEGORIES)

    def test_category_validation(self):
        error = f"Category should be one of ['Mountain', 'Alpine', 'Indoor', 'Bouldering']"
        with self.assertRaises(ValueError) as e:
            self.robot.category = "Flying"
        self.assertEqual(error, str(e.exception))

    def test_get_used_capacity(self):
        software_one = {"name": "First", "capacity_consumption": 30, "memory_consumption": 10}
        software_two = {"name": "Second", "capacity_consumption": 40, "memory_consumption": 20}
        software_three = {"name": "Third", "capacity_consumption": 30, "memory_consumption": 30}
        self.robot.installed_software.append(software_one)
        self.robot.installed_software.append(software_two)
        self.robot.installed_software.append(software_three)
        result = self.robot.get_used_capacity()
        self.assertEqual(100, result)

        self.assertEqual(3, len(self.robot.installed_software))

    def test_get_available_capacity(self):
        self.robot.capacity = 150
        software_one = {"name": "First", "capacity_consumption": 30, "memory_consumption": 10}
        software_two = {"name": "Second", "capacity_consumption": 40, "memory_consumption": 20}
        software_three = {"name": "Third", "capacity_consumption": 30, "memory_consumption": 30}
        self.robot.installed_software.append(software_one)
        self.robot.installed_software.append(software_two)
        self.robot.installed_software.append(software_three)
        result = self.robot.get_available_capacity()
        self.assertEqual(50, result)

        self.assertEqual(3, len(self.robot.installed_software))

    def test_get_used_memory(self):
        software_one = {"name": "First", "capacity_consumption": 30, "memory_consumption": 10}
        software_two = {"name": "Second", "capacity_consumption": 40, "memory_consumption": 20}
        software_three = {"name": "Third", "capacity_consumption": 30, "memory_consumption": 30}
        self.robot.installed_software.append(software_one)
        self.robot.installed_software.append(software_two)
        self.robot.installed_software.append(software_three)
        result = self.robot.get_used_memory()
        self.assertEqual(60, result)

        self.assertEqual(3, len(self.robot.installed_software))

    def test_get_available_memory(self):
        software_one = {"name": "First", "capacity_consumption": 30, "memory_consumption": 10}
        software_two = {"name": "Second", "capacity_consumption": 40, "memory_consumption": 20}
        software_three = {"name": "Third", "capacity_consumption": 30, "memory_consumption": 30}
        self.robot.installed_software.append(software_one)
        self.robot.installed_software.append(software_two)
        self.robot.installed_software.append(software_three)
        result = self.robot.get_available_memory()
        self.assertEqual(40, result)

        self.assertEqual(3, len(self.robot.installed_software))

    def test_install_software(self):
        software_one = {"name": "First", "capacity_consumption": 30, "memory_consumption": 10}
        software_two = {"name": "Second", "capacity_consumption": 40, "memory_consumption": 20}
        software_three = {"name": "Third", "capacity_consumption": 30, "memory_consumption": 30}
        software_four = {"name": "Fourth", "capacity_consumption": 30, "memory_consumption": 10}
        self.robot.installed_software.append(software_one)
        self.robot.installed_software.append(software_two)
        self.robot.installed_software.append(software_three)
        self.robot.capacity = 1000
        self.robot.memory_consumption = 1000
        expected = f"Software 'Fourth' successfully installed on Indoor part."
        result = self.robot.install_software(software_four)
        self.assertEqual(expected, result)
        self.assertEqual(4, len(self.robot.installed_software))

        self.robot.capacity = 200
        self.robot.memory = 0
        result = self.robot.install_software(software_one)
        expected = f"Software 'First' cannot be installed on Indoor part."
        self.assertEqual(expected, result)

        self.robot.capacity = 0
        self.robot.memory = 200
        result = self.robot.install_software(software_one)
        expected = f"Software 'First' cannot be installed on Indoor part."
        self.assertEqual(expected, result)

        new_soft = {"name": "New Soft", "capacity_consumption": 130, "memory_consumption": 70}
        self.robot.capacity = 260
        self.robot.memory = 140
        expected = f"Software 'New Soft' successfully installed on Indoor part."
        result = self.robot.install_software(new_soft)
        self.assertEqual(expected, result)

        self.assertEqual(5, len(self.robot.installed_software))

    def test_successfully_install_software(self):
        software_one = {"name": "First", "capacity_consumption": 30, "memory_consumption": 10}
        software_two = {"name": "Second", "capacity_consumption": 40, "memory_consumption": 20}
        software_three = {"name": "Third", "capacity_consumption": 30, "memory_consumption": 30}
        self.robot.installed_software.append(software_one)
        self.robot.installed_software.append(software_two)
        self.robot.installed_software.append(software_three)

        new_soft = {"name": "New Soft", "capacity_consumption": 130, "memory_consumption": 70}
        self.robot.capacity = 330
        self.robot.memory = 130
        expected = f"Software 'New Soft' successfully installed on Indoor part."
        result = self.robot.install_software(new_soft)
        self.assertEqual(expected, result)
        self.assertEqual(4, len(self.robot.installed_software))

        self.robot.installed_software = []

        software_one = {"name": "First", "capacity_consumption": 30, "memory_consumption": 10}
        software_two = {"name": "Second", "capacity_consumption": 40, "memory_consumption": 20}
        software_three = {"name": "Third", "capacity_consumption": 30, "memory_consumption": 30}
        self.robot.installed_software.append(software_one)
        self.robot.installed_software.append(software_two)
        self.robot.installed_software.append(software_three)

        new_soft = {"name": "New Soft", "capacity_consumption": 130, "memory_consumption": 70}
        self.robot.capacity = 230
        self.robot.memory = 200
        expected = f"Software 'New Soft' successfully installed on Indoor part."
        result = self.robot.install_software(new_soft)
        self.assertEqual(expected, result)
        self.assertEqual(4, len(self.robot.installed_software))

if __name__ == '__main__':
    main()