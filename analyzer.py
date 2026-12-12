"""Reusable statistics functions for a list of numbers.

Every function returns None (or 0 for counts) when given an empty list,
so callers never have to worry about ZeroDivisionError or ValueError.
"""


def calculate_average(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def calculate_min(numbers):
    if not numbers:
        return None
    return min(numbers)


def calculate_max(numbers):
    if not numbers:
        return None
    return max(numbers)


def calculate_range(numbers):
    if not numbers:
        return None
    return calculate_max(numbers) - calculate_min(numbers)


def count_above_average(numbers):
    if not numbers:
        return 0
    average = calculate_average(numbers)
    return sum(1 for number in numbers if number > average)


def analyze(numbers):
    """Return all statistics for the dataset as a dictionary."""
    return {
        "count": len(numbers),
        "average": calculate_average(numbers),
        "min": calculate_min(numbers),
        "max": calculate_max(numbers),
        "range": calculate_range(numbers),
        "above_average": count_above_average(numbers),
    }
