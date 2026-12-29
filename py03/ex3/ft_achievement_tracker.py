import random as rand


def gen_player_achievements() -> set[str]:
    achievements: list[str] = [
        "All work and no play makes Jack a dull boy",
        "Attendee",
        "Bonus Hunter",
        "Code Explorer",
        "Curious wanderer",
        "Home is where the code is",
        "I have no idea what I'm doing",
        "I'm reliable !",
        "Rigorous Basterd",
        "Welcome, Cadet !",
        "A higher state of Consciousness",
        "Around The World",
        "Awake",
        "Business Angel",
        "Corewar Champion",
        "Film buff",
        "Hackerman",
        "I found the answer",
        "I found the bug!",
        "I got hit by a bike",
        "Low Level Master",
        "Make it rain",
        "Pioneer",
        "Pixelation",
        "Relentless Tester",
        "Serial examiner",
        "Shellcode for dummies",
        "Sleep is for the weak",
        "Worldbuilder",
        "Writer's soul",
    ]
    player_achievements: set[str] = set()
    rand_nbr_ach: int = rand.randint(1, 10)
    i: int = 0
    while i < rand_nbr_ach:
        randint = rand.randint(0, 29)
        player_achievements.add(achievements[randint])
        i += 1
    return player_achievements


def ft_print_set(player_achievements: set[str], msg: str) -> None:
    print(f"{msg}", player_achievements)


def ft_achievement_tracker() -> None:
    players_name: list[str] = [
        "Mohammed",
        "Brahim",
        "Aymen",
        "Shobee",
        "Tesla",
    ]
    players: list[set[str]] = [
        gen_player_achievements(),
        gen_player_achievements(),
        gen_player_achievements(),
        gen_player_achievements(),
        gen_player_achievements(),
    ]
    i: int = 0
    while i < len(players_name):
        ft_print_set(players[i], f"Player {players_name[i]}:")
        i += 1
    print()

    distinct_achievements: set[str] = set()
    for p in players:
        distinct_achievements = distinct_achievements.union(p)  # |
    ft_print_set(distinct_achievements, "All distinct achievements:")
    print()

    common_achievements: set[str] = players[0]
    i = 1
    while i < len(players):
        common_achievements = common_achievements.intersection(players[i])  # &
        i += 1

    ft_print_set(common_achievements, "Common achievements:")
    print()

    players_diff: list[set[str]] = []

    i = 0
    while i < len(players_name):
        others: set[str] = set()
        j = 0
        while j < len(players_name):
            if i != j:
                others = others.union(players[j])
            j += 1
        players_diff.append(players[i].difference(others))  # -
        i += 1
    i = 0
    while i < len(players_name):
        ft_print_set(players_diff[i], f"Only {players_name[i]} has:")
        i += 1

    print()
    players_miss: list[set[str]] = []
    i = 0
    while i < len(players_name):
        others = set()
        j = 0
        while j < len(players_name):
            if i != j:
                others = others.union(players[j])
            j += 1
        players_miss.append(others.difference(players[i]))  # -
        i += 1
    i = 0
    while i < len(players_name):
        ft_print_set(players_miss[i], f"{players_name[i]} is missing")
        i += 1


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    print()
    ft_achievement_tracker()
