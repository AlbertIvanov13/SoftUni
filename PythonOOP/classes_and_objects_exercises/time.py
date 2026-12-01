class Time:
    max_hours = 23
    max_minutes = 59
    max_seconds = 59

    def __init__(self, hours: int, minutes: int, seconds: int):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def set_time(self, hours: int, minutes: int, seconds: int):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def get_time(self) -> str:
        if len(str(self.hours)) == 1:
            self.hours = f"0{self.hours}"
        if len(str(self.minutes)) == 1:
            self.minutes = f"0{self.minutes}"
        if len(str(self.seconds)) == 1:
            self.seconds = f"0{self.seconds}"
        return f"{self.hours}:{self.minutes}:{self.seconds}"

    def next_second(self):
        if self.seconds + 1 > Time.max_seconds:
            self.seconds = 0
            if self.minutes + 1 > Time.max_minutes:
                self.minutes = 0
                if self.hours + 1 > Time.max_hours:
                    self.hours = 0
                else:
                    self.hours += 1
            else:
                self.minutes += 1
        else:
            self.seconds += 1
        return self.get_time()

time = Time(23, 59, 59)
print(time.next_second())