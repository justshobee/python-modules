import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        try:
            x, y, z = text.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        values: list[float] = []
        try:
            for part in (x, y, z):
                values.append(float(part.strip()))
            return (values[0], values[1], values[2])
        except ValueError as err:
            print(f"Error on parameter '{part.strip()}': {err}")


def calc_distance(
    p1: tuple[float, float, float],
    p2: tuple[float, float, float],
) -> float:
    distance: float = math.sqrt(
        (p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2 + (p2[2] - p1[2]) ** 2
    )

    return round(distance, 4)


def ft_coordinate_system() -> None:
    point1: tuple[float, float, float] = (0.0, 0.0, 0)
    print("Get a first set of coordinates")
    point2: tuple[float, float, float] = get_player_pos()
    print()
    print(f"Got a first tuple: {point2}")
    print(f"It includes: X={point2[0]}, Y={point2[1]}, Z={point2[2]}")
    print(f"Distance to center: {calc_distance(point1, point2)}")
    print()
    print("Get a second set of coordinates")
    point1 = point2
    point2 = get_player_pos()
    print(
        "Distance between the 2 sets of coordinates: "
        f"{calc_distance(point1, point2)}"
    )


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    try:
        ft_coordinate_system()
    except Exception:
        print("\n\nInput stopped, exiting.")
