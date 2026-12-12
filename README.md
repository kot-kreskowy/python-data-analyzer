# Python Data Analyzer

## 1. Project description

Python Data Analyzer is a small command-line application that takes a list of numbers and prints basic statistics about it. It is the week 1 project of a weekly ML learning series, focused on core Python: functions, lists, input handling and splitting code into modules.

## 2. Features

- Accepts numbers as command-line arguments or from an interactive prompt (separated by spaces or commas)
- Supports whole numbers and decimals, including negative numbers
- Calculates:
  - average
  - minimum and maximum
  - range (maximum − minimum)
  - how many values are above the average
- Handles an empty dataset without crashing
- Shows a clear error message for invalid input such as `abc`
- Keeps the calculations in reusable functions (`analyzer.py`), separate from the command-line interface (`main.py`)

## 3. Requirements

- Python 3.8 or newer
- No external libraries; only the Python standard library is used

## 4. Installation

```bash
git clone <repository-url>
cd python-data-analyzer
```

There is nothing else to install. `requirements.txt` is empty because the project has no dependencies.

## 5. How to run the application

Pass the numbers as arguments:

```bash
python main.py 4 8 15 16 23 42
```

Or run it without arguments and type the numbers when asked:

```bash
python main.py
```

On some systems the command is `python3` instead of `python`.

The calculation functions can also be used from other Python code:

```python
from analyzer import calculate_average, analyze

calculate_average([1, 2, 3])   # 2.0
analyze([1, 2, 3])             # dictionary with all statistics
```

## 6. Example output

```text
$ python main.py 4 8 15 16 23 42
=== Data Analysis Report ===
Number of values:     6
Average:              18
Minimum:              4
Maximum:              42
Range:                38
Values above average: 2
```

Interactive input with decimals:

```text
$ python main.py
Enter numbers separated by spaces or commas: 2.5, 3, 7.25
=== Data Analysis Report ===
Number of values:     3
Average:              4.25
Minimum:              2.50
Maximum:              7.25
Range:                4.75
Values above average: 1
```

Empty dataset:

```text
$ python main.py
Enter numbers separated by spaces or commas:
=== Data Analysis Report ===
The dataset is empty - nothing to analyze.
```

Invalid input:

```text
$ python main.py 1 abc
Error: 'abc' is not a valid number
```

## 7. What I learned

- How to split a program into small, reusable functions that each do one thing
- How to keep the logic (`analyzer.py`) separate from input and output (`main.py`), so the functions can be reused and tested on their own
- How to deal with edge cases such as an empty list, which would otherwise cause a `ZeroDivisionError` or `ValueError`
- How to read input from command-line arguments (`sys.argv`) and from `input()`
- How to convert text to numbers safely with `try`/`except`
- How to use `if __name__ == "__main__":` so a file can be both run and imported
