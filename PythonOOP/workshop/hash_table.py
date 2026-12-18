from typing import NamedTuple, Any

class Pair(NamedTuple):
    key: Any
    value: Any

class Deleted:
    pass

class HashTable:
    DELETED = Deleted()

    def __init__(self, capacity=4):
        self.capacity = capacity
        self._array: list[Pair | Deleted | None] = [None] * self.capacity

    @property
    def capacity(self):
        return self.__capacity
    
    @capacity.setter
    def capacity(self, value):
        if value < 1:
            raise ValueError("Capacity must be greater than 0")
        self.__capacity = value
        
    @property
    def _keys(self):
        return {pair.key for pair in self.array}
    
    @property
    def _values(self):
        return [pair.value for pair in self.array]

    def keys(self):
        return self._keys

    def values(self):
        return self._values
        
    @property
    def array(self):
        return {pair for pair in self._array if pair not in (None, self.DELETED)}

    def hash(self, key):
        return hash(key) % self.capacity

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def add(self, key, value):
        self[key] = value

    def pop(self, key, default=None):
        try:
            value = self[key]
            del self[key]
            return value
        except KeyError:
            if default is not None:
                return default
            raise

    def __setitem__(self, key, value):
        for index, pair in self._linear_probing(key):
            if pair is self.DELETED:
                continue
            if pair is None or pair.key == key:
                self._array[index] = Pair(key, value)
                break
        else:
            self._resize()
            self[key] = value

    def __getitem__(self, key):
        for _, pair in self._linear_probing(key):
            if pair is None:
                raise KeyError(key)
            if pair is self.DELETED:
                continue
            if pair.key == key:
                return pair.value
        raise KeyError(key)

    def __len__(self):
        return len(self.array)

    def __contains__(self, key):
        try:
            self[key]
        except KeyError:
            return False
        else:
            return True

    def __iter__(self):
        yield from self._keys

    def __delitem__(self, key):
        for index, pair in self._linear_probing(key):
            if pair is None:
                raise KeyError(key)
            if pair is self.DELETED:
                continue
            if pair.key == key:
                self._array[index] = self.DELETED
                break
        else:
            KeyError(key)

    def __str__(self):
        pairs = []
        for key, value in self.array:
            pairs.append(f"{key!r}: {value}")
        return "{" + ", ".join(pairs) + "}"

    def _linear_probing(self, key):
        index = self.hash(key)
        for _ in range(0, self.capacity):
            yield index, self._array[index]
            index = (index + 1) % self.capacity

    def _resize(self):
        copy = HashTable(capacity=self.capacity * 2)
        for key, value in self.array:
            copy[key] = value
        self.capacity = copy.capacity
        self._array = copy._array

table = HashTable(2)

table["name"] = "Peter"
table["age"] = 25

print(table)
print(table.get("name"))
print(table["age"])
print(len(table))

print("name" in table)

for el in table:
    print(el)

del table["age"]
print()