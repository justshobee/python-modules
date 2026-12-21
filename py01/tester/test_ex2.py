#!/usr/bin/env python3
"""Tester for Exercise 2: ft_plant_growth (Plant Growth Simulator)."""

from __future__ import annotations

import inspect
import re
import sys

from common import (NUM, Tester, call_flex, check_import_silent,
                    check_program_runs, has_main_guard, load_module, locate,
                    make_plant, parse_all_plants, same, snapshot,
                    static_checks)


def check_output(t: Tester, out: str) -> None:
    t.section("Output of the week simulation")
    plants = parse_all_plants(out)
    if not t.check(len(plants) >= 8, "initial state + 7 days are displayed "
                   f"(found {len(plants)} plant lines)", out):
        return
    heights = [p[1] for p in plants[:8]]
    ages = [p[2] for p in plants[:8]]
    t.check(all(b - a == 1 for a, b in zip(ages, ages[1:])),
            "age goes up by exactly 1 day at each step", str(ages))
    t.check(all(b >= a for a, b in zip(heights, heights[1:]))
            and heights[-1] > heights[0],
            "height never decreases and the plant grew over the week",
            str(heights))
    t.soft(len(re.findall(r"=== Day \d+ ===", out)) == 7,
           "seven '=== Day N ===' separators")
    match = re.search(r"week\D*?(" + NUM + ")", out, re.IGNORECASE)
    if t.check(match, "a total growth for the week is displayed "
               "('Growth this week: 5.6cm')"):
        shown = float(match.group(1))
        real = heights[-1] - heights[0]
        t.check(same(shown, real, 0.15),
                f"the displayed growth ({shown}) equals the final height "
                f"minus the start ({real:.1f})")


def check_class(t: Tester, cls: type) -> None:
    t.section("grow() and age() methods")
    t.check(callable(getattr(cls, "grow", None)), "Plant has grow()")
    t.check(callable(getattr(cls, "age", None)), "Plant has age()")
    plant = make_plant(cls, "Rose", 25.0, 30)
    if plant is None or not hasattr(plant, "grow"):
        t.info("could not build a Plant automatically, "
               "behaviour tests skipped")
        return
    start = snapshot(plant)
    if start is None:
        t.fail("show() still prints 'Name: <h>cm, <n> days old'")
        return
    _, _, exc = call_flex(plant.grow)
    t.check(exc is None, "grow() runs without error", repr(exc))
    after_grow = snapshot(plant)
    t.check(after_grow is not None and after_grow[1] > start[1],
            "grow() increases the height",
            f"before {start[1]} -> after {after_grow and after_grow[1]}")
    t.soft(after_grow is not None and after_grow[2] == start[2],
           "grow() alone does not change the age")
    _, _, exc = call_flex(plant.age)
    t.check(exc is None, "age() runs without error", repr(exc))
    after_age = snapshot(plant)
    t.check(after_age is not None and after_grow is not None
            and after_age[2] == after_grow[2] + 1,
            "age() adds one day",
            f"{after_grow and after_grow[2]} -> {after_age and after_age[2]}")
    other = make_plant(cls, "Oak", 100.0, 5)
    if other is not None:
        before = snapshot(other)
        t.check(before is not None and same(before[1], 100.0),
                "a second plant is not affected by the first one growing")


def main() -> int:
    t = Tester("Exercise 2 - ft_plant_growth", sys.argv[1])
    path = locate(t, "ex2", "ft_plant_growth.py")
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
