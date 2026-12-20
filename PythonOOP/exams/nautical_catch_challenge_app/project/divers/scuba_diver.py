from project.divers.base_diver import BaseDiver

class ScubaDiver(BaseDiver):
    OXYGEN_LEVEL = 540

    def __init__(self, name):
        super().__init__(name, self.OXYGEN_LEVEL)

    def miss(self, time_to_catch: int):
        try:
            self.oxygen_level -= time_to_catch * 0.30

            rounded_value = round(self.oxygen_level)
            self.oxygen_level = rounded_value
        except:
            self.oxygen_level = 0

    def renew_oxy(self):
        self.oxygen_level = self.OXYGEN_LEVEL