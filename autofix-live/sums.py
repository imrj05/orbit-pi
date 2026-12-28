def total(numbers):
    """Add up the numbers."""
    result = 0
    for number in numbers:
        result += number
    return result


def largest(numbers):
    """The largest number, or None when there is none."""
    return max(numbers, default=None)
