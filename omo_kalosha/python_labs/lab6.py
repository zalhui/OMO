# Задача 1: Функция для подсчета количества цифр числа
def count_digits(number):
    """Возвращает количество цифр в числе"""
    # Преобразуем число в строку и убираем минус, если число отрицательное
    num_str = str(abs(number))
    return len(num_str)

# Задача 2: Функция для вычисления факториала
def factorial(n):
    """Возвращает факториал натурального числа N"""
    if n < 0:
        return "Факториал отрицательного числа не существует"
    elif n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

# Проверка работы функций
print("=== Проверка работы функций ===")

# Проверка функции count_digits
print("\n1. Подсчет цифр в числе:")
test_numbers = [123, -4567, 0, 999999, 42]
for num in test_numbers:
    digits = count_digits(num)
    print(f"Число {num} содержит {digits} цифр")

# Проверка функции factorial
print("\n2. Вычисление факториала:")
test_factorials = [0, 1, 5, 7, -3]
for n in test_factorials:
    fact_result = factorial(n)
    print(f"{n}! = {fact_result}")

# Примеры использования с вводом от пользователя
print("\n=== Примеры с пользовательским вводом ===")

# Пример для функции count_digits
try:
    user_num = int(input("Введите число для подсчета цифр: "))
    print(f"Число {user_num} содержит {count_digits(user_num)} цифр")
except ValueError:
    print("Ошибка: нужно ввести целое число")

# Пример для функции factorial
print()
try:
    user_n = int(input("Введите натуральное число для вычисления факториала: "))
    print(f"{user_n}! = {factorial(user_n)}")
except ValueError:
    print("Ошибка: нужно ввести целое число")

print("\nПрограмма завершена.")