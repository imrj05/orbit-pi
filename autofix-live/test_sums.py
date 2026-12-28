from sums import largest, total

assert total([]) == 0
assert total([1, 2, 3]) == 6, f"total([1, 2, 3]) is {total([1, 2, 3])}, not 6"
assert largest([]) is None
assert largest([3, 9, 4]) == 9, f"largest([3, 9, 4]) is {largest([3, 9, 4])}, not 9"
print("ok")
