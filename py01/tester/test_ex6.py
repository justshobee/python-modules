#!/usr/bin/env python3
"""Tester for Exercise 6: ft_garden_analytics (Garden Analytics)."""

from __future__ import annotations

import ast
import inspect
import re
import sys
from typing import Any, Callable, Optional

from common import (Tester, build, call_flex, calls, capture,
                    check_import_silent, check_program_runs, find_class,
                    has_main_guard, load_module, locate, number_after,
                    parse_plant, same, static_checks)

HINTS = {"name": "Rose", "height": 15.0, "age": 10, "color": "red",
         "colour": "red", "trunk": 5.0, "diameter": 5.0,
         "harvest": "April", "season": "April", "nutri": 0, "seed": 0}


def make(module: Any, name: str, attempts: list[tuple[Any, ...]]
         ) -> Optional[Any]:
    cls = getattr(module, name, None)
    return build(cls, attempts, HINTS) if inspect.isclass(cls) else None


def new_flower(module: Any) -> Optional[Any]:
    return make(module, "Flower", [("Rose", 15.0, 10, "red")])


def new_tree(module: Any) -> Optional[Any]:
    return make(module, "Tree", [("Oak", 200.0, 365, 5.0)])


def new_seed(module: Any) -> Optional[Any]:
    return make(module, "Seed", [("Sunflower", 80.0, 45, "yellow"),
                                 ("Sunflower", 80.0, 45, "yellow", 0)])


def new_veg(module: Any) -> Optional[Any]:
    return make(module, "Vegetable", [("Tomato", 5.0, 10, "April", 0),
                                      ("Tomato", 5.0, 10, "April")])


# ---------------------------------------------------------------- static/class
def check_static_method(t: Tester, plant_cls: type) -> None:
    t.section("Static method")
    statics = [(n, v.__func__) for n, v in vars(plant_cls).items()
               if isinstance(v, staticmethod)]
    if not t.check(statics, "Plant has a static method"):
        return
    statics.sort(key=lambda item: not re.search(r"year|old", item[0]))
    name, func = statics[0]
    try:
        params = [p for p in inspect.signature(func).parameters.values()
                  if p.default is p.empty]
    except (TypeError, ValueError):
        params = []
    if not t.check(len(params) == 1, f"{name}() takes one age parameter"):
        return
    small, _, e1 = capture(func, 30)
    big, _, e2 = capture(func, 400)
    t.check(e1 is None and e2 is None and small is False and big is True,
            f"{name}(30) is False and {name}(400) is True",
            f"got {small!r} and {big!r}")
    t.soft(capture(func, 366)[0] is True and capture(func, 100)[0] is False,
           f"{name}(366) is True, {name}(100) is False")
    t.check(isinstance(plant_cls.__dict__[name], staticmethod),
            "it is really a @staticmethod (no self)")
    plant = build(plant_cls, [("Rose", 15.0, 10)])
    if plant is not None:
        t.soft(capture(getattr(plant, name), 400)[0] is True,
               "also callable from an instance")


def check_class_method(t: Tester, tree: ast.Module, plant_cls: type) -> None:
    t.section("Class method (anonymous plant)")
    classmethods = [n for n, v in vars(plant_cls).items()
                    if isinstance(v, classmethod)]
    if not t.check(classmethods, "Plant has a class method"):
        return
    name = classmethods[0]
    result, _, exc = capture(getattr(plant_cls, name))
    if exc is not None:
        t.fail(f"{name}() can be called with no argument "
               "(plant without information)", repr(exc))
        return
    t.check(isinstance(result, plant_cls),
            f"{name}() returns a Plant")
    parsed = parse_plant(capture(result.show)[1]) if result else None
    t.soft(parsed is not None and parsed[0] == "Unknown plant"
           and parsed[1] == 0 and parsed[2] == 0,
           "anonymous plant shows 'Unknown plant: 0.0cm, 0 days old'")
    node = find_class(tree, "Plant")
    func = next((n for n in (node.body if node else [])
                 if isinstance(n, ast.FunctionDef) and n.name == name), None)
    if func is not None:
        t.soft(calls(func, "cls"),
               f"{name}() builds the plant with cls(...), not Plant(...)")


