class dictionary_iter:
    def __init__(self, dictionary: dict):
        self.dictionary: dict = dictionary
        self.counter = -1

    def __iter__(self):
        return self

    def __next__(self):
        if self.counter < len(self.dictionary) - 1:
            self.counter += 1
            key, value = list(self.dictionary.items())[self.counter]
            return key, value
        raise StopIteration

result = dictionary_iter({1: "1", 2: "2"})
for x in result:
    print(x)
print("==============================")
result = dictionary_iter({"name": "Peter", "age": 24})
for x in result:
    print(x)