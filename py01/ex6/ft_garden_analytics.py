class Plant:

    def __init__(self, name: str, height: float, age: int, grow: float = 0.0):
        self.name = name
        self.height = height
        self._age = age
        self._grow = grow

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self._age} days old")

    def grow(self) -> None:
        self.height += self._grow

    def age(self) -> None:
        self._age += 1

    @staticmethod
    def check_age(age: int) -> None:
        print(f"Is {age} days more than a year? -> ", end="")
        if (age >= 365):
            print(True)
        else:
            print(False)

    @classmethod
    def anonymous(cls):
        return cls("anonymous", 0.00, 0)

class Flower(Plant):
    is_blooming = False

    def __init__(self,
                name: str,
                height: float,
                age: int,
                grow: float,
                color: str
            ):
        super().__init__(name, height, age, grow)
        self.color = color

    class StatisticalData:
        def grow(self):
            pass
        def age(self):
            pass
        def show(self):
            pass
        pass
    def bloom(self) -> None:
        self.is_blooming = True
        print("[asking the rose to bloom]")

    def show(self) -> None:
        super().show()
        print(f" color: {self.color}")
        if (self.is_blooming is True):
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float
    ):
        super().__init__(name, height, age, 0)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(f"Tree Oak now produces a shade of {self.height}cm ", end="")
        print(f"long and {round(self.trunk_diameter, 1)}cm wide.")

    def show(self):
        super().show()
        print(f" Trunk diameter: {round(self.trunk_diameter, 1)}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        grow: float,
        harvest_season: str,
        nutritional_value: int,
        grow_days: int
    ):
        super().__init__(name, height, age, grow)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        self.grow_days = grow_days

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow_age(self) -> None:
        print(f"[make tomato grow and age for {self.grow_days} days")
        for i in range(self.grow_days):
            super().grow()
            super().age()
            self.nutritional_value += 1


class Seed(Flower):
    seed = 0

    def bloom(self):
        super().bloom()
        self.seed += 1

    def show(self) -> None:
        super().show()
        print(" Seeds:", self.seed)


p = Plant.anonymous()
p.show()
