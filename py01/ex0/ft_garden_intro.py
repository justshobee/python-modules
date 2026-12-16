#!/usr/bin/env python3

def ft_garden_intro(name: str, height: int, age: int) -> None:
    print("=== Welcome to My Garden ===")
    print(f"Plant : {name}")
    print(f"Height : {height}cm")
    print(f"Age : {age} days")
    print("=== End of Program ===")


name = "Rose"
height = 25
age = 30

if __name__ == "__main__":
    ft_garden_intro(name, height, age)
