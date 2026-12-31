import sys


def game(scores: list[int]) -> None:
    print(" Scores processed :", scores)
    print("----------------------------------------")
    print(f" Total players    : {len(scores)}")
    print(f" Total score      : {sum(scores)}")
    print(f" Average score    : {sum(scores) / len(scores)}")
    print("----------------------------------------")
    print(f" High score       : {max(scores)}")
    print(f" Low score        : {min(scores)}")
    print(f" Score range      : {max(scores) - min(scores)}")


def ft_score_analytics() -> None:
    i: int = 1
    size: int = len(sys.argv)
    lists: list[str] = sys.argv
    scores: list[int] = []
    while i < size:
        try:
            scores.append(int(lists[i]))
        except ValueError:
            print(f" Invalid parameter: '{lists[i]}'")
            print("----------------------------------------")

        i += 1
    if len(scores) > 0:
        game(scores)
    else:
        print("No scores provided.", end=" ")
        print("Usage: python3 ft_score_analytics.py <score1> <score2> ...")


if __name__ == "__main__":
    print("========================================")
    print("       PLAYER SCORE ANALYTICS       ")
    print("========================================")
    ft_score_analytics()
    print("========================================")
