def triangle_down(n):
    for i in range(n):
        print(" " * (n - i - 1) + "* " * (i + 1))


def triangle_up(n):
    for i in range(n):
        print(" " * i + "* " * (n - i))


def square(n):
    for i in range(n):
        print("* " * n)


def right_triangle(n):
    for i in range(1, n + 1):
        print("* " * i)


while True:
    print("\nМеню:")
    print("1 — квадрат")
    print("2 — трикутник вершиною вниз")
    print("3 — трикутник вершиною вгору")
    print("4 — прямокутний трикутник")
    print("0 — вихід")

    choice = input("Оберіть фігуру: ")

    if choice == "0":
        print("Програму завершено.")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Такого пункту меню немає.")
        continue

    n = int(input("Введіть розмір фігури: "))

    if choice == "1":
        square(n)
    elif choice == "2":
        triangle_down(n)
    elif choice == "3":
        triangle_up(n)
    elif choice == "4":
        right_triangle(n)

