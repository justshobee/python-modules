import random as rand


def ft_data_alchemist() -> None:
    players: list[str] = [
        "Yassine",
        "amine",
        "salma",
        "hamza",
        "khadija",
        "mehdi",
        "imane",
        "anas",
        "zineb",
        "Ayoub",
    ]

    print(f"Initial list of players: {players}")

    cap_players: list[str] = [p.capitalize() for p in players]
    print(f"New list with all names capitalized: {cap_players}")

    cap_players_n: list[str] = [
        p for p in players if p and p == p.capitalize()
    ]
    print(f"New list of capitalized names only: {cap_players_n}")

    print()
    scores: dict[str, int] = {k: rand.randint(50, 500) for k in cap_players}
    print(f"Score dict: {scores}")

    avg_score: float = sum(scores.values()) / len(scores) if scores else 0.0
    print(f"Score average is {round(avg_score, 2)}")
    h_scores: dict[str, int] = {
        k: v for k, v in scores.items() if v > avg_score
    }
    print(f"High scores: {h_scores}")


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    ft_data_alchemist()
