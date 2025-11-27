# Artificial Bee Colony Algorithm (ABC) Optimization

This project implements the **Artificial Bee Colony (ABC)** algorithm to solve optimization problems. The ABC algorithm is inspired by the intelligent foraging behavior of honey bees and is widely used in the field of **Evolutionary Computation**.

---

## Project Overview

- **Algorithm**: Artificial Bee Colony (ABC)
- **Objective**: Minimize an objective function (default: Sphere function)
- **Language**: Python 3
- **Libraries**: `numpy`, `random`

---

## Problem Definition

The default objective function used is the **Sphere function**, a simple and commonly used benchmark in optimization:

\[
f(x) = \sum\_{i=1}^{n} x_i^2
\]

The global minimum is at **x = 0**, where **f(x) = 0**.

---

## How It Works

The ABC algorithm simulates three types of bees:

1. **Employed Bees** explore around food sources and share information.
2. **Onlooker Bees** choose food sources based on a probability scheme.
3. **Scout Bees** replace abandoned food sources with random new ones.

The algorithm iteratively improves a population of solutions through **exploration and exploitation**.

---

## How to Run

python abc_algorithm.py
