#!/usr/bin/env python3
"""Tester for Exercise 3: ft_plant_factory (Plant Factory)."""

from __future__ import annotations

import inspect
import sys

from common import (Tester, build, call_flex, capture, check_import_silent,
                    check_program_runs, has_main_guard, load_module, locate,
                    parse_all_plants, parse_plant, same, snapshot,
                    static_checks)


def check_output(t: Tester, out: str) -> None:
    t.section("Output of the factory")
    plants = parse_all_plants(out)
    t.check(len(plants) >= 5, "at least 5 plants displayed "
            f"(found {len(plants)})", out)
    names = {p[0].lower() for p in plants}
    t.check(len(names) >= 5, "5 different plants", ", ".join(sorted(names)))
    heights = {p[1] for p in plants}
    ages = {p[2] for p in plants}
    t.check(len(heights) >= 3 and len(ages) >= 3,
            "plants have varying heights and ages")
    lines = [ln for ln in out.splitlines() if ln.strip()]
    t.soft(sum(ln.lstrip().startswith("Created:") for ln in lines) >= 5,
           "lines look like 'Created: Rose: 25.0cm, 30 days old'")


def check_class(t: Tester, cls: type) -> None:
    t.section("Plant is created ready to use")
    plant = build(cls, [("Rose", 25.0, 30)])
    if not t.check(plant is not None,
                   'Plant("Rose", 25.0, 30) works '
                   "(name, height, age given at creation)"):
        return
    _, out, exc = capture(plant.show)
    parsed = parse_plant(out)
    t.check(exc is None and parsed is not None and parsed[0] == "Rose"
            and same(parsed[1], 25.0) and parsed[2] == 30,
            "show() displays the values given to the constructor "
            "('Rose: 25.0cm, 30 days old')", out)
    t.check(callable(getattr(plant, "grow", None))
            and callable(getattr(plant, "age", None)),
            "grow() and age() are still available")
    before = snapshot(plant)
    call_flex(plant.grow)
    call_flex(plant.age)
    after = snapshot(plant)
    t.check(before is not None and after is not None
            and after[1] > before[1] and after[2] == before[2] + 1,
            "the new plant can grow() and age() immediately",
            f"{before} -> {after}")

    first = build(cls, [("Alpha", 10.0, 1)])
    second = build(cls, [("Beta", 20.0, 2)])
    if first is None or second is None:
        t.fail("several plants can be created")
        return
    call_flex(first.grow)
    a_now = snapshot(first)
    b_now = snapshot(second)
    t.check(b_now is not None and b_now[0] == "Beta"
            and same(b_now[1], 20.0) and b_now[2] == 2
            and a_now is not None and a_now[0] == "Alpha",
            "plants are independent (growing one does not change another)",
            f"{a_now} / {b_now}")


def main() -> int:
    t = Tester("Exercise 3 - ft_plant_factory", sys.argv[1])
    path = locate(t, "ex3", "ft_plant_factory.py")
    if path is None:
        return t.finish()
    tree = static_checks(t, path, {"print", "range", "round"})
    if tree is None:
        return t.finish()
    t.soft(has_main_guard(tree), 'demo is under if __name__ == "__main__":')
    check_import_silent(t, path, required=False)
    run = check_program_runs(t, path)
    if run is not None:
        check_output(t, run.out)
    module = load_module(t, path)
    if module is not None:
        cls = getattr(module, "Plant", None)
        if t.check(inspect.isclass(cls), "class Plant exists"):
            check_class(t, cls)
    return t.finish()


if __name__ == "__main__":
    sys.exit(main())