# ------------------------------------------------------------------ the stats
def stats_functions(module: Any) -> list[Callable[..., Any]]:
    found: list[Callable[..., Any]] = []
    for obj in vars(module).values():
        if inspect.isfunction(obj) and obj.__module__ == module.__name__:
            required = [p for p in inspect.signature(obj).parameters.values()
                        if p.default is p.empty
                        and p.kind in (p.POSITIONAL_ONLY,
                                       p.POSITIONAL_OR_KEYWORD)]
            if len(required) == 1:
                found.append(obj)
    return found


def counts(text: str) -> dict[str, Optional[int]]:
    result: dict[str, Optional[int]] = {}
    for key in ("grow", "age", "show", "shade"):
        match = re.search(rf"(\d+)\s*{key}", text, re.IGNORECASE)
        if match is None:  # also accept 'grow: 1' / 'grow calls = 1'
            match = re.search(rf"{key}[^\n\d]*(\d+)", text, re.IGNORECASE)
        result[key] = int(match.group(1)) if match else None
    return result


def expect(t: Tester, label: str, text: str, **wanted: int) -> None:
    got = counts(text)
    bad = {k: (got[k], v) for k, v in wanted.items() if got[k] != v}
    shown = ", ".join(f"{v} {k}" for k, v in wanted.items())
    t.check(not bad, f"{label}: statistics say '{shown}'",
            f"statistics printed:\n{text.strip()}")


def find_stats_function(t: Tester, module: Any, tree: ast.Module
                        ) -> Optional[Callable[..., Any]]:
    probe = make(module, "Flower", [("Rose", 15.0, 10, "red")])
    if probe is None:
        t.fail("a Flower can be created (name, height, age, color)")
        return None
    capture(probe.show)
    for func in stats_functions(module):
        _, out, exc = capture(func, probe)
        if exc is None and re.search(r"grow", out, re.IGNORECASE) \
                and re.search(r"show", out, re.IGNORECASE):
            t.ok(f"a function outside any class displays statistics "
                 f"({func.__name__})")
            return func
    t.fail("one function outside any class displays the statistics of "
           "any plant (grow / age / show counts)")
    return None


def check_stats(t: Tester, module: Any, tree: ast.Module,
                plant_cls: type) -> None:
    t.section("Nested statistics class")
    plant_node = find_class(tree, "Plant")
    nested = [n for n in (plant_node.body if plant_node else [])
              if isinstance(n, ast.ClassDef)]
    if not t.check(nested, "Plant contains a nested class for the stats"):
        return
    has_display = any(isinstance(n, ast.FunctionDef) and calls(n, "print")
                      for c in nested for n in c.body)
    t.soft(has_display, "the nested class has a display method")

    sample = build(plant_cls, [("A", 1.0, 1)])
    if sample is not None:
        inner = [v for v in vars(sample).values()
                 if type(v).__qualname__.startswith("Plant.")]
        if t.soft(inner, "each plant holds an instance of the nested class"):
            public = [a for a in vars(inner[0]) if not a.startswith("_")]
            t.check(not public, "stats counters are encapsulated "
                    "(protected attributes)", "public: " + ", ".join(public))

    t.section("Statistics (same scenarios as the subject's example)")
    func = find_stats_function(t, module, tree)
    if func is None:
        return
    flower = new_flower(module)
    if flower is not None:
        capture(flower.show)
        expect(t, "Flower after show()", capture(func, flower)[1],
               grow=0, age=0, show=1)
        call_flex(flower.grow)
        call_flex(flower.bloom, ((),))
        capture(flower.show)
        expect(t, "Flower after grow(), bloom(), show()",
               capture(func, flower)[1], grow=1, age=0, show=2)
    tree_obj = new_tree(module)
    if tree_obj is not None:
        capture(tree_obj.show)
        expect(t, "Tree after show()", capture(func, tree_obj)[1],
               grow=0, age=0, show=1, shade=0)
        capture(tree_obj.produce_shade)
        expect(t, "Tree after produce_shade()", capture(func, tree_obj)[1],
               grow=0, age=0, show=1, shade=1)
    seed = new_seed(module)
    if seed is not None:
        capture(seed.show)
        call_flex(seed.grow)
        call_flex(seed.age)
        call_flex(seed.bloom, ((),))
        capture(seed.show)
        expect(t, "Seed after show, grow, age, bloom, show",
               capture(func, seed)[1], grow=1, age=1, show=2)
    veg = new_veg(module)
    if veg is not None:
        call_flex(veg.grow)
        call_flex(veg.age)
        capture(veg.show)
        expect(t, "Vegetable after grow, age, show",
               capture(func, veg)[1], grow=1, age=1, show=1)
    first = build(plant_cls, [("A", 1.0, 1)])
    second = build(plant_cls, [("B", 1.0, 1)])
    if first is not None and second is not None:
        call_flex(first.grow)
        expect(t, "a second plant has its own counters",
               capture(func, second)[1], grow=0, age=0, show=0)
    anonymous = None
    for name, value in vars(plant_cls).items():
        if isinstance(value, classmethod):
            anonymous = capture(getattr(plant_cls, name))[0]
            break
    if anonymous is not None:
        capture(anonymous.show)
        expect(t, "Anonymous plant after show()",
               capture(func, anonymous)[1], grow=0, age=0, show=1)


