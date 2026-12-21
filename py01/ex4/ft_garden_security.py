class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.__height = height
        self.__age = age

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.__height = height
            print(f"Height updated: {round(self.__height, 1)}cm")

    def set_age(self, age: int) -> None:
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
        print(f"{self.name}: {self.get_height()}cm, {self.get_age()} days old")


def create_plant(name: str, height: float, age: int) -> Plant:
    plant = Plant(name, height, age)
    print("Plant created: ", end="")
    plant.show()
    return (plant)


def get_plant(plant: Plant) -> None:
    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    print("=== Garden Security System ===")
    p1 = create_plant("Rose", 15.00, 10)
    print("")
    p1.set_height(25.00)
    p1.set_age(30)
    print("")
    p1.set_height(-55.00)
    p1.set_age(-40)
    print("")
    get_plant(p1)
