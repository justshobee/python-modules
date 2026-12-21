"""Shared helpers for the Code Cultivation tester (standard library only)."""

from __future__ import annotations

import ast
import builtins
import contextlib
import importlib.util
import inspect
import io
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType
from typing import Any, Callable, Optional

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

NUM = r"-?\d+(?:\.\d+)?"
PLANT_RE = re.compile(
    r"([A-Za-z][\w' -]*?):\s*(" + NUM + r")\s*cm,\s*(-?\d+)\s*days?\s+old"
)


# --------------------------------------------------------------------------
# Output / reporting
# --------------------------------------------------------------------------
def _color_enabled() -> bool:
    if "FORCE_COLOR" in os.environ:
        return True
    if "NO_COLOR" in os.environ:
        return False
    return sys.stdout.isatty()


def paint(text: str, code: str) -> str:
    if not _color_enabled():
        return text
    return f"\033[{code}m{text}\033[0m"


class Tester:
    """Collects PASS / FAIL / WARN results and prints them as it goes."""

    def __init__(self, title: str, root: str) -> None:
        self.root = Path(root).resolve()
        self.passed = 0
        self.failed = 0
        self.warned = 0
        print()
        print(paint(f"=== {title} ===", "1;36"))

    def _line(self, tag: str, colour: str, msg: str, detail: str) -> None:
        print(f"  {paint(tag, colour)} {msg}")
        if detail:
            for line in str(detail).strip().splitlines()[:12]:
                print(f"         {paint(line[:150], '2')}")

    def section(self, title: str) -> None:
        print(paint(f"  -- {title}", "1"))

    def ok(self, msg: str) -> None:
        self.passed += 1
        self._line("[PASS]", "32", msg, "")

    def fail(self, msg: str, detail: str = "") -> None:
        self.failed += 1
        self._line("[FAIL]", "1;31", msg, detail)

    def warn(self, msg: str, detail: str = "") -> None:
        self.warned += 1
        self._line("[WARN]", "33", msg, detail)

    def info(self, msg: str, detail: str = "") -> None:
        self._line("[INFO]", "36", msg, detail)

    def check(self, cond: Any, msg: str, detail: str = "") -> bool:
        """Hard requirement from the subject: failing it fails the exercise."""
        if cond:
            self.ok(msg)
            return True
        self.fail(msg, detail)
        return False

    def soft(self, cond: Any, msg: str, detail: str = "") -> bool:
        """Recommendation / example-output mimicry: only a warning."""
        if cond:
            self.ok(msg)
            return True
        self.warn(msg, detail)
        return False

    def finish(self) -> int:
        summary = (f"{self.passed} passed, {self.failed} failed, "
                   f"{self.warned} warning(s)")
        if self.failed:
            print(paint(f"  RESULT: KO - {summary}", "1;31"))
        else:
            print(paint(f"  RESULT: OK - {summary}", "1;32"))
        return 1 if self.failed else 0


# --------------------------------------------------------------------------
# Files and processes
# --------------------------------------------------------------------------
def locate(t: Tester, directory: str, filename: str) -> Optional[Path]:
    folder = t.root / directory
    if not folder.is_dir():
        t.fail(f"directory {directory}/ exists", f"looked in {t.root}")
        return None
    path = folder / filename
    if not path.is_file():
        found = ", ".join(sorted(os.listdir(folder))) or "(empty)"
        t.fail(f"{directory}/{filename} exists", f"found: {found}")
        return None
    t.ok(f"{directory}/{filename} exists")
    extras = [f for f in sorted(os.listdir(folder))
              if f not in (filename, "__pycache__", ".mypy_cache")
              and not f.startswith(".")]
    if extras:
        t.warn(f"only {filename} is requested in {directory}/",
               "extra files: " + ", ".join(extras))
    return path


@dataclass
class Run:
    code: Optional[int]
    out: str
    err: str
    timeout: bool


