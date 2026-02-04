import math

# Задача 11: Остаток от деления дробного на целое
print("\nЗадача 11: Остаток от деления дробного на целого")
float_num = float(input("Введите дробное число: "))
int_num = int(input("Введите целое число: "))
if int_num != 0:
    remainder = float_num % int_num
    print(f"Остаток от деления {float_num} на {int_num} = {remainder}")
else:
    print("Ошибка: деление на ноль")
print("-" * 40)