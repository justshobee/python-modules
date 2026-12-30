from typing import Generator
import random as rand


def gen_event() -> Generator[tuple[str, str], None, None]:
    players: list[str] = [
        "yassine",
        "amine",
        "salma",
        "hamza",
        "khadija",
        "mehdi",
        "imane",
        "anas",
        "zineb",
        "ayoub",
    ]
    actions: list[str] = [
        "code",
        "debug",
        "push",
        "evaluate",
        "compile",
        "segfault",
        "norminette",
        "sleep in cluster",
        "drink coffee",
        "fail exam",
    ]
    while True:
        player: str = rand.choice(players)
        action: str = rand.choice(actions)
        event: tuple[str, str] = (player, action)
        yield event


def consume_event(
    events: list[tuple[str, str]],
) -> Generator[list[tuple[str, str]], None, None]:

    while events:
        event: tuple[str, str] = rand.choice(events)
        print(f"Got event from list: {event}")
        events.remove(event)
        print(f"Remains in list: {events}")
        yield events


def ft_data_stream() -> None:
    event: Generator[tuple[str, str], None, None] = gen_event()
    for n in range(1000):
        ev: tuple[str, str] = next(event)
        print(f"Event {n}: Player {ev[0]} did action {ev[1]}")

    list_events: list[tuple[str, str]] = list()
    i = 0
    while i < 10:
        ev = next(event)
        list_events.append(ev)
        i += 1

    print(f"Built list of 10 events: {list_events}")

    c_event: Generator[list[tuple[str, str]], None, None] = (
        consume_event(list_events)
    )
    check_list = next(c_event)
    while len(check_list):
        check_list = next(c_event)


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    ft_data_stream()
