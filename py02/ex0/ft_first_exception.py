def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    return int(temp_str)


def check_temperature(value: str) -> None:
    try:
        print(f"Temperature is now {input_temperature(value)}°C")
    except Exception:
        print("Caught input_temperature error: ", end="")
        print(f"invalid literal for int() with base 10: '{value}'")


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    check_temperature("25")
    print()
    check_temperature("fwef")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
