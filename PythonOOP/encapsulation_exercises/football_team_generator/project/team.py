from project.player import Player

class Team:
    def __init__(self, name: str, rating: int):
        self.__name = name
        self.__rating = rating
        self.__players: list[Player] = []

    def add_player(self, player: Player):
        if player in self.__players:
            return f"Player {player.name} has already joined"
        self.__players.append(player)
        return f"Player {player.name} joined team {self.__name}"

    def remove_player(self, player_name: str):
        player = next((p for p in self.__players if player_name == p.name), None)
        if player:
            player_to_remove = player
            self.__players.remove(player_to_remove)
            return player_to_remove
        return f"Player {player_name} not found"