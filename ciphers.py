"""Классические шифры: Цезаря, Атбаш и аффинный. Русский и латинский алфавиты."""

from math import gcd

RUSSIAN = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
LATIN = "abcdefghijklmnopqrstuvwxyz"


def _replace_letters(text, new_index):
    """Меняет каждую букву по правилу new_index(номер, размер алфавита), остальное не трогает."""
    result = []
    for char in text:
        lower = char.lower()
        alphabet = next((a for a in (RUSSIAN, LATIN) if lower in a), None)
        if alphabet is None:
            result.append(char)
            continue
        size = len(alphabet)
        new = alphabet[new_index(alphabet.index(lower), size) % size]
        result.append(new.upper() if char.isupper() else new)
    return "".join(result)


def caesar_encrypt(text, shift):
    return _replace_letters(text, lambda x, size: x + shift)


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


def atbash(text):
    """Шифрует и расшифровывает: повторное применение возвращает исходный текст."""
    return _replace_letters(text, lambda x, size: size - 1 - x)


def _check_affine_key(a):
    for alphabet in (RUSSIAN, LATIN):
        if gcd(a, len(alphabet)) != 1:
            raise ValueError("Ключ a не должен делиться на 2, 3, 11 и 13")


def affine_encrypt(text, a, b):
    _check_affine_key(a)
    return _replace_letters(text, lambda x, size: a * x + b)


def affine_decrypt(text, a, b):
    _check_affine_key(a)
    return _replace_letters(text, lambda y, size: pow(a, -1, size) * (y - b))
