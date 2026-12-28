import math


def split_coordinates(l_coordinates: list[str]) -> list[str]:
    i = 0
    while i < len(l_coordinates):
        l_coordinates[i] = l_coordinates[i].strip()
        i += 1
    return l_coordinates


def str_to_float(l_coordinates: list[str]) -> tuple[float, float, float]:
    i: int = 0
    try:
        x: float = float(l_coordinates[i])
        i += 1
        y: float = float(l_coordinates[i])
        i += 1
        z: float = float(l_coordinates[i])
    except Exception:
        msg: str = (
            f"Error on parameter '{l_coordinates[i]}': "
            f"could not convert string to float: '{l_coordinates[i]}'"
        )
        raise ValueError(msg)
    t_coordinates: tuple[float, float, float] = (x, y, z)
    return t_coordinates


def get_player_pos() -> tuple[float, float, float]:
    x = True
    while x is True:
        try:
            coordinates: str = input(
                "Enter new coordinates as floats in format 'x,y,z': "
            )
            l_coordinates: list[str] = coordinates.split(",")
            if len(l_coordinates) == 3:
                l_coordinates = split_coordinates(l_coordinates)
            else:
                raise Exception("Invalid syntax")
            t_coordinates: tuple[float, float, float] = str_to_float(
                l_coordinates
            )
            x = False
        except Exception as err:
            print(err)
        except ValueError as err:
            print(err)
    return t_coordinates


def calc_distance(
    p1: tuple[float, float, float], p2: tuple[float, float, float]
) -> float:
    distance: float = math.sqrt(
        (p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2 + (p2[2] - p1[2]) ** 2
    )
    return round(distance, 4)


def ft_coordinate_system() -> None:
    point1: tuple[float, float, float] = (0.0, 0.0, 0)
    point2: tuple[float, float, float] = get_player_pos()
    print()
    print(f"Got a first tuple: {point2}")
    print(f"It includes: X={point2[0]}, Y={point2[1]}, Z={point2[2]}")
    print(f"Distance to center: {calc_distance(point1, point2)}")
    print()
    print("Get a second set of coordinates")
    point1 = point2
    point2 = get_player_pos()
    print(f"Distance to center: {calc_distance(point1, point2)}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    ft_coordinate_system()
