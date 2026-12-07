# 🌱 py00 — Growing Code

<p align="left">
  <img src="https://img.shields.io/badge/Language-Python_3-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Grade-100%2F100-brightgreen?style=for-the-badge" />
</p>

> Introductory Python module from the Piscine. It covers the language fundamentals: output, variables, arithmetic, conditionals, loops, recursion and type hints, all wrapped in a small garden-management theme.

---

<a name="summary"></a>
## 📋 Summary

- [Exercises](#exercises)
- [Key Techniques](#key-techniques)
- [Project Structure](#project-structure)
- [How to Test](#how-to-test)
- [Concepts Learned](#concepts-learned)
- [Going Further](#going-further)
- [Resources](#resources)

---

<a name="exercises"></a>
<details open><summary><h2>📂 Exercises</h2></summary>

| # | File | Description |
|---|------|-------------|
| 00 | `ft_hello_garden.py` | Greet the garden community |
| 01 | `ft_garden_name.py` | Display the garden name |
| 02 | `ft_plot_area.py` | Calculate a garden plot area |
| 03 | `ft_harvest_total.py` | Add up harvest weights |
| 04 | `ft_plant_age.py` | Check if a plant is ready |
| 05 | `ft_water_reminder.py` | Check if plants need water |
| 06 | `ft_count_harvest.py` | Count days to harvest (iterative and recursive) |
| 07 | `ft_seed_inventory.py` | Seed inventory with type hints |

<p align="right"><a href="#summary">⬆ back to summary</a></p>
</details>

---

<a name="key-techniques"></a>
<details open><summary><h2>🛠 Key Techniques</h2></summary>

| Technique | Details | Used in |
|-----------|---------|---------|
| **Output** | `print()` with f-strings | all |
| **Variables and types** | `int`, `float`, `str`, `bool` | all |
| **Arithmetic operators** | `+`, `-`, `*`, `/`, `//`, `%` | ex02, ex03 |
| **Conditionals** | `if`, `elif`, `else` | ex04, ex05, ex07 |
| **Loops** | `while` and `for` | ex06 |
| **Functions** | `def`, parameters, `return` | all |
| **Recursion** | a function that calls itself | ex06 |
| **Type hints** | annotations such as `str`, `int`, `None` | ex07 |

<p align="right"><a href="#summary">⬆ back to summary</a></p>
</details>

---

<a name="project-structure"></a>
<details open><summary><h2>🗂 Project Structure</h2></summary>

```
py00/
├── main.py                 # interactive test helper
├── ft_hello_garden.py      # ex00
├── ft_garden_name.py       # ex01
├── ft_plot_area.py         # ex02
├── ft_harvest_total.py     # ex03
├── ft_plant_age.py         # ex04
├── ft_water_reminder.py    # ex05
├── ft_count_harvest.py     # ex06
└── ft_seed_inventory.py    # ex07
```

<p align="right"><a href="#summary">⬆ back to summary</a></p>
</details>

---

<a name="how-to-test"></a>
<details open><summary><h2>▶️ How to Test</h2></summary>

The module includes a `main.py` helper to test exercises individually or all at once.

```bash
python3 main.py
```

An interactive menu lets you choose what to run:

```
0 - ft_hello_garden
1 - ft_garden_name
2 - ft_plot_area
3 - ft_harvest_total
4 - ft_plant_age
5 - ft_water_reminder
6 - ft_count_harvest
7 - ft_seed_inventory
a - test all
```

> ⚠️ All exercise `.py` files must be in the same folder as `main.py`.

You can also run any exercise directly:

```bash
python3 ft_hello_garden.py
```

<p align="right"><a href="#summary">⬆ back to summary</a></p>
</details>

---

<a name="concepts-learned"></a>
<details open><summary><h2>📚 Concepts Learned</h2></summary>

- Basic structure of a Python script
- Differences between **iterative** and **recursive** approaches to the same problem
- Using **type hints** to document functions (`seed_type: str`, `quantity: int`, `unit: str`)
- Handling invalid cases with `else` (ex07 — unknown unit)
- Organizing code into small, reusable functions

<p align="right"><a href="#summary">⬆ back to summary</a></p>
</details>

---

<a name="going-further"></a>
<details open><summary><h2>🔍 Going Further</h2></summary>

Beyond the exercises, I looked into what happens behind the scenes when Python runs a script:

- **CPython** — the reference implementation of Python, which compiles your code to bytecode and runs it on a virtual machine.
- **Memory management** — Python allocates and tracks objects for you, so you never call `malloc` or `free` yourself.
- **Garbage collection** — memory is reclaimed mainly through **reference counting**, with a **cyclic garbage collector** to clean up objects that reference each other.
- **Compilers** — a general look at how source code gets turned into something a machine can execute.

The links for all of these are in the [Resources](#resources) section below.

<p align="right"><a href="#summary">⬆ back to summary</a></p>
</details>

---

<a name="resources"></a>
<details open><summary><h2>🔗 Resources</h2></summary>

### 🐍 Python basics

| Title | Author | Description |
|-------|--------|-------------|
| [Learn Python in 1 hour! 🐍](https://youtu.be/8KCuHHeC_M0?si=p6PEO2tNAUbJYOKQ) | [Bro Code](https://www.youtube.com/@BroCodez) | Guides beginners through essential programming concepts, starting with setting up the Python interpreter and PyCharm. Covers variables, data types, arithmetic operators and type casting, and ends with accepting user input. |
| [W3Schools](https://www.w3schools.com/) | W3Schools | Beginner-friendly tutorials and references with runnable examples. |

### 🧠 Memory management and garbage collection

| Title | Source | Description |
|-------|--------|-------------|
| [Garbage Collection in Python](https://www.geeksforgeeks.org/python/garbage-collection-python/) | GeeksforGeeks | How Python reclaims unused memory automatically. |
| [Python Memory Management](https://www.tutorialspoint.com/python/python_memory_management.htm) | TutorialsPoint | How Python allocates and manages memory for objects. |
| [Python Garbage Collection](https://www.pythontutorial.net/advanced-python/python-garbage-collection/) | Python Tutorial | Reference counting and the cyclic garbage collector explained. |

### ⚙️ How Python works under the hood

| Title | Source | Description |
|-------|--------|-------------|
| [Python vs CPython](https://www.geeksforgeeks.org/python/python-vs-cpython/) | GeeksforGeeks | The difference between the Python language and its CPython implementation. |
| [Exploring Python's Core: From Basics to Behind the Scenes](https://blog.bytescrum.com/exploring-pythons-core-from-basics-to-behind-the-scenes) | ByteScrum Blog | From beginner concepts to what the interpreter does internally. |
| [Compilers (playlist)](https://www.youtube.com/playlist?list=PL6whQ6CW68oe3tcmFcBLYFQChqwYEaG7_) | Premature Abstraction | A 10-video series on how compilers work. |

### 🎥 More videos

| # | Link |
|---|------|
| 1 | [Watch on YouTube](https://www.youtube.com/watch?v=iDwVm6r33L0) |
| 2 | [Watch on YouTube](https://www.youtube.com/watch?v=HJTTLc7eOVs) |
| 3 | [Watch on YouTube](https://www.youtube.com/watch?v=URNdRl97q_0) |
| 4 | [Watch on YouTube](https://www.youtube.com/watch?v=MBpMYTTEvLU) |
| 5 | [Watch on YouTube](https://www.youtube.com/watch?v=OdQSWuG78Sk) |
| 6 | [Watch on YouTube](https://www.youtube.com/watch?v=BkHdmAhapws) |

<p align="right"><a href="#summary">⬆ back to summary</a></p>
</details>

---

<p align="left">
  Developed by <a href="https://github.com/justshobee">Shobeee (mochoubi)</a>
</p>
