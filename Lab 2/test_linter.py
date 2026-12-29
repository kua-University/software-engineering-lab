"""Lab 2: Pylint and Code Refactoring Practical.

Purpose: Demonstrates identifying code-quality issues using Pylint
and improving code readability through refactoring.
"""
"""A simple program to calculate the sum of two numbers."""


def calculate_sum(a, b):
    """Calculate and return the sum of two numbers."""
    result = a + b
    return result


TOTAL = calculate_sum(5, 3)
print("The sum is:", TOTAL)
