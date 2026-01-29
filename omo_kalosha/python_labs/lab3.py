import random

# Задача 1: Сумма чисел от 1 до 100
print("=== Задача 1 ===")
sum_numbers = 0
for i in range(1, 101):
    sum_numbers += i
print(f"Сумма чисел от 1 до 100: {sum_numbers}")

print()  # Пустая строка для разделения

# Задача 2: Вычисление факториала
print("=== Задача 2 ===")
a = int(input("Введите число для вычисления факториала: "))
factorial = 1
if a < 0:
    print("Факториал отрицательного числа не определен")
elif a == 0:
    print(f"{a}! = 1")
else:
    for i in range(1, a + 1):
        factorial *= i
    print(f"{a}! = {factorial}")

print()  # Пустая строка для разделения

# Задача 3: Ряд Фибоначчи
print("=== Задача 3 ===")
n = int(input("Сколько чисел Фибоначчи вывести? "))
if n <= 0:
    print("Число должно быть положительным")
elif n == 1:
    print("1")
elif n == 2:
    print("1 1")
else:
    fib_sequence = [1, 1]
    for i in range(2, n):
        next_num = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_num)
    print("Ряд Фибоначчи:", " ".join(map(str, fib_sequence)))

print()  # Пустая строка для разделения

# Задача 4: Игра "Угадай число" (бесконечная версия)
print("=== Задача 4 ===")
secret_number = random.randint(1, 100)
print("Загадано число от 1 до 100. Угадайте его! Для выхода введите 'exit'")

attempts = 0
while True:
    user_input = input(f"Попытка {attempts + 1}. Введите число или 'exit': ")
    
    if user_input.lower() == 'exit':
        print(f"Игра окончена. Загаданное число было: {secret_number}")
        break
    
    try:
        guess = int(user_input)
        attempts += 1
        
        if guess < secret_number:
            print("Загаданное число БОЛЬШЕ")
        elif guess > secret_number:
            print("Загаданное число МЕНЬШЕ")
        else:
            print(f"Поздравляем! Вы угадали число {secret_number} за {attempts} попыток!")
            break
    except ValueError:
        print("Пожалуйста, введите целое число или 'exit'")

print()  # Пустая строка для разделения

# Задача 5: Наибольший общий делитель (НОД)
print("=== Задача 5 ===")
num1 = int(input("Введите первое целое число: "))
num2 = int(input("Введите второе целое число: "))

# Используем алгоритм Евклида
a, b = abs(num1), abs(num2)
while b:
    a, b = b, a % b

gcd = a
print(f"Наибольший общий делитель чисел {num1} и {num2}: {gcd}")

print()  # Пустая строка для разделения

# Задача 6: Игра "Угадай число" с 10 попытками
print("=== Задача 6 ===")
secret_number = random.randint(0, 100)
print("Загадано число от 0 до 100. Угадайте его за 10 попыток!")

for attempt in range(1, 11):
    try:
        guess = int(input(f"Попытка {attempt}/10. Введите число: "))
        
        if guess < secret_number:
            print("Загаданное число БОЛЬШЕ")
        elif guess > secret_number:
            print("Загаданное число МЕНЬШЕ")
        else:
            print(f"Поздравляем! Вы угадали число {secret_number} за {attempt} попыток!")
            break
    except ValueError:
        print("Пожалуйста, введите целое число")
        continue
else:
    print(f"Вы исчерпали все попытки. Загаданное число было: {secret_number}")