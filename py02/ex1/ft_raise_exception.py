def input_temperature(temp_str: str) -> int:
    value = int(temp_str)
    return value


def check_temperature(value: str) -> None:
    print(f"Input data is '{value}'")
    try:
        tmp = input_temperature(value)
        if tmp >= 0 and tmp <= 40:
            print(f"Temperature is now {tmp}°C")
        if tmp < 0:
            raise ValueError(f"{tmp}°C is too hot for plants (min 0°C)")
        elif tmp > 40:
            raise ValueError(f"{tmp}°C is too hot for plants (max 40°C)")
        else:
            raise Exception(
                f"invalid literal for int() with base 10: '{value}'"
            )
    except ValueError as err:
        print("Caught input_temperature error: ", end="")
        print(err)
    except Exception as err:
        print("Caught input_temperature error: ", end="")
        print(err)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    check_temperature("25")
    print()
    check_temperature("fwef")
    print()
    check_temperature("100")
    print()
    check_temperature("-50")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
