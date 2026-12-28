def total(numbers):
    """Add up the numbers."""
    result = 0
    for number in numbers[1:]:
        result += number
    return result
