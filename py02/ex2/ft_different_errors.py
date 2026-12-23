def garden_operations(operation_number: int) -> None:
    print(f"Testing operation {operation_number}...")
    if operation_number == 0:
        data = "abc"
        try:
            print(int(data))
        except Exception:
            raise ValueError(
                f"invalid literal for int() with base 10: '{data}'"
            )
    elif operation_number == 1:
        a = 1337
        b = 0
        try:
            print(a / b)
        except Exception:
            raise ZeroDivisionError("division by zero")
    elif operation_number == 2:
        filename = "/non/existent/file"
        try:
            file = open(filename)
            print(file)
        except Exception:
            raise FileNotFoundError(
                f"[Errno 2] No such file or directory: {filename}"
            )
    elif operation_number == 3:
        try:
            print("hello" + 1337)
        except Exception:
            raise TypeError('can only concatenate str (not "int") to str')
    else:
        print("Operation completed successfully")


def test_error_types() -> None:
    for i in range(5):
        try:
            garden_operations(i)
        except ValueError as err:
            print("Caught ValueError: ", end="")
            print(err)
        except ZeroDivisionError as err:
            print("Caught ZeroDivisionError: ", end="")
            print(err)
        except FileNotFoundError as err:
            print("Caught FileNotFoundError: ", end="")
            print(err)
        except TypeError as err:
            print("Caught TypeError: ", end="")
            print(err)
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
