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