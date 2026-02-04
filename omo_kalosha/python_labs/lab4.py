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