from unittest import TestCase, main
from project.hero import Hero

class TestHero(TestCase):
    def setUp(self):
        self.hero = Hero("Robot", 50, 100.8, 30.2)

    def test_init(self):
        self.assertEqual("Robot", self.hero.username)
        self.assertEqual(50, self.hero.level)
        self.assertEqual(100.8, self.hero.health)
        self.assertEqual(30.2, self.hero.damage)

    def test_battle_with_same_username(self):
        enemy_hero = Hero("Robot", 40, 150, 20.2)

        with self.assertRaises(Exception) as e:
            self.hero.battle(enemy_hero)
        self.assertEqual("You cannot fight yourself", str(e.exception))

    def test_battle_with_lower_than_zero_health(self):
        enemy_hero = Hero("Andrei", 40, 150, 20.2)
        self.hero.health = -5
        with self.assertRaises(ValueError) as e:
            self.hero.battle(enemy_hero)
        self.assertEqual("Your health is lower than or equal to 0. You need to rest", str(e.exception))

    def test_battle_with_zero_health(self):
        enemy_hero = Hero("Andrei", 40, 150, 20.2)
        self.hero.health = 0
        with self.assertRaises(ValueError) as e:
            self.hero.battle(enemy_hero)
        self.assertEqual("Your health is lower than or equal to 0. You need to rest", str(e.exception))

    def test_enemy_battle_with_lower_than_zero_health(self):
        enemy_hero = Hero("Andrei", 40, -8, 20.2)
        with self.assertRaises(ValueError) as e:
            self.hero.battle(enemy_hero)
        self.assertEqual("You cannot fight Andrei. He needs to rest", str(e.exception))

    def test_enemy_battle_with_zero_health(self):
        enemy_hero = Hero("Andrei", 40, 0, 20.2)
        with self.assertRaises(ValueError) as e:
            self.hero.battle(enemy_hero)
        self.assertEqual("You cannot fight Andrei. He needs to rest", str(e.exception))

    def test_draw_result_with_health_less_than_zero(self):
        enemy_hero = Hero("Andrei", 40, 5, 2.2)
        self.hero.health = 80
        self.hero.damage = 2
        self.hero.level = 4

        self.assertEqual("Draw", self.hero.battle(enemy_hero))

    def test_draw_result_with_zero_health(self):
        enemy_hero = Hero("Andrei", 40, 9, 2.2)
        self.hero.damage = 3
        self.hero.level = 3
        self.hero.health = 88

        self.assertEqual("Draw", self.hero.battle(enemy_hero))

    def test_enemy_lose_with_health_under_zero(self):
        enemy_hero = Hero("Andrei", 5, 30, 2.2)

        self.hero.damage = 10
        self.hero.level = 4

        self.assertEqual("You win", self.hero.battle(enemy_hero))
        self.assertEqual(5, self.hero.level)
        self.assertEqual(94.8, self.hero.health)
        self.assertEqual(15, self.hero.damage)

    def test_enemy_lose_with_zero_health(self):
        enemy_hero = Hero("Andrei", 5, 10, 2.2)
        self.hero.health = 30

        self.hero.damage = 10
        self.hero.level = 1

        self.assertEqual("You win", self.hero.battle(enemy_hero))
        self.assertEqual(2, self.hero.level)
        self.assertEqual(24, self.hero.health)
        self.assertEqual(15, self.hero.damage)

    def test_enemy_wins(self):
        enemy_hero = Hero("Andrei", 5, 40, 2.2)
        self.hero.level = 5
        self.hero.damage = 2

        self.assertEqual("You lose", self.hero.battle(enemy_hero))
        self.assertEqual(6, enemy_hero.level)
        self.assertEqual(35, enemy_hero.health)
        self.assertEqual(7.2, enemy_hero.damage)

    def test_str(self):
        self.hero = Hero("Robot", 50, 100, 30)
        self.assertEqual(f"Hero Robot: {50} lvl\nHealth: {100}\nDamage: {30}\n", str(self.hero))


if __name__ == '__main__':
    main()