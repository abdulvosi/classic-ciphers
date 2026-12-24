from ciphers import affine_decrypt, affine_encrypt, atbash, caesar_decrypt, caesar_encrypt


def ask_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Введите целое число")


def main():
    while True:
        print("\n1 - Цезарь\n2 - Атбаш\n3 - Аффинный\n0 - выход")
        cipher = input("Шифр: ").strip()
        if cipher == "0":
            return
        if cipher not in ("1", "2", "3"):
            print("Нет такого пункта")
            continue
        if cipher == "2":
            print("Результат:", atbash(input("Текст: ")))
            continue

        encrypt = input("1 - зашифровать, 2 - расшифровать: ").strip() != "2"
        text = input("Текст: ")
        if cipher == "1":
            shift = ask_number("Сдвиг: ")
            print("Результат:", (caesar_encrypt if encrypt else caesar_decrypt)(text, shift))
        else:
            a, b = ask_number("Ключ a: "), ask_number("Ключ b: ")
            try:
                print("Результат:", (affine_encrypt if encrypt else affine_decrypt)(text, a, b))
            except ValueError as error:
                print(error)


if __name__ == "__main__":
    main()
