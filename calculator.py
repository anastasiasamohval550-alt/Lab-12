"""
Консольный калькулятор на Python
Поддерживает базовые операции, память, защиту от ошибок.
"""

import math

memory = None  # ячейка памяти

def show_menu():
    print("\n" + "="*40)
    print(" КАЛЬКУЛЯТОР".center(40))
    print("="*40)
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Возведение в степень (^)")
    print("6. Квадратный корень (v)")
    print("7. Проценты (%)")
    print("8. Работа с памятью")
    print("0. Выход")
    print("="*40)

def get_number(prompt):
    """Безопасный ввод числа с плавающей точкой."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("? Ошибка: введите число!")

def get_two_numbers():
    a = get_number("Введите первое число: ")
    b = get_number("Введите второе число: ")
    return a, b

def memory_menu():
    global memory
    print("\n--- ПАМЯТЬ ---")
    print(f"Текущее значение: {memory if memory is not None else 'пусто'}")
    print("1. Запомнить число")
    print("2. Использовать память как первое число")
    print("3. Использовать память как второе число")
    print("4. Очистить память")
    print("0. Назад")
    choice = input("Выберите действие: ")
    if choice == "1":
        val = get_number("Введите число для сохранения: ")
        memory = val
        print(f"? Число {val} сохранено в памяти")
    elif choice == "2":
        if memory is None:
            print("? Память пуста!")
            return None
        return memory
    elif choice == "3":
        if memory is None:
            print("? Память пуста!")
            return None
        return memory
    elif choice == "4":
        memory = None
        print("?? Память очищена")
    return None

def main():
    global memory
    while True:
        show_menu()
        choice = input("Ваш выбор: ")
        
        if choice == "0":
            print("До свидания!")
            break
        
        elif choice == "1":  # сложение
            a, b = get_two_numbers()
            print(f"Результат: {a} + {b} = {a + b}")
        
        elif choice == "2":  # вычитание
            a, b = get_two_numbers()
            print(f"Результат: {a} - {b} = {a - b}")
        
        elif choice == "3":  # умножение
            a, b = get_two_numbers()
            print(f"Результат: {a} * {b} = {a * b}")
        
        elif choice == "4":  # деление
            a, b = get_two_numbers()
            if b == 0:
                print("? Ошибка: деление на ноль!")
            else:
                print(f"Результат: {a} / {b} = {a / b}")
        
        elif choice == "5":  # степень
            a = get_number("Введите основание: ")
            b = get_number("Введите степень: ")
            print(f"Результат: {a} ^ {b} = {a ** b}")
        
        elif choice == "6":  # квадратный корень
            a = get_number("Введите число: ")
            if a < 0:
                print("? Ошибка: корень из отрицательного числа (в действительных числах)")
            else:
                print(f"v{a} = {math.sqrt(a)}")
        
        elif choice == "7":  # проценты (X% от Y)
            print("Найти X% от числа Y")
            x = get_number("Введите процент (X): ")
            y = get_number("Введите число (Y): ")
            result = (x / 100) * y
            print(f"{x}% от {y} = {result}")
        
        elif choice == "8":  # память
            mem_res = memory_menu()
            if mem_res is not None:
                print(f"Число из памяти: {mem_res}")
        
        else:
            print("? Неверный пункт меню. Попробуйте снова.")

if __name__ == "__main__":
    main()