print("=" * 40)
print("ЗАДАЧА 1")
print("=" * 40)

class Furniture:
    def __init__(self, brand, name, price):
        self.brand = brand
        self.name = name
        self.price = price
    
    def show_info(self):
        return f"Марка: {self.brand}, Название: {self.name}, Цена: {self.price} руб."

class Table(Furniture):
    def __init__(self, brand, name, price, has_back, legs_count):
        super().__init__(brand, name, price)
        self.has_back = has_back  # True/False
        self.legs_count = legs_count
    
    def show_info(self):
        base_info = super().show_info()
        back_text = "со спинкой" if self.has_back else "без спинки"
        return f"{base_info}, {back_text}, Количество ножек: {self.legs_count}"

# Пример использования
table1 = Table("IKEA", "Обеденный стол", 5000, True, 4)
print("Информация о столе:")
print(table1.show_info())

print("\n" + "=" * 40)
print("ЗАДАЧА 2")
print("=" * 40)

class Vehicle:
    def __init__(self, name, speed, cost_per_km):
        self.name = name
        self.speed = speed  # км/ч
        self.cost_per_km = cost_per_km  # стоимость за км
    
    def calculate_time(self, distance):
        return distance / self.speed
    
    def calculate_cost(self, distance, passengers, cargo_weight):
        # Базовая стоимость + дополнительные расходы
        base_cost = distance * self.cost_per_km
        passenger_cost = passengers * 10  # условная стоимость пассажира
        cargo_cost = cargo_weight * 5     # условная стоимость груза
        return base_cost + passenger_cost + cargo_cost

class Car(Vehicle):
    def __init__(self):
        super().__init__("Автомобиль", 60, 10)

class Bicycle(Vehicle):
    def __init__(self):
        super().__init__("Велосипед", 15, 2)

class Cart(Vehicle):
    def __init__(self):
        super().__init__("Повозка", 8, 5)

# Пример использования
distance = 100  # км
passengers = 2
cargo_weight = 50  # кг

vehicles = [Car(), Bicycle(), Cart()]
for vehicle in vehicles:
    time = vehicle.calculate_time(distance)
    cost = vehicle.calculate_cost(distance, passengers, cargo_weight)
    print(f"{vehicle.name}: Время = {time:.2f} ч, Стоимость = {cost:.2f} руб.")

print("\n" + "=" * 40)
print("ЗАДАЧА 3")
print("=" * 40)

class Pet:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age
    
    def show_info(self):
        return f"{self.species} по имени {self.name}, возраст: {self.age} лет"

class Dog(Pet):
    def __init__(self, name, age, breed):
        super().__init__(name, "Собака", age)
        self.breed = breed
    
    def show_info(self):
        return f"{super().show_info()}, порода: {self.breed}"

class Cat(Pet):
    def __init__(self, name, age, color):
        super().__init__(name, "Кошка", age)
        self.color = color
    
    def show_info(self):
        return f"{super().show_info()}, цвет: {self.color}"

class Parrot(Pet):
    def __init__(self, name, age, can_talk):
        super().__init__(name, "Попугай", age)
        self.can_talk = can_talk
    
    def show_info(self):
        talk_ability = "разговаривает" if self.can_talk else "не разговаривает"
        return f"{super().show_info()}, {talk_ability}"

# Пример использования
pets = [
    Dog("Бобик", 3, "Овчарка"),
    Cat("Мурка", 2, "рыжий"),
    Parrot("Кеша", 1, True)
]

print("Домашние животные:")
for pet in pets:
    print(pet.show_info())

print("\n" + "=" * 40)
print("ЗАДАЧА 4")
print("=" * 40)

from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    @abstractmethod
    def draw(self):
        pass
    
    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        print(f"Фигура перемещена на ({dx}, {dy}). Новая позиция: ({self.x}, {self.y})")

class Square(Shape):
    def __init__(self, x, y, side):
        super().__init__(x, y)
        self.side = side
    
    def draw(self):
        print(f"Рисуем квадрат в точке ({self.x}, {self.y}) со стороной {self.side}")
    
    def show_info(self):
        return f"Квадрат: верхний левый угол ({self.x}, {self.y}), сторона = {self.side}"

class Circle(Shape):
    def __init__(self, x, y, radius):
        super().__init__(x, y)
        self.radius = radius
    
    def draw(self):
        print(f"Рисуем окружность с центром ({self.x}, {self.y}) и радиусом {self.radius}")
    
    def show_info(self):
        return f"Окружность: центр ({self.x}, {self.y}), радиус = {self.radius}"

class Ellipse(Shape):
    def __init__(self, x1, y1, x2, y2):
        super().__init__(x1, y1)
        self.x2 = x2
        self.y2 = y2
    
    def draw(self):
        print(f"Рисуем эллипс в прямоугольнике ({self.x}, {self.y}) - ({self.x2}, {self.y2})")
    
    def show_info(self):
        return f"Эллипс: ограничивающий прямоугольник ({self.x}, {self.y}) - ({self.x2}, {self.y2})"