def _subprocess(cmd: list[str], cwd: Path, timeout: float) -> Run:
    try:
        proc = subprocess.run(
            cmd, cwd=cwd, capture_output=True, text=True,
            errors="replace", timeout=timeout, stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired:
        return Run(None, "", "", True)
    return Run(proc.returncode, proc.stdout, proc.stderr, False)


def run_script(path: Path, timeout: float = 10.0) -> Run:
    return _subprocess([sys.executable, path.name], path.parent, timeout)


def tail(text: str, count: int = 8) -> str:
    return "\n".join(text.strip().splitlines()[-count:])


def check_program_runs(t: Tester, path: Path) -> Optional[Run]:
    t.section(f"Running: python3 {path.name}")
    run = run_script(path)
    if run.timeout:
        t.fail("program finishes in less than 10 seconds",
               "it hangs - is there an input() or an endless loop?")
        return None
    if not t.check(run.code == 0, "program exits with code 0",
                   tail(run.err) or f"exit code {run.code}"):
        return None
    t.check(not run.err.strip(), "nothing is written to stderr", run.err)
    t.check(run.out.strip(), "program prints something")
    return run


def check_import_silent(t: Tester, path: Path, required: bool) -> None:
    """Importing the file must not run the demo (__main__ guard)."""
    run = _subprocess([sys.executable, "-c", f"import {path.stem}"],
                      path.parent, 10.0)
    if run.code != 0:
        t.fail("the file can be imported without errors", tail(run.err))
        return
    msg = "importing the file prints nothing (demo is under __main__ guard)"
    detail = "output on import:\n" + tail(run.out, 3)
    if required:
        t.check(not run.out.strip(), msg, detail)
    else:
        t.soft(not run.out.strip(), msg, detail)


# --------------------------------------------------------------------------
# Static checks (norm)
# --------------------------------------------------------------------------
def _tool(name: str) -> Optional[list[str]]:
    if importlib.util.find_spec(name) is not None:
        return [sys.executable, "-m", name]
    exe = shutil.which(name)
    return [exe] if exe else None


def _check_flake8(t: Tester, path: Path) -> None:
    cmd = _tool("flake8")
    if cmd is None:
        t.info("flake8 not found, skipped", "install it: pip install flake8")
        return
    run = _subprocess(cmd + [path.name], path.parent, 60.0)
    t.check(run.code == 0, "flake8 is clean", run.out or run.err)


def _check_mypy(t: Tester, path: Path) -> None:
    cmd = _tool("mypy")
    if cmd is None:
        t.info("mypy not found, skipped", "install it: pip install mypy")
        return
    flags = ["--warn-return-any", "--warn-unused-ignores",
             "--ignore-missing-imports", "--disallow-untyped-defs",
             "--check-untyped-defs", "--cache-dir=/dev/null"]
    run = _subprocess(cmd + flags + [path.name], path.parent, 120.0)
    t.check(run.code == 0, "mypy is clean (strict-ish flags)",
            run.out or run.err)


def _qualname(node: ast.AST, parents: dict[ast.AST, ast.AST]) -> str:
    names = [getattr(node, "name", "?")]
    cur = parents.get(node)
    while cur is not None:
        if isinstance(cur, (ast.ClassDef, ast.FunctionDef)):
            names.append(cur.name)
        cur = parents.get(cur)
    return ".".join(reversed(names))


def _parents(tree: ast.AST) -> dict[ast.AST, ast.AST]:
    return {child: node for node in ast.walk(tree)
            for child in ast.iter_child_nodes(node)}


def _check_type_hints(t: Tester, tree: ast.AST) -> None:
    parents = _parents(tree)
    missing: list[str] = []
    init_warn: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        args = node.args
        params = args.posonlyargs + args.args + args.kwonlyargs
        if args.vararg:
            params.append(args.vararg)
        if args.kwarg:
            params.append(args.kwarg)
        if params and params[0].arg in ("self", "cls") and isinstance(
                parents.get(node), ast.ClassDef):
            params = params[1:]
        bad = [p.arg for p in params if p.annotation is None]
        if node.returns is None:
            if node.name == "__init__" and not bad:
                init_warn.append(_qualname(node, parents))
            elif node.name != "__init__" or bad:
                bad.append("return type")
        if bad:
            missing.append(f"{_qualname(node, parents)}: {', '.join(bad)}")
    t.check(not missing, "every function/method has type hints",
            "missing -> " + "; ".join(missing))
    if init_warn:
        t.warn("__init__ without '-> None'", ", ".join(init_warn))


def _check_authorized(t: Tester, tree: ast.AST, allowed: set[str]) -> None:
    builtin_names = set(dir(builtins))
    bad: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            name = node.func.id
            if name in builtin_names and name not in allowed:
                bad.append(f"{name}() line {node.lineno}")
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            for deco in node.decorator_list:
                if isinstance(deco, ast.Name):
                    name = deco.id
                    if name in builtin_names and name not in allowed:
                        bad.append(f"@{name} line {deco.lineno}")
    shown = ", ".join(sorted(allowed)) or "nothing"
    t.check(not bad, f"only authorized functions are used ({shown})",
            "not authorized: " + ", ".join(bad))


def _check_naming(t: Tester, tree: ast.AST) -> None:
    snake = re.compile(r"^_*[a-z][a-z0-9_]*$")
    constant = re.compile(r"^[A-Z][A-Z0-9_]*$")
    bad_defs: list[str] = []
    bad_vars: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            if not re.fullmatch(r"_?[A-Z][A-Za-z0-9]*", node.name):
                bad_defs.append(f"class {node.name}")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not snake.match(node.name):
                bad_defs.append(f"def {node.name}")
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            if not (snake.match(node.id) or constant.match(node.id)
                    or set(node.id) == {"_"}):
                bad_vars.add(node.id)
        elif isinstance(node, ast.Attribute) and isinstance(
                node.ctx, ast.Store):
            if not snake.match(node.attr):
                bad_vars.add(node.attr)
        elif isinstance(node, ast.arg):
            if not snake.match(node.arg):
                bad_vars.add(node.arg)
    t.check(not bad_defs, "classes are PascalCase, functions snake_case",
            ", ".join(bad_defs))
    t.soft(not bad_vars, "variables are snake_case", ", ".join(bad_vars))


def _check_imports(t: Tester, tree: ast.AST) -> None:
    found: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.append(node.module)
    extra = [m for m in found if m.split(".")[0] not in ("typing",
                                                         "__future__")]
    t.soft(not extra, "no imports other than typing",
           "imports found: " + ", ".join(extra))


def has_main_guard(tree: ast.Module) -> bool:
    for node in tree.body:
        if isinstance(node, ast.If) and isinstance(node.test, ast.Compare):
            dump = ast.dump(node.test)
            if "__name__" in dump and "__main__" in dump:
                return True
    return False


def static_checks(t: Tester, path: Path, allowed: set[str]
                  ) -> Optional[ast.Module]:
    t.section("Static checks (norm)")
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"),
                         filename=str(path))
    except SyntaxError as exc:
        t.fail("file has valid Python syntax", f"line {exc.lineno}: {exc.msg}")
        return None
    t.ok("file has valid Python syntax")
    _check_flake8(t, path)
    _check_mypy(t, path)
    _check_type_hints(t, tree)
    _check_authorized(t, tree, allowed)
    _check_naming(t, tree)
    _check_imports(t, tree)
    return tree


