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
        self.__grow_calls = 0
        self.__age_calls = 0
        self.__show_calls = 0


    def bloom(self) -> int:
        self.is_blooming = True
        print("[asking the rose to bloom]")
        return (42)

    class StatisticalData():

        def __init__(self, grow: int, age: int, show: int):
            self.__grow = grow
            self.__age = age
            self.__show = show

        def grow(self) -> int:
            self.__grow += 1
            return (self.__grow)

        def age(self) -> None:
            self.__age += 1
            return (self.__age)

        def show(self, name: str) -> None:
            self.__show += 1
            print(f"[statistics for {name}]")
            print(f"Stats: {self.__grow} grow,", end="")
            print(f"{self.__age} age, {self.__show} show")
            return (self.__show)

    def grow(self) -> None:
        self.__grow_calls +=self.StatisticalData(self.__grow_calls,
                            self.__age_calls,
                            self.__show_calls).grow()
        super().grow()

    def age(self) -> None:
        self.__age_calls += self.StatisticalData(self.__grow_calls,
                                self.__age_calls,
                                self.__show_calls).age()
        super().age()

    def show(self) -> None:
        super().show()
        print(f" color: {self.color}")
        if (self.is_blooming is True):
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")
        self.__show_calls +=self.StatisticalData(self.__grow_calls,
                                self.__age_calls,
                                self.__show_calls).show(self.name)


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
        self.__grow_calls = 0
        self.__age_calls = 0
        self.__show_calls = 0
        self.__shade_calls = 0
    class StatisticalData:

        def __init__(self, grow: int, age: int, show: int, shade: int):
            self.__grow = grow
            self.__age = age
            self.__show = show
            self.__shade = shade

        def grow(self) -> int:
            self.__grow += 1
            return (self.__grow)

        def age(self) -> int:
            self.__age += 1
            return (self.__age)

        def produce_shade(self) -> int:
            self.__shade += 1
            return (self.__shade)

        def show(self) -> int:
            self.__show += 1
            print(f"Stats: {self.__grow} grow,", end="")
            print(f"{self.__age} age, {self.__show} show")
            print(f" {self.__shade} shade")
            return (self.__show)

    def grow(self) -> None:
        self.__grow_calls += self.StatisticalData(self.__grow_calls,
                            self.__age_calls,
                            self.__show_calls,
                            self.__shade_calls).grow()
        super().grow()

    def age(self) -> None:
        self.__age_calls += self.StatisticalData(self.__grow_calls,
                                self.__age_calls,
                                self.__show_calls,
                                self.__shade_calls).age()
        super().age()


    def produce_shade(self) -> None:
        self.__shade_calls += self.StatisticalData(self.__grow_calls,
                                self.__age_calls,
                                self.__show_calls,
                                self.__shade_calls).produce_shade()
        print("[asking the oak to produce shade]")
        print(f"Tree Oak now produces a shade of {self.height}cm ", end="")
        print(f"long and {round(self.trunk_diameter, 1)}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self.trunk_diameter, 1)}cm")
        print(f"[statistics for {self.name}]")
        self.__show_calls +=self.StatisticalData(self.__grow_calls,
                                self.__age_calls,
                                self.__show_calls,
                                self.__shade_calls).show()


class Seed(Flower):
    seed = 0

    def bloom(self):
        self.seed += super().bloom()

    def show(self) -> None:
        super().show()
        print(" Seeds:", self.seed)


# print("=== Garden statistics ===")
# print("=== Check year-old")
# Plant.check_age(30)
# Plant.check_age(400)
# print()
# print("=== Flower")
# f = Flower("Rose", 15.00, 10, 8.00, "Red")
# f.show()
# print(f"[asking the {f.name} to grow and bloom]")
# f.bloom()
# f.grow()
# f.show()
# print()
print("=== Seed")
# t = Tree("Oak", 200.00, 356, 5.00)
# t.show()
# t.produce_shade()
# t.show()
s = Seed("Sunflower", 80.00, 45, 1.00, "Yellow")
s.show()
s.grow()
s.bloom()
s.grow()
s.show()
