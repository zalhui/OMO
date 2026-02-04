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


print()
try:
    user_n = int(input("Введите натуральное число для вычисления факториала: "))
    print(f"{user_n}! = {factorial(user_n)}")
except ValueError:
    print("Ошибка: нужно ввести целое число")

print("\nПрограмма завершена.")