"""
Day 1 - Assignment
Problem: Check if a number is Even or Odd

Concepts:
- Modulus operator
- Conditional statements

SQL Analogy:
Similar to using CASE WHEN in SQL

Author: Tushar
"""

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"


# Test
print(check_even_odd(7))