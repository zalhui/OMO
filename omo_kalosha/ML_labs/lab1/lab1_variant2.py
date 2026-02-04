#1 
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


count = 0
number = 1

while True:
    number += 1
    if is_prime(number):
        count += 1
        if count == 1001:
            print("1001-е простое число:", number)
            break


#2

text = input("\nВведите строку: ")

numbers = []
current_number = ""

for char in text:
    if char.isdigit():
        current_number += char
    else:
        if current_number != "":
            numbers.append(int(current_number))
            current_number = ""

# если строка заканчивается числом
if current_number != "":
    numbers.append(int(current_number))

print("Найденные числа в строке:")
for num in numbers:
    print(num)