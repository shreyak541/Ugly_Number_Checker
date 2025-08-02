# Ugly Number Checker

This Python script checks whether a given number is an **Ugly Number**.

---

## What Is an Ugly Number?

An **Ugly Number** is a positive number whose **prime factors are only 2, 3, or 5**.

---

## Examples

- 6 = 2 × 3 → Ugly Number
- 8 = 2 × 2 × 2 → Ugly Number
- 14 = 2 × 7 → Not an Ugly Number (contains 7)

---

## How It Works

1. **Prime Factorization:**
   - Repeatedly divide by 2.
   - Test all odd divisors up to √n.
   - Collect all prime factors.

2. **Check Factors:**
   - If any prime factor is not 2, 3, or 5, the number is **not ugly**.
   - Otherwise, it **is ugly**.

---

## How to Run

Save the file as `ugly_number_checker.py` and run:

```bash
python ugly_number_checker.py
