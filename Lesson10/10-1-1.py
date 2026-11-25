text = input("Введите текст: ")
key = int(input("Введите ключ: "))
language = input("Введите язык (русский или английский): ").lower()


def caesar_cipher(text, key, language):
    if language in ["русский", "russian"]:
        alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    elif language in ["английский", "english"]:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
    else:
        return "Такого языка нет в опции"

    result = ""

    for symbol in text:
        letter = symbol.lower()

        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position + key) % len(alphabet)
            new_letter = alphabet[new_position]

            if symbol.isupper():
                new_letter = new_letter.upper()

            result += new_letter
        else:
            result += symbol

    return result


print(caesar_cipher(text, key, language))
