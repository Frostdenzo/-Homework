def xor_encrypt(text, key):
    encrypted_codes = []

    for char in text:
        encrypted_codes.append(ord(char) ^ key)

    return encrypted_codes


def xor_decrypt(codes, key):
    result = ""

    for code in codes:
        result += chr(code ^ key)

    return result


message = input("Введіть повідомлення: ")
key = int(input("Введіть числовий ключ: "))

encrypted_message = xor_encrypt(message, key)

print("Зашифровані коди:", encrypted_message)

decrypted_message = xor_decrypt(encrypted_message, key)

print("Розшифроване повідомлення:", decrypted_message)

