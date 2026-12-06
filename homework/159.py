def sum_range(start, end):
    if start > end:
        start, end = end, start

    total = 0
    for number in range(start, end + 1):
        total += number

    return total


print(sum_range(4, 8))
print(sum_range(8, 4))
