#!/usr/bin/env python3
"""Tester for Exercise 0: ft_garden_intro (Planting Your First Seed)."""

from __future__ import annotations

import ast
import sys

from common import (Tester, check_import_silent, check_program_runs,
                    has_main_guard, locate, static_checks)


def main() -> int:
    t = Tester("Exercise 0 - ft_garden_intro", sys.argv[1])
    path = locate(t, "ex0", "ft_garden_intro.py")
    if path is None:
        return t.finish()

    tree = static_checks(t, path, {"print"})
    if tree is None:
        return t.finish()

    t.section("Subject requirements")
    t.check(has_main_guard(tree),
            'uses the if __name__ == "__main__": pattern')
    check_import_silent(t, path, required=True)

    stored = {n.id.lower() for n in ast.walk(tree)
              if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    for word in ("name", "height", "age"):
        t.soft(any(word in var for var in stored),
               f"a simple variable stores the plant {word}")

    run = check_program_runs(t, path)
    if run is not None:
        t.section("Output (should mimic the example, not checked strictly)")
        lines = [ln.strip() for ln in run.out.splitlines() if ln.strip()]
        low = [ln.lower() for ln in lines]
        t.soft(lines and lines[0].startswith("===")
               and lines[0].endswith("==="),
               "first line is a header like '=== Welcome to My Garden ==='")
        t.soft(any(ln.startswith("plant:") and len(ln) > 6 for ln in low),
               "a 'Plant: <name>' line")
        t.soft(any(ln.startswith("height:") and "cm" in ln for ln in low),
               "a 'Height: <n>cm' line")
        t.soft(any(ln.startswith("age:") and "day" in ln for ln in low),
               "an 'Age: <n> days' line")
        t.soft(lines and lines[-1].startswith("===")
               and lines[-1].endswith("==="),
               "last line is a footer like '=== End of Program ==='")

    first = path.read_text(encoding="utf-8").splitlines()[:1]
    if first and first[0].startswith("#!"):
        t.info("shebang found - remember: chmod +x and ./ft_garden_intro.py")
    else:
        t.info("no shebang yet (#!/usr/bin/env python3): the evaluation "
               "asks you to add it live, practice it")
    return t.finish()


if __name__ == "__main__":
    sys.exit(main())
