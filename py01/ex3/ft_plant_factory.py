class Plant:
    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                grow: float = 0.0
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


def ft_plant_factory(plants) -> None:
    for p in plants:
        print("Created: ", end="")
        p.show()


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    plants = [
        Plant("Rose", 25.00, 30),
        Plant("Oak", 200.00, 365),
        Plant("Cactus", 5.00, 90),
        Plant("Sunflower", 80.00, 45),
        Plant("Fern", 15.00, 120)
    ]
    ft_plant_factory(plants)
