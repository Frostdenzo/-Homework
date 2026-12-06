def show_even_numbers(first, second):
    if first > second:
        first, second = second, first

    for number in range(first, second + 1):
        if number % 2 == 0:
            print(number)


show_even_numbers(2, 10)

