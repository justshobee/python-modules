def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    return int(temp_str)


def test_temperature(value: str) -> None:
    try:
        print(f"Temperature is now {input_temperature(value)}°C")
    except ValueError:
        print("Caught input_temperature error: ", end="")
        print(f"invalid literal for int() with base 10: '{value}'")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature("25")
    print()
    test_temperature("fwef")
    print()
    print("All tests completed - program didn't crash!")
