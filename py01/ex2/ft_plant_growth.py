class Plant:
    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                grow: float
            ) -> None:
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


def ft_plant_growth(plant: Plant) -> None:
    plant.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant.grow()
        plant.age()
        plant.show()


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    name = "Rose"
    height = 25.00
    age = 30
    grow = 0.2
    p1 = Plant(name, height, age, grow)
    ft_plant_growth(p1)
    print(f"Growth this week: {round(p1.height - height, 1)}cm ")
