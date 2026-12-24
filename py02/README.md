# 🛡️ py02 — Garden Guardian

<p align="left">
  <img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Grade-100%2F100-brightgreen?style=for-the-badge" />
</p>

> Data Engineering for Smart Agriculture. Builds on py00 and py01 to create resilient data pipelines using Python's exception handling system: `try`/`except`/`finally`, raising exceptions, custom error types, and fault-tolerant design.

---

## 📋 Summary

- [Exercises](#exercises)
- [Key Techniques](#key-techniques)
- [General Rules](#general-rules)
- [Concepts Learned](#concepts-learned)
- [Resources](#resources)

---

<a name="exercises"></a>
<details open><summary><h2>📂 Exercises</h2></summary>

| # | File | Description |
|---|------|-------------|
| 00 | `ft_first_exception.py` | First `try/except`: catch invalid sensor input |
| 01 | `ft_raise_exception.py` | `raise`: validate the temperature range and raise an exception on bad data |
| 02 | `ft_different_errors.py` | Multiple exception types: `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `TypeError` |
| 03 | `ft_custom_errors.py` | Custom exceptions: `GardenError`, `PlantError`, `WaterError` |
| 04 | `ft_finally_block.py` | `finally`: resource cleanup always runs, even on error |

<p align="right"><a href="#-summary">⬆ back to summary</a></p>
</details>

---

<a name="key-techniques"></a>
<details open><summary><h2>🛠 Key Techniques</h2></summary>

- **`try/except`**: catch and handle runtime errors without crashing (ex00)
- **`raise`**: manually trigger exceptions when data is invalid (ex01)
- **Catching multiple types**: handle different errors separately or together (ex02)
- **Built-in exceptions**: `ValueError`, `TypeError`, `ZeroDivisionError`, `FileNotFoundError` (ex02)
- **Custom exception classes**: inherit from `Exception` or a parent error class (ex03)
- **Exception hierarchy**: catching a parent class also catches its subclasses (ex03)
- **`finally`**: a block that always runs, for guaranteed resource cleanup (ex04)
- **`try/except/finally`**: full error-handling structure for fault-tolerant pipelines (ex04)
- **Type hints**: all functions annotated and checked with `mypy`
- **`flake8`**: PEP 8 style checked throughout the module

<p align="right"><a href="#-summary">⬆ back to summary</a></p>
</details>

---

<a name="general-rules"></a>
<details open><summary><h2>📐 General Rules</h2></summary>

- Python **3.10+** required
- Code must pass the **`flake8`** linter
- All functions and methods must include **type hints**, checked with `mypy` (the intentional `TypeError` in ex02 is the expected exception)
- Each exercise has its own file and directory (`ex0/` to `ex4/`)
- Programs must **never crash**: all errors must be handled gracefully
- Each exercise shows both **normal operations** and **error scenarios**
- Use built-in exception types appropriately, and create custom ones when built-ins aren't specific enough

<p align="right"><a href="#-summary">⬆ back to summary</a></p>
</details>

---

<a name="concepts-learned"></a>
<details open><summary><h2>📚 Concepts Learned</h2></summary>

- Why robust systems are designed to **handle failures gracefully**
- The difference between **catching** and **raising** an exception
- How Python's **exception hierarchy** allows catching groups of related errors
- When to use **built-in exceptions** or **custom exception classes**
- How `finally` ensures **resource cleanup** (files, connections, systems) always happens
- How to build **fault-tolerant data pipelines** that keep running when sensor data is corrupt or missing

<p align="right"><a href="#-summary">⬆ back to summary</a></p>
</details>

---

<a name="resources"></a>
<details open><summary><h2>🔗 Resources</h2></summary>

| Title | Author | Description |
|-------|--------|-------------|
| [Learn Python EXCEPTION HANDLING in 5 minutes! 🚦](https://youtu.be/V_NXT2-QIlE) | [Bro Code](https://www.youtube.com/@BroCodez) | A short introduction to `try/except`, `finally` and `raise` with practical examples. |
| [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) | [Python.org](https://docs.python.org) | The official Python tutorial on syntax errors, exceptions, `try/except/else/finally` and custom exception classes. |
| [Python Try Except](https://www.w3schools.com/python/python_try_except.asp) | [W3Schools](https://www.w3schools.com) | A beginner-friendly guide to `try`, `except`, `else`, `finally` and `raise`, with examples. |

<p align="right"><a href="#-summary">⬆ back to summary</a></p>
</details>

---

<p align="left">
  Developed by <a href="https://github.com/justshobee">Shobeee (mochoubi)</a>
</p>
 