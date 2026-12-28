import random as rand


def gen_player_achievements() -> set[str]:
    achievements: list[str] = [
        "Crafting Genius",
        "World Savior",
        "Master Explorer",
        "Collector Supreme",
        "Untouchable",
        "Boss Slayer",
        "Strategist",
        "Unstoppable",
        "Speed Runner",
        "Survivor",
        "Treasure Hunter",
        "First Steps",
        "Sharp Mind",
        "Hidden Path Finder",
        "Dragon Tamer",
        "Night Owl",
        "Sharpshooter",
        "Potion Master",
        "Silent Assassin",
        "Iron Defender",
        "Legendary Looter",
        "Combo King",
        "Puzzle Solver",
        "Monster Hunter",
        "Flawless Victory",
        "Team Player",
        "Lone Wolf",
        "Map Completionist",
        "Arena Champion",
        "Rising Star",
    ]
    player_achievements: set[str] = set()
    rand_nbr_ach: int = rand.randint(1, 16)
    i = 0
    while i < rand_nbr_ach:
        randint = rand.randint(1, 5)
        player_achievements.add(achievements[randint])
        i += 1
    return player_achievements


def ft_print_set(player_achievements: set[str], msg: str) -> None:
    print(f"{msg}", player_achievements)


players_name: list[str] = ["Mohammed", "Brahim", "Aymen", "Shobee", "Tesla"]
players: list[set[str]] = [
    gen_player_achievements(),
    gen_player_achievements(),
    gen_player_achievements(),
    gen_player_achievements(),
    gen_player_achievements()
]
i = 0
while i < len(players_name):
    ft_print_set(players[i], f"Player {players_name[i]}:")
    i += 1
print()

distinct_achievements: set[str] = set()
for p in players:
    distinct_achievements = distinct_achievements.union(p)
ft_print_set(distinct_achievements, "All distinct achievements:")
print()

common_achievements: set[str] = players[0]
i = 1
while i < len(players):
    common_achievements = common_achievements & players[i]
    i += 1

ft_print_set(distinct_achievements, "Common achievements:")
print()

players_diff: list[set[str]] = [set(), set(), set(), set(), set()]
i = 0
while (i < len(players_name)):
    j = i + 1
    while (j < len(players_name)):
        players_diff[i] = players[i] - (players[j])
        j += 1
    i += 1
i = 0
while i < len(players_name):
    ft_print_set(players_diff[i], f"Only {players_name[i]} has:")
    i += 1
# print(gen_player_achievements())
# print(gen_player_achievements())
# print(set())
