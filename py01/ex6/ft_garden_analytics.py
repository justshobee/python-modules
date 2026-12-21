class Plant:

    def __init__(self, name: str, height: float, age: int, grow: float = 0.0):
        self.name = name
        self.height = height
        self._age = age
        self._grow = grow
        self.grow_calls = 0
        self.age_calls = 0
        self.show_calls = 0

    class StatisticalData():

        def __init__(self, grow: int, age: int, show: int):
            self.__grow = grow
            self.__age = age
            self.__show = show

        def show(self, name: str) -> None:
            print(f"[statistics for {name}]")
            print(f"Stats: {self.__grow} grow,", end="")
            print(f"{self.__age} age, {self.__show} show")

    @staticmethod
    def check_age(age: int) -> None:
        print(f"Is {age} days more than a year? -> ", end="")
        if (age >= 365):
            print(True)
        else:
            print(False)

    @classmethod
    def anonymous(cls) -> None:
        return cls("Unknown plant", 0.00, 0)

    def show(self) -> None:
        self.show_calls += 1
        print(f"{self.name}: {round(self.height, 1)}cm, {self._age} days old")

    def grow(self) -> None:
        self.grow_calls += 1
        self.height += self._grow

    def age(self) -> None:
        self.age_calls += 1
        self._age += 1

    def show_static(self) -> None:
        self.StatisticalData(
            self.grow_calls,
            self.age_calls,
            self.show_calls
            ).show(self.name)


class Flower(Plant):

    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                grow: float,
                color: str
            ):
        super().__init__(name, height, age, grow)
        self.color = color
        self.is_blooming = False

    def bloom(self) -> None:
        self.is_blooming = True

    def grow(self) -> None:
        super().grow()

    def age(self) -> None:
        super().age()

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
        self.shade_calls = 0

    def grow(self) -> None:
        super().grow()

    def age(self) -> None:
        super().age()

    def produce_shade(self) -> None:
        self.shade_calls += 1
        print(f"Tree Oak now produces a shade of {self.height}cm ", end="")
        print(f"long and {round(self.trunk_diameter, 1)}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self.trunk_diameter, 1)}cm")
        self.show_calls += 1

    def show_static(self) -> None:
        super().show_static()
        print(f" {self.shade_calls} shade")


class Seed(Flower):

    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                color: str,
                grow: float,
                nbr_seed: int
            ) -> None:
        super().__init__(name, height, age, grow, color)
        self.nbr_seed = nbr_seed
        self.__seed = 0

    def bloom(self) -> None:
        super().bloom()
        self.__seed += self.nbr_seed

    def grow_age_bloom(self) -> None:
        print(f"[make {self.name} grow, age and bloom]")
        super().grow()
        super().age()
        self.bloom()

    def show(self) -> None:
        super().show()
        print(" Seeds:", self.__seed)

    def show_static(self) -> None:
        super().show_static()


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.check_age(30)
    Plant.check_age(400)
    print()
    print("=== Flower")
    f = Flower("Rose", 1500.00, 1000, 800.00, "Red")
    f.show()
    f.show_static()
    print(f"[asking the {f.name} to grow and bloom]")
    f.bloom()
    f.grow()
    f.show()
    f.show_static()
    print()
    print("=== Tree")
    t = Tree("Oak", 200.00, 356, 5.00)
    t.show()
    t.show_static()
    print(f"[asking the {t.name} to produce shade]")
    t.produce_shade()
    t.show_static()
    print()
    print("=== Seed")
    s = Seed("Sunflower", 80.00, 45, "Yellow", 1.00,  42)
    s.show()
    s.grow_age_bloom()
    s.show()
    s.show_static()
    print()
    print("=== Anonymous")
    an = Plant.anonymous()
    an.show()
    an.show_static()


if __name__ == "__main__":
    ft_garden_analytics()
