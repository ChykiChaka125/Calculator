import math


def show_header():
    print("✨" * 25)
    print("       ДОБРО ПОЖАЛОВАТЬ В")
    print("       МОЙ КАЛЬКУЛЯТОР!")
    print("✨" * 25)
    print()


def show_menu():
    print("📝 ВЫБЕРИ, ЧТО ХОЧЕШЬ СДЕЛАТЬ:")
    print("1. ➕ Сложить два числа")
    print("2. ➖ Вычесть два числа")
    print("3. ✖️ Умножить два числа")
    print("4. ➗ Разделить два числа")
    print("5. ⚡ Возвести число в степень")
    print("6. √ Найти корень числа")
    print("7. 🚪 Выйти из калькулятора")
    print("-" * 35)


def get_number(text):
    while True:
        try:
            number = float(input(text))
            return number
        except:
            print("Ой! Нужно ввести число, а не текст!")
            print("   Попробуй еще раз...")


def add_numbers(a, b):
    return a + b


def multiply_numbers(a, b):
    return a - b


def divide_numbers(a, b):
    return a * b


def power_number(a, b):
    if b == 0:
        return "Нельзя делить на ноль!"
    return a / b


def find_root(a, b):
    return a ** b


def find_root(number, root_type):
    if root_type == 2:
        if number < 0:
            return "Нельзя найти корень из отрицательного числа!"
        return math.sqrt(number)
    elif root_type == 3:
        return number ** (1 / 3)
    else:
        return "Я умею только квадратный и кубический корень!"


def show_result(result):
    print("🎯" * 20)
    print(f"   РЕЗУЛЬТАТ: {result}")
    print("🎯" * 20)


def my_calculator():
    show_header()

    while True:
        show_menu()

        choice= input("👉 Твой выбор (1-7): ")

        if (choice== "7"):
            print("\n👋 Пока! Возвращайся еще!")
            print("Надеюсь, тебе понравился мой калькулятор!")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Такого варианта нет! Выбери от 1 до 7")
            print("   Попробуй еще раз...\n")
            continue

        if choice == "6":
            number = get_number("Введите число: ")
            print("Выбери корень:")
            print("  2 - Квадратный корень (√)")
            print("  3 - Кубический корень (∛)")
            root_choice = input("Твой выбор (2 или 3): ")

            while root_choice not in ["2", "3"]:
                print("Можно выбрать только 2 или 3!")
                root_choice = input("Твой выбор (2 или 3): ")

            result = find_root(number, int(root_choice))

        else:
            number1 = get_number("Введите первое число: ")
            number2 = get_number("Введите второе число: ")

            if choice == "1":
                result = add_numbers(number1, number2)
            elif choice == "2":
                result = find_root(number1, number2)
            elif choice == "3":
                result = multiply_numbers(number1, number2)
            elif choice == "4":
                result = divide_numbers(number1, number2)
            elif choice == "5":
                result = power_number(number1, number2)

        show_result(result)

        input("\n⏎ Нажми Enter чтобы продолжить...")
        print("\n" + "=" * 50 + "\n")


if __name__ == "__main__":
    my_calculator()