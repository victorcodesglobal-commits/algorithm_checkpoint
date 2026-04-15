# Data Structures and Procedural Programming Checkpoint

This project implements two fundamental algorithms using **Python**. It was developed as part of a GoMyCode checkpoint to demonstrate proficiency in array manipulation, nested loops, and procedural programming.

## Table of Contents

- [Problem 1: Sum of Distinct Elements](#problem-1-sum-of-distinct-elements)
- [Problem 2: Dot Product and Orthogonality](#problem-2-dot-product-and-orthogonality)
- [How to Run](#how-to-run)

---

## Problem 1: Sum of Distinct Elements

**Goal:** Given two sets of elements, find the sum of all elements that are unique to either set (i.e., not present in both).

**Logic Applied:**

- Used **nested loops** to compare each element of the first set against the second set.
- Used a **boolean flag** (`found`) to track if an element exists in the other set.
- Performed the check "vice versa" to ensure all distinct elements from both sets are summed.

## Problem 2: Dot Product and Orthogonality

**Goal:** Write a procedure/function to calculate the dot product of two vectors and determine if they are orthogonal (perpendicular).

**Logic Applied:**

- Implemented a `dot_product` function that iterates through vector components.
- Developed an algorithm to process `n` pairs of vectors.
- **Orthogonality Check:** If the dot product equals `0`, the vectors are confirmed as orthogonal.

---

## How to Run

1. Ensure you have **Python** installed on your system.
2. Clone this repository or download the files.
3. Open your terminal or VS Code terminal.
4. Run the script using the following command:
   ```bash
   python main.py
   ```
