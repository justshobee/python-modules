class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")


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
