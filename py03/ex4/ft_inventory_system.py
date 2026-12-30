import sys


def parse_arg() -> dict[str, int]:
    inventory: dict[str, int] = dict()
    argv: list[str] = sys.argv
    i = 1
    while i < len(argv):
        try:
            value: list[str] = argv[i].split(":")
            if len(value) != 2:
                raise Exception(f"Error - invalid parameter '{value[0]}'")
            elif inventory.get(value[0]) is not None:
                raise Exception(f"Redundant item '{value[0]}' - discarding")
            else:
                try:
                    item_name: str = value[0]
                    quantity: int = int(value[1])
                    inventory[item_name] = quantity
                except ValueError:
                    msg: str = (
                        f"Quantity error for '{item_name}': "
                        f"invalid literal for int() with base 10: '{value[1]}'"
                    )
                    raise ValueError(msg)
        except Exception as err:
            print(err)
        except ValueError as err:
            print(err)
        i += 1
    return inventory


def ret_list_key(inventory_dict: dict[str, int]) -> list[str]:
    inventory_list: list[str] = list()
    for key in inventory_dict:
        inventory_list.append(key)
    return inventory_list


def ft_inventory_system() -> None:
    inventory_dict: dict[str, int] = parse_arg()
    print(f"Got inventory: {inventory_dict}")

    inventory_list: list[str] = ret_list_key(inventory_dict)
    print(f"Item list: {inventory_list}")

    sum_val: int = sum(inventory_dict.values())
    print(f"Total quantity of the {len(inventory_dict)}" f" items: {sum_val}")

    min_item: tuple[str, int] | None = None
    max_item: tuple[str, int] | None = None

    for key, val in inventory_dict.items():
        print(f"Item {key} represents {round((val / sum_val) * 100, 1)}%")
        if min_item is None or val < min_item[1]:
            min_item = (key, val)
        if max_item is None or val > max_item[1]:
            max_item = (key, val)

    if min_item is not None and max_item is not None:
        print(f"Item most abundant: {max_item[0]} with quantity {max_item[1]}")
        print(
            f"Item least abundant: {min_item[0]} with quantity {min_item[1]}"
        )

    inventory_dict.update({"magic_item": 1})
    print(f"Updated inventory: {inventory_dict}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    ft_inventory_system()
