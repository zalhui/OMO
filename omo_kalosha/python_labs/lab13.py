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
