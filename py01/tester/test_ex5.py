#!/usr/bin/env python3
"""Tester for Exercise 5: ft_plant_types (Specialized Plant Types)."""

from __future__ import annotations

import ast
import inspect
import re
import sys
from typing import Any, Optional

from common import (Tester, build, call_flex, calls, capture,
                    check_import_silent, check_program_runs, find_class,
                    find_method, has_main_guard, load_module, locate,
                    number_after, parse_plant, same, static_checks)

HINTS = {"name": "Rose", "height": 15.0, "age": 10, "color": "red",
         "colour": "red", "trunk": 5.0, "diameter": 5.0,
         "harvest": "April", "season": "April", "nutri": 0}


def check_source(t: Tester, tree: ast.Module) -> None:
    t.section("Inheritance in the source code")
    for name in ("Flower", "Tree", "Vegetable"):
        node = find_class(tree, name)
        if node is None:
            continue
        init = find_method(node, "__init__")
        t.check(init is not None and calls(init, "super"),
                f"{name}.__init__ calls super()")
        show = find_method(node, "show")
        t.check(show is not None, f"{name} overrides show()")
        if show is not None:
            t.soft(calls(show, "super") or show.body == [],
                   f"{name}.show() re-uses the parent's show() via super()")
        if init is not None:
            dup = [n.attr for n in ast.walk(init)
                   if isinstance(n, ast.Attribute)
                   and isinstance(n.ctx, ast.Store)
                   and re.search(r"name|height|(?<!st)age", n.attr)]
            t.soft(not dup, f"{name}.__init__ does not re-assign common "
                   "plant data", "duplicated: " + ", ".join(dup))


def make(module: Any, name: str, attempts: list[tuple[Any, ...]]
         ) -> Optional[Any]:
    cls = getattr(module, name, None)
    if cls is None:
        return None
    return build(cls, attempts, HINTS)


def check_flower(t: Tester, flower: Any) -> None:
    t.section("Flower")
    _, before, exc = capture(flower.show)
    t.check(exc is None, "show() works", repr(exc))
    parsed = parse_plant(before)
    t.check(parsed is not None and parsed[0] == "Rose"
            and same(parsed[1], 15.0) and parsed[2] == 10,
            "show() prints the standard Plant line first", before)
    t.check("red" in before.lower(), "show() prints the color", before)
    t.soft("not" in before.lower() and "bloom" in before.lower(),
           "before blooming it says it has not bloomed yet")
    t.check(callable(getattr(flower, "bloom", None)), "bloom() exists")
    _, bloom_out, exc = call_flex(flower.bloom, ((),))
    t.check(exc is None, "bloom() works", repr(exc))
    _, after, _ = capture(flower.show)
    t.check(after != before or bloom_out.strip(),
            "blooming has a visible effect", after)
    t.soft("blooming" in (after + bloom_out).lower(),
           "after blooming: 'Rose is blooming beautifully!'")


def check_tree(t: Tester, tree: Any) -> None:
    t.section("Tree")
    _, out, exc = capture(tree.show)
    t.check(exc is None, "show() works", repr(exc))
    parsed = parse_plant(out)
    t.check(parsed is not None and parsed[0] == "Oak"
            and same(parsed[1], 200.0) and parsed[2] == 365,
            "show() prints the standard Plant line first", out)
    t.check("5.0" in out or "5cm" in out, "show() prints the trunk diameter",
            out)
    t.check(callable(getattr(tree, "produce_shade", None)),
            "produce_shade() exists")
    result, shade_out, exc = capture(tree.produce_shade)
    t.check(exc is None, "produce_shade() works", repr(exc))
    text = shade_out + (result if isinstance(result, str) else "")
    t.check(text.strip(), "produce_shade() displays a message")
    t.soft("200" in text and "5" in text and "shade" in text.lower(),
           "message like 'Tree Oak now produces a shade of 200.0cm long "
           "and 5.0cm wide.'", text)


def check_vegetable(t: Tester, veg: Any) -> None:
    t.section("Vegetable")
    _, out, exc = capture(veg.show)
    t.check(exc is None, "show() works", repr(exc))
    parsed = parse_plant(out)
    t.check(parsed is not None and parsed[0] == "Tomato"
            and same(parsed[1], 5.0) and parsed[2] == 10,
            "show() prints the standard Plant line first", out)
    t.check("april" in out.lower(), "show() prints the harvest season", out)
    start = number_after(out, "nutri")
    if not t.soft(start is not None, "show() prints 'Nutritional value: n'"):
        return
    t.check(start == 0, "nutritional value starts from 0", out)
    for _ in range(20):
        call_flex(veg.grow)
        call_flex(veg.age)
    _, out, _ = capture(veg.show)
    parsed = parse_plant(out)
    t.check(parsed is not None and parsed[1] > 5.0 and parsed[2] == 30,
            "after 20 days of grow() + age(): taller and 30 days old", out)
    grown = number_after(out, "nutri")
    t.check(grown is not None and grown > 0,
            "nutritional value increases with grow() and age()", out)


def main() -> int:
    t = Tester("Exercise 5 - ft_plant_types", sys.argv[1])
    path = locate(t, "ex5", "ft_plant_types.py")
    if path is None:
        return t.finish()
    tree = static_checks(t, path,
                         {"super", "print", "range", "round"})
    if tree is None:
        return t.finish()
    t.soft(has_main_guard(tree), 'demo is under if __name__ == "__main__":')
    check_import_silent(t, path, required=False)
    check_program_runs(t, path)

    t.section("Classes")
    module = load_module(t, path)
    if module is None:
        return t.finish()
    plant_cls = getattr(module, "Plant", None)
    if not t.check(inspect.isclass(plant_cls), "class Plant exists"):
        return t.finish()
    t.soft(all(callable(getattr(plant_cls, m, None)) for m in
               ("get_height", "set_height", "get_age", "set_age")),
           "Plant keeps the getters/setters of exercise 4")
    ready = True
    for name in ("Flower", "Tree", "Vegetable"):
        cls = getattr(module, name, None)
        if not t.check(inspect.isclass(cls), f"class {name} exists"):
            ready = False
        elif not t.check(issubclass(cls, plant_cls),
                         f"{name} inherits from Plant"):
            ready = False
    if not ready:
        return t.finish()
    check_source(t, tree)

    flower = make(module, "Flower", [("Rose", 15.0, 10, "red")])
    tree_obj = make(module, "Tree", [("Oak", 200.0, 365, 5.0)])
    veg = make(module, "Vegetable", [("Tomato", 5.0, 10, "April", 0),
                                     ("Tomato", 5.0, 10, "April")])
    for label, obj, fn in (("Flower", flower, check_flower),
                           ("Tree", tree_obj, check_tree),
                           ("Vegetable", veg, check_vegetable)):
        if obj is None:
            t.fail(f"a {label} can be created (expected order: name, height,"
                   " age, then the extra attributes)")
        else:
            t.check(isinstance(obj, plant_cls), f"a {label} is a Plant")
            fn(t, obj)
    return t.finish()


if __name__ == "__main__":
    sys.exit(main())
