print("=" * 40)
print("ЗАДАЧА 1")
print("=" * 40)
# Создаем список
my_list = [1, 2, 3, 4, 5]
print("Исходный список:", my_list)

# Обращение к элементу по индексу
print("Элемент с индексом 2:", my_list[2])

# Замена элемента
my_list[1] = 20
print("После замены второго элемента на 20:", my_list)

# Добавление элемента
my_list.append(6)
print("После добавления 6:", my_list)

# Удаление элемента
my_list.remove(20)
print("После удаления 20:", my_list)

# Дублирование списка
copy_list = my_list[:]
print("Дубликат списка:", copy_list)

print("\n" + "=" * 40)
print("ЗАДАЧА 2")
print("=" * 40)
N = int(input("Введите количество элементов N: "))
numbers = []
for i in range(N):
    num = int(input(f"Введите элемент {i+1}: "))
    numbers.append(num)

min_value = numbers[0]
min_index = 0
for i in range(1, len(numbers)):
    if numbers[i] < min_value:
        min_value = numbers[i]
        min_index = i

print(f"Список: {numbers}")
print(f"Минимальный элемент: {min_value}")
print(f"Индекс минимального элемента: {min_index}")

print("\n" + "=" * 40)
print("ЗАДАЧА 3")
print("=" * 40)
numbers = list(map(int, input("Введите целые числа через пробел: ").split()))
positive = []
negative_zero = []

for num in numbers:
    if num > 0:
        positive.append(num)
    else:
        negative_zero.append(num)

print(f"Исходный список: {numbers}")
print(f"Положительные элементы: {positive}")
print(f"Остальные элементы: {negative_zero}")

print("\n" + "=" * 40)
print("ЗАДАЧА 4")
print("=" * 40)
n = int(input("Введите длину списка n: "))
D = []
for i in range(n):
    element = int(input(f"Введите элемент D[{i}]: "))
    D.append(element)

sum_odd = 0
for i in range(1, n, 2):
    sum_odd += D[i]

print(f"Список D: {D}")
print(f"Сумма элементов с нечетными индексами: {sum_odd}")

print("\n" + "=" * 40)
print("ЗАДАЧА 5")
print("=" * 40)
elements = list(map(int, input("Введите 8 чисел через пробел: ").split()))

if len(elements) != 8:
    print("Нужно ввести ровно 8 чисел!")
else:
    for i in range(8):
        if elements[i] < 15:
            elements[i] = elements[i] * 2
    
    print(f"Преобразованный массив: {elements}")

print("\n" + "=" * 40)
print("ЗАДАЧА 6")
print("=" * 40)
list1 = list(map(int, input("Введите числа первого списка через пробел: ").split()))
list2 = list(map(int, input("Введите числа второго списка через пробел: ").split()))

# Находим общие элементы
common = []
for num in list1:
    if num in list2 and num not in common:
        common.append(num)

# Сортируем
common.sort()

print(f"Общие элементы в порядке возрастания: {common}")