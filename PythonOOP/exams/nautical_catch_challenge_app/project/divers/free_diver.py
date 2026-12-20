from project.divers.base_diver import BaseDiver

class FreeDiver(BaseDiver):
    OXYGEN_LEVEL = 120

    def __init__(self, name):
        super().__init__(name, self.OXYGEN_LEVEL)

    def miss(self, time_to_catch: int):
        try:
            self.oxygen_level -= time_to_catch * 0.60

            rounded_value = round(self.oxygen_level)
            self.oxygen_level = rounded_value
        except:
            self.oxygen_level = 0

    def renew_oxy(self):
        self.oxygen_level = self.OXYGEN_LEVEL
