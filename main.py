"""Command-line entry point for the Python Data Analyzer.

Usage:
    python main.py 4 8 15 16 23 42     # numbers as arguments
    python main.py                     # prompts for numbers interactively
"""

import sys

from analyzer import analyze


def parse_numbers(tokens):
    """Convert text tokens into floats, raising ValueError on bad input."""
    numbers = []
    for token in tokens:
        try:
            numbers.append(float(token))
        except ValueError:
            raise ValueError(f"'{token}' is not a valid number") from None
    return numbers


def read_tokens(argv):
    """Use command-line arguments if given, otherwise ask the user."""
    if argv:
        return argv
    text = input("Enter numbers separated by spaces or commas: ")
    return text.replace(",", " ").split()


def format_number(value):
    """Show whole numbers without a trailing .0 and others with 2 decimals."""
    if value is None:
        return "n/a"
    if float(value).is_integer():
        return str(int(value))
    return f"{value:.2f}"


def print_report(stats):
    print("=== Data Analysis Report ===")
    if stats["count"] == 0:
        print("The dataset is empty - nothing to analyze.")
        return
    print(f"Number of values:     {stats['count']}")
    print(f"Average:              {format_number(stats['average'])}")
    print(f"Minimum:              {format_number(stats['min'])}")
    print(f"Maximum:              {format_number(stats['max'])}")
    print(f"Range:                {format_number(stats['range'])}")
    print(f"Values above average: {stats['above_average']}")


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    try:
        numbers = parse_numbers(read_tokens(argv))
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    print_report(analyze(numbers))
    return 0


if __name__ == "__main__":
    sys.exit(main())
