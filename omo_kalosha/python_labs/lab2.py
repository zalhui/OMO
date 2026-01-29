# Задача 1
print("=== Задача 1 ===")
number = float(input("Введите число: "))
if number > 0:
    print("1")
else:
    print("-1")

print()  # Пустая строка для разделения

# Задача 2
print("=== Задача 2 ===")
num1 = float(input("Введите первое вещественное число: "))
num2 = float(input("Введите второе вещественное число: "))

if num1 > num2:
    print(f"Наибольшее число: {num1}")
elif num2 > num1:
    print(f"Наибольшее число: {num2}")
else:
    print("Числа равны")

print()  # Пустая строка для разделения

# Задача 3
print("=== Задача 3 ===")
a = int(input("Введите первое целое число: "))
b = int(input("Введите второе целое число: "))
c = int(input("Введите третье целое число: "))
d = int(input("Введите четвертое целое число: "))

# Находим максимальное значение
max_num = a
if b > max_num:
    max_num = b
if c > max_num:
    max_num = c
if d > max_num:
    max_num = d

print(f"Максимальное число: {max_num}")