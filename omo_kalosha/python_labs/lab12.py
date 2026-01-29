import abc

class Class1(abc.ABC):
    """Абстрактный базовый класс с абстрактным методом"""
    
    def __init__(self, val):
        """Конструктор базового класса"""
        self.x = val
    
    @abc.abstractmethod  # Декоратор для абстрактного метода
    def func(self):
        """Абстрактный метод - должен быть реализован в дочерних классах"""
        raise NotImplementedError("Нельзя вызывать абстрактный метод")
    
    def show_value(self):
        """Неабстрактный метод - может использоваться в дочерних классах"""
        print(f"Значение x: {self.x}")


class Class2(Class1):
    """Дочерний класс, который НЕ реализует абстрактный метод"""
    
    def another_func(self):
        """Определяем другой метод"""
        print(f"Отрицательное значение: {-self.x}")


class Class3(Class2):
    """Дочерний класс, который реализует абстрактный метод"""
    
    def func(self):
        """Переопределяем абстрактный метод"""
        print(f"Значение из func(): {self.x}")


class Class4(Class1):
    """Еще один дочерний класс с полной реализацией"""
    
    def func(self):
        """Альтернативная реализация абстрактного метода"""
        print(f"[Class4] x = {self.x}, квадрат = {self.x ** 2}")
    
    def additional_method(self):
        """Дополнительный метод"""
        print(f"[Class4] Дополнительная информация: {self.x * 2}")


def demonstrate_abstract_classes():
    """Демонстрация работы с абстрактными классами"""
    
    print("=== Демонстрация абстрактных классов ===")
    
    # Попытка создать экземпляр абстрактного класса Class1
    print("\n1. Попытка создать экземпляр Class1:")
    try:
        c1 = Class1(10)  # Ошибка! Класс абстрактный
    except TypeError as msg:
        print(f"Ошибка: {msg}")
    
    # Попытка создать экземпляр Class2 (не реализован абстрактный метод)
    print("\n2. Попытка создать экземпляр Class2:")
    try:
        c2 = Class2(20)  # Ошибка! Унаследованный класс тоже абстрактный
    except TypeError as msg:
        print(f"Ошибка: {msg}")
    
    # Создание экземпляра Class3 (абстрактный метод реализован)
    print("\n3. Создание экземпляра Class3:")
    c3 = Class3(30)
    c3.func()           # Вывод: 30
    c3.another_func()   # Вывод: -30
    c3.show_value()     # Вызов унаследованного метода
    
    # Создание экземпляра Class4
    print("\n4. Создание экземпляра Class4:")
    c4 = Class4(40)
    c4.func()           # Вызов реализованного метода
    c4.show_value()     # Вызов унаследованного метода
    c4.additional_method()  # Вызов собственного метода
    
    # Демонстрация полиморфизма
    print("\n5. Демонстрация полиморфизма:")
    objects = [c3, c4]
    
    for i, obj in enumerate(objects, 1):
        print(f"\nОбъект {i} ({type(obj).__name__}):")
        obj.func()  # Вызовется соответствующая реализация метода
    
    # Проверка типа объектов
    print("\n6. Проверка типов объектов:")
    print(f"c3 является экземпляром Class1: {isinstance(c3, Class1)}")
    print(f"c3 является экземпляром Class2: {isinstance(c3, Class2)}")
    print(f"c3 является экземпляром Class3: {isinstance(c3, Class3)}")
    print(f"c4 является экземпляром Class1: {isinstance(c4, Class1)}")
    
    # Проверка абстрактности классов
    print("\n7. Проверка абстрактности классов:")
    print(f"Class1 абстрактный: {abc.ABC in Class1.__bases__}")
    print(f"Метод func абстрактный в Class1: {Class1.func.__isabstractmethod__}")
    print(f"Class2 абстрактный: {Class2.__abstractmethods__ != set()}")
    print(f"Class3 абстрактный: {Class3.__abstractmethods__ != set()}")


# Практический пример с геометрическими фигурами
print("\n" + "="*60)
print("ПРАКТИЧЕСКИЙ ПРИМЕР: ГЕОМЕТРИЧЕСКИЕ ФИГУРЫ")
print("="*60)

class Shape(abc.ABC):
    """Абстрактный класс для геометрических фигур"""
    
    def __init__(self, name):
        self.name = name
    
    @abc.abstractmethod
    def area(self):
        """Абстрактный метод для вычисления площади"""
        pass
    
    @abc.abstractmethod
    def perimeter(self):
        """Абстрактный метод для вычисления периметра"""
        pass
    
    def display_info(self):
        """Неабстрактный метод для вывода информации"""
        print(f"\nФигура: {self.name}")
        print(f"Площадь: {self.area():.2f}")
        print(f"Периметр: {self.perimeter():.2f}")


class Rectangle(Shape):
    """Класс прямоугольника"""
    
    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Класс круга"""
    
    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        import math
        return 2 * math.pi * self.radius


# Создаем фигуры и демонстрируем их работу
print("\nСоздаем геометрические фигуры:")

try:
    # shape = Shape("Абстрактная")  # Ошибка!
    # shape.display_info()
    pass
except TypeError as e:
    print(f"Нельзя создать абстрактную фигуру: {e}")

rect = Rectangle(5, 10)
circle = Circle(7)

# Используем полиморфизм
shapes = [rect, circle]
for shape in shapes:
    shape.display_info()


# Запуск основной демонстрации
if __name__ == "__main__":
    demonstrate_abstract_classes()