# --------------------------------------------------------------------------
# AST helpers
# --------------------------------------------------------------------------
def find_class(tree: ast.AST, name: str) -> Optional[ast.ClassDef]:
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.name == name:
            return node
    return None


def find_method(cls: ast.ClassDef, name: str) -> Optional[ast.FunctionDef]:
    for node in cls.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


def calls(node: ast.AST, func_name: str) -> bool:
    return any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
               and n.func.id == func_name for n in ast.walk(node))


# --------------------------------------------------------------------------
# Loading and calling the student's code
# --------------------------------------------------------------------------
def load_module(t: Tester, path: Path) -> Optional[ModuleType]:
    os.chdir(path.parent)
    sys.path.insert(0, str(path.parent))
    name = f"student_{path.stem}"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        t.fail("module can be loaded")
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            spec.loader.exec_module(module)
    except BaseException as exc:  # noqa: B902 - SystemExit must not escape
        t.fail("module can be imported by the tester",
               f"{type(exc).__name__}: {exc}")
        return None
    return module


def capture(func: Callable[..., Any], *args: Any, **kwargs: Any
            ) -> tuple[Any, str, Optional[Exception]]:
    """Call func, return (result, printed text, exception or None)."""
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            result = func(*args, **kwargs)
        return result, buf.getvalue(), None
    except Exception as exc:  # the student's code may raise anything
        return None, buf.getvalue(), exc


