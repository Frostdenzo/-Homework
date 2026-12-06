def is_palindrome(number):
    number = str(number)
    return number == number[::-1]


number = int(input("Введіть число: "))

if is_palindrome(number):
    print(True)
else:
    print(False)
