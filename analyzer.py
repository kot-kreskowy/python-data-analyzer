def calculate_average(numbers):
    return sum(numbers) / len(numbers)

def calculate_min(numbers):
    return min(numbers)

def calculate_max(numbers):
    return max(numbers)

def calculate_range(numbers):
    return calculate_max(numbers) - calculate_min(numbers)

def count_above_average(numbers):
    average = calculate_average(numbers)
    count = 0
    for number in number:
        if number > average:
            count += 1
    return count