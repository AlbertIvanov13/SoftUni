class sequence_repeat:
    def __init__(self, sequence, number):
        self.sequence = sequence
        self.number = number
        self.counter = -1
        self.temp = self.counter

    def __iter__(self):
        return self

    def __next__(self):
        self.counter += 1
        self.temp += 1
        if self.counter < self.number:
            if self.temp > len(self.sequence) - 1:
                self.temp = 0
            return self.sequence[self.temp]
        raise StopIteration


result = sequence_repeat('abc', 5)
for item in result:
    print(item, end ='')
result = sequence_repeat('I Love Python', 3)
for item in result:
    print(item, end ='')