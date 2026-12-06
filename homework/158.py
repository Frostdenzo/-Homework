def find_min(numbers):
    minimum = numbers[0]

    for number in numbers:
        if number < minimum:
            minimum = number

    return minimum


numbers = [7, -2, 5, 0]

print(find_min(numbers))
