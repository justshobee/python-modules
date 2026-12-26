import sys


def ft_command_quest() -> None:
    argc = len(sys.argv)
    argv = sys.argv
    print(f"Program name: {argv[0]}")
    if argc == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {argc - 1}")
    i = 1
    while i < argc:
        print(f"Argument {i}: {argv[i]}")
        i += 1
    print(f"Total arguments: {argc}")


if __name__ == "__main__":
    print("=== Command Quest ===")
    ft_command_quest()
