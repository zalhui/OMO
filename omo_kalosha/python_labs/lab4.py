print("=" * 40)
print("ЗАДАЧА 1")
print("=" * 40)
s = input("Введите строку: ")
if len(s) > 0:
    s = "!" + s[1:-1] + "!"
print("Результат:", s)

print("\n" + "=" * 40)
print("ЗАДАЧА 2")
print("=" * 40)
word = input("Введите слово: ")
length = len(word)
if length > 0:
    first = word[0]
    last = word[-1]
    print(f"Длина: {length}")
    print(f"Первая буква: {first}")
    print(f"Последняя буква: {last}")
else:
    print("Слово пустое")

print("\n" + "=" * 40)
print("ЗАДАЧА 3")
print("=" * 40)
k = int(input("Введите максимальную длину (k): "))
text = input("Введите строку: ")
if len(text) > k:
    extra = text[k:]
    text = text[:k]
    print(f"Обрезанная строка: {text}")
    print(f"Лишние символы: {extra}")
else:
    print(f"Строка: {text}")

print("\n" + "=" * 40)
print("ЗАДАЧА 4")
print("=" * 40)
full_name = input("Введите два слова через пробел: ")
words = full_name.split()
if len(words) >= 2:
    print(f"Второе слово: {words[1]}")
else:
    print("Вы ввели меньше двух слов")

print("\n" + "=" * 40)
print("ЗАДАЧА 5")
print("=" * 40)
text = input("Введите слова через пробел: ")
words = text.split()
if words:
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    print(f"Самое длинное слово: {longest}")

print("\n" + "=" * 40)
print("ЗАДАЧА 6")
print("=" * 40)
text = input("Введите строку: ")
small = 0
big = 0
for char in text:
    if 'a' <= char <= 'z':
        small += 1
    elif 'A' <= char <= 'Z':
        big += 1
print(f"Маленьких английских букв: {small}")
print(f"Больших английских букв: {big}")