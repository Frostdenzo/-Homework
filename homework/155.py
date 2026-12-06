def minimum_of_five(a, b, c, d, e):
    return min(a, b, c, d, e)


a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
c = float(input("Введіть третє число: "))
d = float(input("Введіть четверте число: "))
e = float(input("Введіть п’яте число: "))

result = minimum_of_five(a, b, c, d, e)

print("Мінімальне число:", result)
