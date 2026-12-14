from unittest import TestCase, main
from project.soccer_player import SoccerPlayer

class SoccerPlayerTest(TestCase):
    def setUp(self):
        self.player = SoccerPlayer("Leo Messi", 30, 100, "Barcelona")

    def test_init(self):
        self.assertEqual("Leo Messi", self.player.name)
        self.assertEqual(30, self.player.age)
        self.assertEqual(100, self.player.goals)
        self.assertEqual("Barcelona", self.player.team)
        self.assertEqual({}, self.player.achievements)
        teams = ["Barcelona", "Real Madrid", "Manchester United", "Juventus", "PSG"]
        self.assertEqual(teams, self.player._VALID_TEAMS)

    def test_name_player_validation(self):
        error = "Name should be more than 5 symbols!"
        with self.assertRaises(ValueError) as e:
            self.player.name = "Mess"
        self.assertEqual(error, str(e.exception))

        with self.assertRaises(ValueError) as e2:
            self.player.name = "Messi"
        self.assertEqual(error, str(e2.exception))

    def test_player_age_validation(self):
        error = "Players must be at least 16 years of age!"
        with self.assertRaises(ValueError) as e:
            self.player.age = 15
        self.assertEqual(error, str(e.exception))

    def test_goals_validation(self):
        self.player.goals = -1
        self.assertEqual(0, self.player.goals)

    def test_valid_team(self):
        teams = ["Barcelona", "Real Madrid", "Manchester United", "Juventus", "PSG"]
        error = f"Team must be one of the following: {', '.join(teams)}!"
        with self.assertRaises(ValueError) as e:
            self.player.team = "Liverpool"
        self.assertEqual(error, str(e.exception))

    def test_change_team(self):
        message = "Invalid team name!"
        result = self.player.change_team("Liverpool")
        self.assertEqual(message, result)

        message = "Team successfully changed!"
        result = self.player.change_team("Real Madrid")
        self.assertEqual(message, result)

    def test_add_new_achievement(self):
        achievement = "Top goalscorer"
        self.player.add_new_achievement(achievement)

        self.assertEqual(1, len(self.player.achievements))
        result = self.player.add_new_achievement("Top goalscorer")
        message = f"{achievement} has been successfully added to the achievements collection!"
        self.assertEqual(message, result)
        self.assertEqual(2, self.player.achievements[achievement])

    def test_less_than_method(self):
        other_player = SoccerPlayer("Ronaldo", 32, 120, "Real Madrid")
        message = f"Ronaldo is a top goal scorer! S/he scored more than Leo Messi."
        result = self.player.__lt__(other_player)
        self.assertEqual(message, result)

        message = f"Leo Messi is a better goal scorer than Ronaldo."
        self.player.goals = 150
        result = self.player.__lt__(other_player)
        self.assertEqual(message, result)

        self.player.goals = 120
        result = self.player.__lt__(other_player)
        self.assertEqual(message, result)

if __name__ == '__main__':
    main()