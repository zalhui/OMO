print("=" * 40)
print("ЗАДАЧА 1")
print("=" * 40)

# Вводим размеры матрицы
m = int(input("Введите количество строк m: "))
n = int(input("Введите количество столбцов n: "))

# Создаем исходный массив
original_matrix = []
print("Введите элементы матрицы построчно:")
for i in range(m):
    row = list(map(int, input(f"Строка {i+1} ({n} чисел через пробел): ").split()))
    if len(row) != n:
        print(f"Ошибка: нужно ввести ровно {n} чисел!")
        exit()
    original_matrix.append(row)

# Создаем новый массив
new_matrix = []
for i in range(m):
    new_row = []
    for j in range(n):
        if original_matrix[i][j] > 0:
            new_row.append(1)
        else:
            new_row.append(0)
    new_matrix.append(new_row)

# Выводим результаты
print("\nИсходный массив:")
for row in original_matrix:
    print(row)

print("\nНовый массив (положительные -> 1, остальные -> 0):")
for row in new_matrix:
    print(row)

print("\n" + "=" * 40)
print("ЗАДАЧА 2")
print("=" * 40)

n = int(input("Введите порядок квадратной матрицы n: "))
matrix = []
print("Введите матрицу построчно:")
for i in range(n):
    row = list(map(int, input(f"Строка {i+1}: ").split()))
    if len(row) != n:
        print(f"Ошибка: нужно ввести ровно {n} чисел!")
        exit()
    matrix.append(row)

# Вычисляем сумму первой строки (эталон)
magic_sum = sum(matrix[0])

# Проверяем суммы строк
is_magic = True
for i in range(n):
    if sum(matrix[i]) != magic_sum:
        is_magic = False
        break

# Проверяем суммы столбцов
if is_magic:
    for j in range(n):
        col_sum = 0
        for i in range(n):
            col_sum += matrix[i][j]
        if col_sum != magic_sum:
            is_magic = False
            break

# Проверяем главную диагональ
if is_magic:
    diag_sum = 0
    for i in range(n):
        diag_sum += matrix[i][i]
    if diag_sum != magic_sum:
        is_magic = False

# Проверяем побочную диагональ
if is_magic:
    diag_sum = 0
    for i in range(n):
        diag_sum += matrix[i][n-1-i]
    if diag_sum != magic_sum:
        is_magic = False

print("\nВведенная матрица:")
for row in matrix:
    print(row)

if is_magic:
    print(f"\nМатрица ЯВЛЯЕТСЯ магическим квадратом (сумма = {magic_sum})")
else:
    print("\nМатрица НЕ является магическим квадратом")

print("\n" + "=" * 40)
print("ЗАДАЧА 3")
print("=" * 40)

n = int(input("Введите количество строк n: "))
m = int(input("Введите количество столбцов m: "))

matrix = []
print("Введите элементы матрицы построчно:")
for i in range(n):
    row = list(map(int, input(f"Строка {i+1} ({m} чисел через пробел): ").split()))
    if len(row) != m:
        print(f"Ошибка: нужно ввести ровно {m} чисел!")
        exit()
    matrix.append(row)

print("\nИсходная матрица:")
for row in matrix:
    print(row)

# Сортируем каждую строку
sorted_matrix = []
for row in matrix:
    sorted_row = sorted(row)
    sorted_matrix.append(sorted_row)

print("\nМатрица с отсортированными строками:")
for row in sorted_matrix:
    print(row)