print("\n" + "=" * 40)
print("ЗАДАЧА 6")
print("=" * 40)
list1 = list(map(int, input("Введите числа первого списка через пробел: ").split()))
list2 = list(map(int, input("Введите числа второго списка через пробел: ").split()))

common = []
for num in list1:
    if num in list2 and num not in common:
        common.append(num)

common.sort()

print(f"Общие элементы в порядке возрастания: {common}")