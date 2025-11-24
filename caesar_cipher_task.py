#!/usr/bin/env python3
"""Caesar Cipher
Користувач вводить рядок і число зсуву.
Програма шифрує текст, зміщуючи літери за алфавітом.
"""

def caesar_encrypt(text: str, shift: int) -> str:
    result = ""
    shift = shift % 26

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            encrypted = chr((ord(ch) - base + shift) % 26 + base)
            result += encrypted
        else:
            result += ch
    return result

def main():
    print("★ Завдання 4 — Шифр Цезаря")

    text = input("Введіть рядок для шифрування: ")

    while True:
        try:
            shift = int(input("Введіть число зсуву: "))
            break
        except ValueError:
            print("Будь ласка, введіть ціле число!")

    encrypted = caesar_encrypt(text, shift)
    print("Зашифрований рядок:", encrypted)

if __name__ == "__main__":
    main()