def call_flex(func: Callable[..., Any],
              attempts: tuple[tuple[Any, ...], ...] = ((), (1,))
              ) -> tuple[Any, str, Optional[Exception]]:
    """Call func() and, if the signature wants an argument, func(1)."""
    last: tuple[Any, str, Optional[Exception]] = (None, "", None)
    for args in attempts:
        last = capture(func, *args)
        if not isinstance(last[2], TypeError):
            return last
    return last


def _by_name(cls: type, hints: dict[str, Any]) -> Optional[Any]:
    try:
        params = inspect.signature(cls).parameters
    except (TypeError, ValueError):
        return None
    kwargs: dict[str, Any] = {}
    for pname, param in params.items():
        if param.kind in (param.VAR_POSITIONAL, param.VAR_KEYWORD):
            continue
        for key, value in hints.items():
            if key in pname.lower():
                kwargs[pname] = value
                break
        else:
            if param.default is param.empty:
                return None
    obj, _, exc = capture(cls, **kwargs)
    return obj if exc is None else None


def build(cls: type, attempts: list[tuple[Any, ...]],
          hints: Optional[dict[str, Any]] = None) -> Optional[Any]:
    """Try to instantiate cls with several positional layouts, then by name."""
    for args in attempts:
        obj, _, exc = capture(cls, *args)
        if exc is None:
            return obj
    if hints:
        return _by_name(cls, hints)
    return None


def make_plant(cls: type, name: str = "Rose", height: float = 25.0,
               age: int = 30) -> Optional[Any]:
    """Build a plain Plant: Plant(name, height, age) or Plant() + attrs."""
    obj = build(cls, [(name, height, age)])
    if obj is not None:
        return obj
    obj, _, exc = capture(cls)
    if exc is not None:
        return None
    attrs = list(vars(obj))
    if not attrs:  # attributes are set later: read their names in show()
        try:
            source = inspect.getsource(cls.show)  # type: ignore[attr-defined]
            attrs = list(dict.fromkeys(re.findall(r"self\.(\w+)", source)))
        except (OSError, TypeError, AttributeError):
            attrs = []
    found = False
    for attr in attrs:
        low = attr.lower()
        if "name" in low:
            setattr(obj, attr, name)
        elif "height" in low:
            setattr(obj, attr, height)
            found = True
        elif "age" in low or "day" in low:
            setattr(obj, attr, age)
            found = True
    return obj if found else None


# --------------------------------------------------------------------------
# Output parsing
# --------------------------------------------------------------------------
def parse_plant(text: str) -> Optional[tuple[str, float, int]]:
    match = PLANT_RE.search(text)
    if not match:
        return None
    return match.group(1).strip(), float(match.group(2)), int(match.group(3))


def parse_all_plants(text: str) -> list[tuple[str, float, int]]:
    return [(m.group(1).strip(), float(m.group(2)), int(m.group(3)))
            for m in PLANT_RE.finditer(text)]


def number_after(text: str, label: str) -> Optional[float]:
    match = re.search(rf"{label}[^\n\d-]*({NUM})", text, re.IGNORECASE)
    return float(match.group(1)) if match else None


def snapshot(obj: Any) -> Optional[tuple[str, float, int]]:
    """(name, height, age) as printed by obj.show()."""
    _, out, _ = capture(obj.show)
    return parse_plant(out)


def same(a: float, b: float, tol: float = 0.051) -> bool:
    return abs(a - b) <= tol