# ----------------------------------------------------------------------- seed
def check_seed(t: Tester, module: Any) -> None:
    t.section("Seed (inherits from Flower)")
    flower_cls = getattr(module, "Flower", None)
    seed_cls = getattr(module, "Seed", None)
    if not t.check(inspect.isclass(seed_cls), "class Seed exists"):
        return
    if not t.check(inspect.isclass(flower_cls)
                   and issubclass(seed_cls, flower_cls),
                   "Seed inherits from Flower"):
        return
    seed = new_seed(module)
    if not t.check(seed is not None, "a Seed can be created (name, height, "
                   "age, color)"):
        return
    _, before, exc = capture(seed.show)
    t.check(exc is None, "show() works", repr(exc))
    parsed = parse_plant(before)
    t.check(parsed is not None and parsed[0] == "Sunflower"
            and "yellow" in before.lower(),
            "show() prints the Flower output (plant line + color)", before)
    first = number_after(before, "seed")
    t.check(first == 0, "show() prints 'Seeds: 0' before blooming", before)
    call_flex(seed.grow)
    call_flex(seed.age)
    _, _, exc = call_flex(seed.bloom, ((),))
    t.check(exc is None, "bloom() works on a Seed", repr(exc))
    _, after, _ = capture(seed.show)
    grown = number_after(after, "seed")
    t.check(grown is not None and grown > 0,
            "after bloom() the Seed holds a number of seeds > 0", after)
    parsed = parse_plant(after)
    t.check(parsed is not None and parsed[1] > 80.0 and parsed[2] == 46,
            "grow() and age() are inherited and work", after)


def check_inheritance(t: Tester, module: Any, plant_cls: type) -> None:
    for name in ("Flower", "Tree", "Vegetable"):
        cls = getattr(module, name, None)
        t.check(inspect.isclass(cls) and issubclass(cls, plant_cls),
                f"{name} still inherits from Plant")
    tree_obj = new_tree(module)
    if tree_obj is not None:
        _, out, _ = capture(tree_obj.show)
        parsed = parse_plant(out)
        t.check(parsed is not None and same(parsed[1], 200.0),
                "Tree.show() still works")


def main() -> int:
    t = Tester("Exercise 6 - ft_garden_analytics", sys.argv[1])
    path = locate(t, "ex6", "ft_garden_analytics.py")
    if path is None:
        return t.finish()
    tree = static_checks(t, path, {"super", "print", "range", "round",
                                   "staticmethod", "classmethod"})
    if tree is None:
        return t.finish()
    t.soft(has_main_guard(tree), 'demo is under if __name__ == "__main__":')
    check_import_silent(t, path, required=False)
    check_program_runs(t, path)

    module = load_module(t, path)
    if module is None:
        return t.finish()
    plant_cls = getattr(module, "Plant", None)
    if not t.check(inspect.isclass(plant_cls), "class Plant exists"):
        return t.finish()
    check_static_method(t, plant_cls)
    check_class_method(t, tree, plant_cls)
    check_inheritance(t, module, plant_cls)
    check_seed(t, module)
    check_stats(t, module, tree, plant_cls)
    return t.finish()


if __name__ == "__main__":
    sys.exit(main())
