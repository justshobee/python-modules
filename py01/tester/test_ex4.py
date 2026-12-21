#!/usr/bin/env python3
"""Tester for Exercise 4: ft_garden_security (Garden Security System)."""

from __future__ import annotations

import inspect
import re
import sys
from typing import Any

from common import (Tester, build, capture, check_import_silent,
                    check_program_runs, has_main_guard, load_module, locate,
                    parse_plant, same, static_checks)


def check_output(t: Tester, out: str) -> None:
    t.section("Output of the program")
    low = out.lower()
    t.check("error" in low, "error messages are displayed", out)
    t.soft(low.count("error") >= 2,
           "one error for the height and one for the age")
    t.soft("rejected" in low, "'... update rejected' lines like the example")


def check_encapsulation(t: Tester, plant: Any) -> None:
    t.section("Encapsulation (protected convention, not mangling)")
    attrs = list(vars(plant))
    mangled = [a for a in attrs if re.match(r"^_[A-Za-z]\w*?__\w+", a)]
    t.check(not mangled, "no name mangling (no self.__attr)",
            ", ".join(mangled))
    public = [a for a in attrs if not a.startswith("_")]
    sensitive = [a for a in public if re.search("height|age", a.lower())]
    t.check(not sensitive, "height and age attributes are protected "
            "(_height, _age)", "public: " + ", ".join(sensitive))
    others = [a for a in public if a not in sensitive]
    t.soft(not others, "other attributes are protected too",
           "public: " + ", ".join(others))
    t.soft(any(a.startswith("_") and not a.startswith("__") for a in attrs),
           "at least one attribute uses a single leading underscore",
           "attributes: " + ", ".join(attrs))


def check_class(t: Tester, cls: type) -> None:
    t.section("Getters / setters / validation")
    plant = build(cls, [("Rose", 15.0, 10)])
    if not t.check(plant is not None, 'Plant("Rose", 15.0, 10) works'):
        return
    missing = [m for m in ("set_height", "set_age", "get_height", "get_age")
               if not callable(getattr(plant, m, None))]
    if not t.check(not missing, "set_height, set_age, get_height, get_age "
                   "exist", "missing: " + ", ".join(missing)):
        return
    t.check(same(plant.get_height(), 15.0) and plant.get_age() == 10,
            "getters return the values given at creation")
    _, _, exc = capture(plant.set_height, 25)
    t.check(exc is None and same(plant.get_height(), 25), "set_height(25) "
            "updates the height", repr(exc))
    _, _, exc = capture(plant.set_age, 30)
    t.check(exc is None and plant.get_age() == 30,
            "set_age(30) updates the age", repr(exc))

    _, out, exc = capture(plant.set_height, -5)
    t.check(exc is None, "set_height(-5) does not crash", repr(exc))
    t.check(same(plant.get_height(), 25), "set_height(-5) leaves the "
            "height unchanged")
    t.check(out.strip(), "set_height(-5) prints an error from the class")
    t.soft(re.search("error|invalid|negative|can't|cannot", out, re.I),
           "the height message says what is wrong", out)
    _, out, exc = capture(plant.set_age, -3)
    t.check(exc is None, "set_age(-3) does not crash", repr(exc))
    t.check(plant.get_age() == 30, "set_age(-3) leaves the age unchanged")
    t.check(out.strip(), "set_age(-3) prints an error from the class")
    t.soft(re.search("error|invalid|negative|can't|cannot", out, re.I),
           "the age message says what is wrong", out)

    bad, out, exc = capture(cls, "Bad", -10.0, -4)
    if exc is not None:
        t.fail("creating a plant with negative values does not crash "
               "(use default values + error message)", repr(exc))
    else:
        t.check(bad.get_height() >= 0 and bad.get_age() >= 0,
                "a plant created with negative values stores no negative "
                "data", f"{bad.get_height()} / {bad.get_age()}")
        t.soft(out.strip(), "an error is printed for invalid creation "
               "values")

    t.check(parse_plant(capture(plant.show)[1]) is not None,
            "show() still prints 'Name: <h>cm, <n> days old'")
    check_encapsulation(t, plant)


def main() -> int:
    t = Tester("Exercise 4 - ft_garden_security", sys.argv[1])
    path = locate(t, "ex4", "ft_garden_security.py")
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
