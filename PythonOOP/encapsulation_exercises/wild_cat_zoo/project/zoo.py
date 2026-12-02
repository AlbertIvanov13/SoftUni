from project.animal import Animal
from project.worker import Worker

class Zoo:
    def __init__(self, name: str, budget: int, animal_capacity: int, workers_capacity: int):
        self.name = name
        self.__budget = budget
        self.__animal_capacity = animal_capacity
        self.__workers_capacity = workers_capacity
        self.animals: list[Animal] = []
        self.workers: list[Worker] = []

    def add_animal(self, animal, price: int):
        if self.__budget >= price and self.__animal_capacity >= len(self.animals) + 1:
            self.animals.append(animal)
            self.__budget -= price
            return f"{animal.name} the {type(animal).__name__} added to the zoo"
        elif self.__animal_capacity >= len(self.animals) + 1:
            return "Not enough budget"
        return "Not enough space for animal"

    def hire_worker(self, worker):
        if self.__workers_capacity >= len(self.workers) + 1:
            self.workers.append(worker)
            return f"{worker.name} the {type(worker).__name__} hired successfully"
        return "Not enough space for worker"

    def fire_worker(self, worker_name: str):
        worker = next((w for w in self.workers if w.name == worker_name), None)
        if worker:
            self.workers.remove(worker)
            return f"{worker_name} fired successfully"
        return f"There is no {worker_name} in the zoo"

    def pay_workers(self):
        salaries = [s.salary for s in self.workers]
        if self.__budget >= sum(salaries):
            self.__budget -= sum(salaries)
            return f"You payed your workers. They are happy. Budget left: {self.__budget}"
        return "You have no budget to pay your workers. They are unhappy"

    def tend_animals(self):
        caring_price = [a.money_for_care for a in self.animals]
        if self.__budget >= sum(caring_price):
            self.__budget -= sum(caring_price)
            return f"You tended all the animals. They are happy. Budget left: {self.__budget}"
        return "You have no budget to tend the animals. They are unhappy."

    def profit(self, amount: int):
        self.__budget += amount

    def animals_status(self):
        result = list()
        result.append(f"You have {len(self.animals)} animals")
        count_of_lions = [a for a in self.animals if type(a).__name__ == "Lion"]
        result.append(f"----- {len(count_of_lions)} Lions:")
        for lion in count_of_lions:
            result.append(lion.__repr__())
        count_of_tigers = [a for a in self.animals if type(a).__name__ ==  "Tiger"]
        result.append(f"----- {len(count_of_tigers)} Tigers:")
        for tiger in count_of_tigers:
            result.append(tiger.__repr__())
        count_of_cheetahs = [a for a in self.animals if type(a).__name__ == "Cheetah"]
        result.append(f"----- {len(count_of_cheetahs)} Cheetahs:")
        for cheetah in count_of_cheetahs:
            result.append(cheetah.__repr__())
        return '\n'.join(result)

    def workers_status(self):
        result = list()
        result.append(f"You have {len(self.workers)} workers")
        count_of_keepers = [w for w in self.workers if type(w).__name__ == "Keeper"]
        result.append(f"----- {len(count_of_keepers)} Keepers:")
        for keeper in count_of_keepers:
            result.append(keeper.__repr__())
        count_of_caretakers = [w for w in self.workers if type(w).__name__ == "Caretaker"]
        result.append(f"----- {len(count_of_caretakers)} Caretakers:")
        for caretaker in count_of_caretakers:
            result.append(caretaker.__repr__())
        count_of_vets = [w for w in self.workers if type(w).__name__ == "Vet"]
        result.append(f"----- {len(count_of_vets)} Vets:")
        for vet in count_of_vets:
            result.append(vet.__repr__())

        return '\n'.join(result)