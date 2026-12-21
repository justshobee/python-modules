#!/usr/bin/env python3
"""Tester for Exercise 1: ft_garden_data (Garden Data Organizer)."""

from __future__ import annotations

import inspect
import sys

from common import (Tester, capture, check_import_silent, check_program_runs,
                    has_main_guard, load_module, locate, make_plant,
                    parse_all_plants, parse_plant, same, static_checks)


def main() -> int:
    t = Tester("Exercise 1 - ft_garden_data", sys.argv[1])
    path = locate(t, "ex1", "ft_garden_data.py")
    if path is None:
        return t.finish()

    tree = static_checks(t, path, {"print"})
    if tree is None:
        return t.finish()
    t.soft(has_main_guard(tree), 'demo is under if __name__ == "__main__":')
    check_import_silent(t, path, required=False)

    run = check_program_runs(t, path)
    if run is not None:
        t.section("Output of the program")
        plants = parse_all_plants(run.out)
        t.check(len(plants) >= 3, "at least 3 plants displayed "
                "('Name: 25cm, 30 days old')", run.out)
        names = {p[0].lower() for p in plants}
        t.check(len(names) >= 3, "the plants are 3 different ones",
                ", ".join(sorted(names)))
        first = run.out.strip().splitlines()[0] if run.out.strip() else ""
        t.soft(first.startswith("==="), "header like "
               "'=== Garden Plant Registry ==='")

    t.section("The Plant class")
    module = load_module(t, path)
    if module is None:
        return t.finish()
    cls = getattr(module, "Plant", None)
    if not t.check(inspect.isclass(cls), "class Plant exists (PascalCase)"):
        return t.finish()
    t.check(callable(getattr(cls, "show", None)),
            "Plant has a show() method")

    plant = make_plant(cls, "Rose", 25.0, 30)
    other = make_plant(cls, "Cactus", 15.0, 120)
    if plant is None or other is None:
        t.info("could not build a Plant automatically (attribute names are "
               "free in this exercise), behaviour tests skipped")
        return t.finish()

    _, out, exc = capture(plant.show)
    t.check(exc is None, "show() runs without error", repr(exc))
    t.check(out.strip(), "show() prints the plant information "
            "(it must display, not return)")
    parsed = parse_plant(out)
    t.check(parsed is not None and parsed[0] == "Rose"
            and same(parsed[1], 25.0) and parsed[2] == 30,
            "show() prints 'Rose: 25cm, 30 days old'", out)
    parsed2 = parse_plant(capture(other.show)[1])
    again = parse_plant(capture(plant.show)[1])
    t.check(parsed2 is not None and parsed2[0] == "Cactus"
            and again is not None and again[0] == "Rose",
            "each instance keeps its own data (no shared state)")
    return t.finish()


if __name__ == "__main__":
    sys.exit(main())
