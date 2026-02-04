import random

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

