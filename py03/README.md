# 🎮 py03 — Data Quest: Mastering Python Collections

<p align="left">
  <img src="https://img.shields.io/badge/Language-Python_3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
</p>

> Data engineering for game analytics. This module introduces Python's collection types (lists, tuples, sets and dictionaries), along with generators and comprehensions, through small game-themed programs.

---

## 📋 Summary

- [🎮 py03 — Data Quest: Mastering Python Collections](#-py03--data-quest-mastering-python-collections)
	- [📋 Summary](#-summary)
	- [📂 Exercises](#-exercises)
	- [🚀 Usage](#-usage)
	- [🛠 Key Techniques](#-key-techniques)
	- [📐 General Rules](#-general-rules)
	- [📚 Concepts Learned](#-concepts-learned)
	- [🔗 Resources](#-resources)

---

## 📂 Exercises

| # | File | Description |
|---|------|-------------|
| 00 | `ex0/ft_command_quest.py` | Command-line arguments (`sys.argv`) and basic list access |
| 01 | `ex1/ft_score_analytics.py` | Lists, input validation, statistics and exception handling |
| 02 | `ex2/ft_coordinate_system.py` | Tuples, user input validation and 3D distances |
| 03 | `ex3/ft_achievement_tracker.py` | Sets: union, intersection and difference |
| 04 | `ex4/ft_inventory_system.py` | Dictionaries and inventory management |
| 05 | `ex5/ft_data_stream.py` | Generators, `yield` and event streams |
| 06 | `ex6/ft_data_alchemist.py` | List and dictionary comprehensions |

<p align="right"><a href="#-summary">⬆ back to summary</a></p>

---

## 🚀 Usage

```bash
python3 ex0/ft_command_quest.py hello world 42
python3 ex1/ft_score_analytics.py 1500 2300 1800
python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

<p align="right"><a href="#-summary">⬆ back to summary</a></p>

---

## 🛠 Key Techniques

- **Lists:** ordered, mutable collections (ex00, ex01, ex05)
- **Command-line arguments:** reading program input with `sys.argv` (ex00, ex01, ex04)
- **Statistics:** `sum()`, `max()`, `min()`, averages and ranges (ex01)
- **Tuples:** immutable data such as coordinates, and unpacking (ex02)
- **Sets:** unique items, `.union()`, `.intersection()`, `.difference()` (ex03)
- **Dictionaries:** `.keys()`, `.values()`, `.items()`, `.update()` (ex04)
- **Generators:** `yield` and `next()` to produce values on demand (ex05)
- **Comprehensions:** transforming and filtering lists and dictionaries (ex06)

<p align="right"><a href="#-summary">⬆ back to summary</a></p>

---

## 📐 General Rules

- Python **3.10+**
- Code follows **`flake8`**
- Functions and methods have **type hints**, checked with `mypy`
- Each exercise is in its own directory (`ex0/` to `ex6/`)
- Invalid input is handled without crashing
- **No file I/O:** data is processed in memory or from command-line arguments

```bash
flake8 ex*/
for f in ex*/*.py; do mypy "$f"; done
```

<p align="right"><a href="#-summary">⬆ back to summary</a></p>

---

## 📚 Concepts Learned

- Choosing the right collection for the problem
- The difference between **mutable** and **immutable** data
- Why **sets** and **dictionaries** offer fast lookups
- How **generators** save memory through lazy evaluation
- How **comprehensions** make data processing shorter and clearer

<p align="right"><a href="#-summary">⬆ back to summary</a></p>

---

## 🔗 Resources

- [Python tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python tutorial: Generators](https://docs.python.org/3/tutorial/classes.html#generators)
- [W3Schools: Python](https://www.w3schools.com/python/)

**AI usage:** AI was used to explain concepts, review the code, suggest fixes and write a local test script.

---

<p align="left">
  Developed by <a href="https://github.com/justshobee">Shobeee (mochoubi)</a>
</p>
