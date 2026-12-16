from project.equipment.base_equipment import BaseEquipment
from project.equipment.elbow_pad import ElbowPad
from project.equipment.knee_pad import KneePad
from project.teams.base_team import BaseTeam
from project.teams.indoor_team import IndoorTeam
from project.teams.outdoor_team import OutdoorTeam

class Tournament:
    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.equipment: list[BaseEquipment] = []
        self.teams: list[BaseTeam] = []
        
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        if not value.isalnum():
            raise ValueError("Tournament name should contain letters and digits only!")
        self.__name = value

    def add_equipment(self, equipment_type: str):
        valid_equipments = {"KneePad": KneePad, "ElbowPad": ElbowPad}
        if equipment_type not in valid_equipments:
            raise Exception("Invalid equipment type!")
        equipment = valid_equipments[equipment_type]()
        self.equipment.append(equipment)
        return f"{equipment_type} was successfully added."

    def add_team(self, team_type: str, team_name: str, country: str, advantage: int):
        valid_teams = {"OutdoorTeam": OutdoorTeam, "IndoorTeam": IndoorTeam}
        if team_type not in valid_teams:
            raise Exception("Invalid team type!")
        if self.capacity == len(self.teams):
            return "Not enough tournament capacity."
        team = valid_teams[team_type](team_name, country, advantage)
        self.teams.append(team)
        return f"{team_type} was successfully added."

    def sell_equipment(self, equipment_type: str, team_name: str):
        reversed_equipment = self.equipment[::-1]
        equipment = next(e for e in reversed_equipment if e.__class__.__name__ == equipment_type)
        team = next(t for t in self.teams if t.name == team_name)
        if team.budget < equipment.price:
            raise Exception("Budget is not enough!")
        self.equipment.remove(equipment)
        team.equipment.append(equipment)
        team.budget -= equipment.price
        return f"Successfully sold {equipment_type} to {team_name}."

    def remove_team(self, team_name: str):
        team = next((t for t in self.teams if t.name == team_name), None)
        if not team:
            raise Exception("No such team!")
        if team.wins > 0:
            raise Exception(f"The team has {team.wins} wins! Removal is impossible!")
        self.teams.remove(team)
        return f"Successfully removed {team_name}."

    def increase_equipment_price(self, equipment_type: str):
        number_of_changed_equipment = 0
        for equipment in self.equipment:
            if equipment.__class__.__name__ == equipment_type:
                equipment.increase_price()
                number_of_changed_equipment += 1
        return f"Successfully changed {number_of_changed_equipment}pcs of equipment."

    def play(self, team_name1: str, team_name2: str):
        first_team = next((t for t in self.teams if t.name == team_name1), None)
        second_team = next((t for t in self.teams if t.name == team_name2), None)
        if type(first_team) != type(second_team):
            raise Exception("Game cannot start! Team types mismatch!")
        first_team_sum = first_team.advantage + sum(p.protection for p in first_team.equipment)
        second_team_sum = second_team.advantage + sum(p.protection for p in second_team.equipment)
        if first_team_sum > second_team_sum:
            first_team.win()
            return f"The winner is {first_team.name}."
        elif first_team_sum < second_team_sum:
            second_team.win()
            return f"The winner is {second_team.name}."
        else:
            return "No winner in this game."

    def get_statistics(self):
        result = []
        sorted_teams = sorted(self.teams, key=lambda t: -t.wins)
        result.append(f"Tournament: {self.name}")
        result.append(f"Number of Teams: {len(self.teams)}")
        result.append("Teams:")
        for team in sorted_teams:
            result.append(team.get_statistics())

        return "\n".join(result).strip()