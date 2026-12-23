class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def garden_err():
    raise GardenError("")


def plant_err():
    raise PlantError("The tomato plant is wilting!")


def water_err():
    raise WaterError("Not enough water in the tank!")


def catch_custom_errors() -> None:
    print("Testing PlantError...")
    try:
        plant_err()
        water_err()
    except PlantError as err:
        print("Caught PlantError: ", end="")
        print(err)
    print()
    print("Testing WaterError...")
    try:
        water_err()
    except WaterError as err:
        print("Caught WaterError: ", end="")
        print(err)


def catch_garden_errors() -> None:
    print("Testing catching all garden errors...")
    try:
        plant_err()
        water_err()
    except PlantError as err:
        print("Caught GardenError: ", end="")
        print(err)
    try:
        water_err()
    except WaterError as err:
        print("Caught GardenError: ", end="")
        print(err)


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print()
    catch_custom_errors()
    print()
    catch_garden_errors()
    print()
    print("All custom error types work correctly!")
