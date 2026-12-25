<div align="center">

# 🔺 Pattern Studio

**Prints triangles, pyramids, diamonds, Floyd's and Pascal's triangles and hollow rectangles from a menu.**

<a href="https://github.com/fifthdivisionghost/pattern-studio/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/pattern-studio/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-f472b6?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-f472b6?style=flat-square">

<img src="assets/demo.svg" alt="Pattern Studio running in a terminal">

</div>

## ✨ Features

- Seven patterns, from triangles to Pascal's triangle
- Every pattern is a function that returns a list of lines, so it can be tested
- Sizes are checked before anything is drawn

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/pattern-studio.git
cd pattern-studio
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Nested loops` · `String repetition` · `List building` · `Functions as values`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`patterns.py`](patterns.py) | The logic, with no input or printing |
| [`test_patterns.py`](test_patterns.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
