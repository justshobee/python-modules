# Code Cultivation tester (ex0 to ex6)

One test file per exercise, run by a small bash script.

```
tester/
  run_tests.sh   runner (bash)
  common.py      shared helpers
  test_ex0.py ... test_ex6.py
```

## Usage

Keep this folder OUTSIDE your repository (only the subject files must be
submitted). Your project folder must contain `ex0/ ... ex6/`, each with the
file named in the subject (`ex0/ft_garden_intro.py`, ...).

```
chmod +x run_tests.sh
./run_tests.sh -r ~/path/to/your/project      # everything
./run_tests.sh -r ~/path/to/your/project 3 5  # only ex3 and ex5
cd ~/path/to/your/project && ~/tester/run_tests.sh   # current folder
```

Needs Python 3.10+. `flake8` and `mypy` are used if installed
(`pip install flake8 mypy`), otherwise those two checks are skipped.
Nothing is written in your project (no `__pycache__`, no `.mypy_cache`).

## Result levels

- `[PASS]` ok
- `[FAIL]` breaks a rule of the subject: the exercise is KO
- `[WARN]` advice, or an output that differs from the example (the subject
  says outputs are not checked strictly). It never makes an exercise KO.
- `[INFO]` a hint

## What is checked

Every exercise: file/directory names, valid syntax, `flake8`, `mypy` (with
`--disallow-untyped-defs --check-untyped-defs --warn-return-any`), type hints
on every function and method (AST), only the **authorized functions** of that
exercise (e.g. `len()`, `str()`, `input()` are rejected), PascalCase classes,
snake_case functions, the program runs with exit code 0 and nothing on stderr.

| Ex | Specific checks |
|----|-----------------|
| 0 | `__main__` guard, importing the file prints nothing, variables, output looks like the example |
| 1 | `Plant` class with `show()`, 3 different plants displayed, instances keep their own data |
| 2 | `grow()` / `age()` behaviour, 7 days of output, ages +1 per day, weekly growth = last - first |
| 3 | `Plant(name, height, age)` ready to use, 5 varied plants, no shared state between plants |
| 4 | the 4 getters/setters, negative values rejected with a printed error and data unchanged, protected attributes, no name mangling |
| 5 | Flower/Tree/Vegetable inherit from Plant, `super()` in each `__init__`, `show()` overrides, `bloom()`, `produce_shade()`, nutritional value 0 then increasing |
| 6 | static method (30 -> False, 400 -> True), class method creating an anonymous plant, `Seed(Flower)`, nested stats class with protected counters, one free function showing stats, and the exact grow/age/show/shade counts of the subject's example (catches double counting through `super()`) |

## Assumptions (taken from the subject's examples)

- Constructors take `name, height, age` first, then the extra attributes in
  the order of the subject: `Flower(name, h, age, color)`,
  `Tree(name, h, age, trunk_diameter)`,
  `Vegetable(name, h, age, harvest_season[, nutritional_value])`,
  `Seed(name, h, age, color)`. If your order differs, the tester also tries
  matching parameters by name.
- `show()` prints `Name: <height>cm, <n> days old`.
- Stats output looks like `Stats: 1 grow, 0 age, 2 show` (and `1 shade` for
  trees). `grow: 1` style is accepted too.
- Method names that the subject does not impose (static method, class
  method, stats function) are discovered automatically.

A green result is not the evaluation: you still have to be able to explain
every line to your evaluator.


unzip code_cultivation_tester.zip -d ~
chmod +x ~/tester/run_tests.sh
~/tester/run_tests.sh -r ~/your/project      # all exercises
~/tester/run_tests.sh -r ~/your/project 3 5  # only ex3 and ex5
