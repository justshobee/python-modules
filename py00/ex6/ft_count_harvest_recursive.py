def ft_count_recursive(day):
    if day <= 0:
        return
    ft_count_recursive(day - 1)
    print("Day : ", day)


def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))
    ft_count_recursive(day)
    print("Harvest time!")
