class Plant:
    def __init__(self, name: str, height: float, age: int, grow: float = 0.0):
        self.name = name
        self.height = height
        self.__age = age
        self.__grow = grow

    def set_height(self, height: float) -> None:
        if (height < 0):
            self.__height = 0
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.__height = height
            print(f"Height updated: {round(self.__height, 1)}cm")

    def set_age(self, age: int) -> None:
        self.__age = 0
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self.__age = age
            print(f"Age updated: {self.__age} days")

    def get_height(self) -> float:
        return (round(self.__height, 1))

    def get_age(self) -> int:
        return (self.__age)

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.__age} days old")

    def grow(self) -> None:
        self.height += self.__grow

    def age(self) -> None:
        self.__age += 1


class Flower(Plant):
    is_blooming = False

    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age, 0)
        self.color = color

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
    ) -> None:
        super().__init__(name, height, age, 0)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(f"Tree Oak now produces a shade of {self.height}cm ", end="")
        print(f"long and {round(self.trunk_diameter, 1)}cm wide.")

    def show(self) -> None:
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
    ) -> None:
        super().__init__(name, height, age, grow)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        self.grow_days = grow_days

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow__age(self) -> None:
        print(f"[make tomato grow and age for {self.grow_days} days")
        for i in range(self.grow_days):
            super().grow()
            super().age()
            self.nutritional_value += 1


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    f = Flower("Rose", 15.00, 10, "Red")
    f.show()
    f.bloom()
    f.show()
    print()
    print("=== Tree")
    t = Tree("Oak", 200.00, 365, 5.00)
    t.show()
    t.produce_shade()
    print()
    print("=== Vegetable")
    v = Vegetable("Tomato", 5.0, 10, 2.1, "april", 0, 20)
    v.show()
    v.grow__age()
    v.show()