# Пример использования
shapes = [
    Square(10, 10, 50),
    Circle(100, 100, 30),
    Ellipse(50, 50, 150, 100)
]

print("Фигуры:")
for shape in shapes:
    shape.draw()

print("\nПеремещение фигур:")
for shape in shapes:
    shape.move(10, 5)

print("\n" + "=" * 40)
print("ЗАДАЧА 5")
print("=" * 40)

class Man:
    def __init__(self, last_name, initials, phone, address, age):
        self.last_name = last_name
        self.initials = initials
        self.phone = phone
        self.address = address
        self.age = age
    
    def show_info(self):
        return f"{self.last_name} {self.initials}, тел: {self.phone}, адрес: {self.address}, возраст: {self.age}"

class Manager(Man):
    def __init__(self, last_name, initials, phone, address, age, department, subordinates):
        super().__init__(last_name, initials, phone, address, age)
        self.department = department
        self.subordinates = subordinates
    
    def show_info(self):
        base_info = super().show_info()
        return f"{base_info}, отдел: {self.department}, подчиненных: {self.subordinates}"

class Secretary(Man):
    def __init__(self, last_name, initials, phone, address, age, boss_last_name):
        super().__init__(last_name, initials, phone, address, age)
        self.boss_last_name = boss_last_name
    
    def show_info(self):
        base_info = super().show_info()
        return f"{base_info}, начальник: {self.boss_last_name}"

# Ввод данных с клавиатуры
print("Введите данные менеджеров:")
managers = []
secretaries = []

n_managers = int(input("Сколько менеджеров добавить? "))
for i in range(n_managers):
    print(f"\nМенеджер {i+1}:")
    last_name = input("Фамилия: ")
    initials = input("Инициалы: ")
    phone = input("Телефон: ")
    address = input("Адрес: ")
    age = input("Возраст: ")
    department = input("Отдел: ")
    subordinates = input("Количество подчиненных: ")
    
    manager = Manager(last_name, initials, phone, address, age, department, subordinates)
    managers.append(manager)

n_secretaries = int(input("\nСколько секретарей добавить? "))
for i in range(n_secretaries):
    print(f"\nСекретарь {i+1}:")
    last_name = input("Фамилия: ")
    initials = input("Инициалы: ")
    phone = input("Телефон: ")
    address = input("Адрес: ")
    age = input("Возраст: ")
    boss_last_name = input("Фамилия начальника: ")
    
    secretary = Secretary(last_name, initials, phone, address, age, boss_last_name)
    secretaries.append(secretary)

# Вывод данных
print("\n" + "=" * 40)
print("МЕНЕДЖЕРЫ:")
for manager in managers:
    print(manager.show_info())

print("\n" + "=" * 40)
print("СЕКРЕТАРИ:")
for secretary in secretaries:
    print(secretary.show_info())

print("\n" + "=" * 40)
print("ЗАДАЧА 6")
print("=" * 40)

class Book:
    def __init__(self, author, title, publisher, year, pages):
        self.author = author
        self.title = title
        self.publisher = publisher
        self.year = year
        self.pages = pages
    
    def __str__(self):
        return f"'{self.title}' - {self.author}, {self.publisher}, {self.year}, {self.pages} стр."

# Создаем массив книг
books = [
    Book("Толстой Л.Н.", "Война и мир", "Эксмо", 2020, 1225),
    Book("Толстой Л.Н.", "Анна Каренина", "АСТ", 2019, 864),
    Book("Достоевский Ф.М.", "Преступление и наказание", "Эксмо", 2021, 672),
    Book("Пушкин А.С.", "Евгений Онегин", "Азбука", 2018, 320),
    Book("Толстой Л.Н.", "Детство. Отрочество. Юность", "АСТ", 2020, 448),
    Book("Достоевский Ф.М.", "Идиот", "Эксмо", 2019, 640),
    Book("Гоголь Н.В.", "Мертвые души", "Азбука", 2021, 352)
]

print("Список всех книг:")
for i, book in enumerate(books, 1):
    print(f"{i}. {book}")

# а) Список книг заданного автора
author = input("\nВведите автора для поиска: ")
print(f"\nКниги автора '{author}':")
found = False
for book in books:
    if book.author.lower() == author.lower():
        print(f"• {book}")
        found = True
if not found:
    print("Книги этого автора не найдены.")

# б) Список книг заданного издательства
publisher = input("\nВведите издательство для поиска: ")
print(f"\nКниги издательства '{publisher}':")
found = False
for book in books:
    if book.publisher.lower() == publisher.lower():
        print(f"• {book}")
        found = True
if not found:
    print("Книги этого издательства не найдены.")