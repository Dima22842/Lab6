class Bildings:
    def __init__(self, name: str, square: float, coast_for_square: float, people: int, gas: str, water: str):
        if gas not in ["yes", "no"] or water not in ["yes", "no"]:
            raise ValueError("Gas and water must be 'yes' or 'no'")
        if people < 0:
            raise ValueError("People can't be negative")
        self.name = name
        self.square = square
        self.coast_for_square = coast_for_square
        self.people = people
        self.gas = gas
        self.water = water

    def get_coast(self):
        return self.square * self.coast_for_square

    def get_status(self):
        return f"Name: {self.name}, Square: {self.square}, Gas: {self.gas}, Water: {self.water}"

    def coast_for_people(self):
        if self.people == 0:
            return 0
        return self.get_coast() / self.people

    def __lt__(self, other):
        if type(self) != type(other):
            raise TypeError(f"Нельзя сравнивать")
        return self.coast_for_people() < other.coast_for_people()


class Village(Bildings):
    def __init__(self, name: str, square: float, coast_for_square: float, people: int, gas: str, water: str, square_out: float):
        super().__init__(name, square, coast_for_square, people, gas, water)
        self.square_out = square_out

    def get_coast(self):
        return super().get_coast() + self.square_out * self.coast_for_square


class Flat(Bildings):
    def __init__(self, name: str, square: float, coast_for_square: float, people: int, gas: str, water: str, floor: int):
        super().__init__(name, square, coast_for_square, people, gas, water)
        if floor < 1 or floor > 9:
            raise ValueError("Floor must be between 1 and 9")
        self.floor = floor

    def get_coast(self):
        if self.floor == 1 or self.floor == 9:
            return super().get_coast()*0.9
        else:
            return super().get_coast()



v1 = Village("Village1", 100, 10, 4, "yes", "yes", 50)
f1 = Flat("Flat1", 50, 20, 2, "no", "yes", 1)
v2 = Village("Village2", 150, 15, 6, "yes", "no", 30)
f2 = Flat("Flat2", 70, 25, 3, "yes", "yes", 5)

for i in [v1, f1, v2, f2]:
    print(i.get_status())
    print("Full coast:", i.get_coast())
    print("Cost per person:", i.coast_for_people())

print("v1 < v2:", v1 < v2)  
print("f1 < f2:", f1 < f2) 

#print(v1 < f1)           
