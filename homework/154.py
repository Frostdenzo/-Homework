def print_square(side_length, symbol, filled):
    for row in range(side_length):
        if filled or row == 0 or row == side_length - 1:
            print(symbol * side_length)
        elif side_length > 1:
            print(symbol + " " * (side_length - 2) + symbol)


side_length = int(input("Введіть довжину сторони квадрата: "))
symbol = input("Введіть символ: ")
filled_answer = input("Заповнений квадрат? (так/ні): ").strip().lower()

filled = filled_answer == "так"

print_square(side_length, symbol, filled)
