class Equipment:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    
    def __str__(self):
        return f"Оборудование: {self.brand}, цена: {self.price}"
    
    def action(self):
        return "Выполняет базовое действие"

class Printer(Equipment):
    def __init__(self, brand, price, print_speed):
        super().__init__(brand, price)
        self.print_speed = print_speed
    
    def __str__(self):
        return f"Принтер {self.brand}, цена: {self.price}, скорость: {self.print_speed} стр/мин"
    
    def action(self):
        return "Печатает документы"

class Scaner(Equipment):
    def __init__(self, brand, price, resolution):
        super().__init__(brand, price)
        self.resolution = resolution
    
    def action(self):
        return "Сканирует изображения"

class Xerox(Equipment):
    def __init__(self, brand, price, color):
        super().__init__(brand, price)
        self.color = color
    
    def action(self):
        return "Делает копии документов"

# Создаем список оборудования
equipment_list = [
    Printer("HP LaserJet", 15000, 20),
    Scaner("Canon", 8000, 1200),
    Xerox("Xerox WorkCentre", 25000, True),
    Printer("Epson", 12000, 15),
    Scaner("Epson Perfection", 7500, 2400)
]

# Демонстрируем полиморфное поведение
print("\nСписок оборудования:")
for i, equip in enumerate(equipment_list, 1):
    print(f"{i}. {equip}")

print("\nДействия оборудования:")
for i, equip in enumerate(equipment_list, 1):
    print(f"{i}. {equip.brand}: {equip.action()}")

print("\nПроверка перегрузки метода __str__():")
print("-" * 40)
for equip in equipment_list:
    print(equip)
    print(f"Метод action(): {equip.action()}")
    print()