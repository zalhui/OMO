class Passport:
    """Базовый класс Паспорт"""
    
    def __init__(self, last_name, first_name, patronymic, birth_date, series, number):
        """Конструктор базового класса"""
        self.last_name = last_name
        self.first_name = first_name
        self.patronymic = patronymic
        self.birth_date = birth_date
        self.series = series
        self.number = number
    
    def print_info(self):
        """Вывод информации о паспорте"""
        print("=== Паспорт гражданина ===")
        print(f"ФИО: {self.last_name} {self.first_name} {self.patronymic}")
        print(f"Дата рождения: {self.birth_date}")
        print(f"Серия и номер: {self.series} {self.number}")


class ForeignPassport(Passport):
    """Производный класс Заграничный паспорт"""
    
    def __init__(self, last_name, first_name, patronymic, birth_date, 
                 series, number, foreign_series, foreign_number, visa_info=None):
        """Конструктор класса Заграничный паспорт"""
        # Вызываем конструктор базового класса
        super().__init__(last_name, first_name, patronymic, birth_date, series, number)
        self.foreign_series = foreign_series
        self.foreign_number = foreign_number
        self.visa_info = visa_info if visa_info else []
    
    def print_info(self):
        """Вывод информации о загранпаспорте (переопределенный метод)"""
        print("=== Заграничный паспорт ===")
        print(f"ФИО: {self.last_name} {self.first_name} {self.patronymic}")
        print(f"Дата рождения: {self.birth_date}")
        print(f"Паспорт РФ: {self.series} {self.number}")
        print(f"Загранпаспорт: {self.foreign_series} {self.foreign_number}")
        
        if self.visa_info:
            print("Информация о визах:")
            for visa in self.visa_info:
                print(f"  - {visa}")
        else:
            print("Визы отсутствуют")


class PassportList:
    """Класс для хранения списка паспортов"""
    
    def __init__(self):
        """Конструктор списка паспортов"""
        self.passports = []
    
    def add_passport(self, passport):
        """Добавление паспорта в список"""
        self.passports.append(passport)
        print(f"Добавлен паспорт: {passport.last_name} {passport.first_name}")
    
    def print_all_info(self):
        """Вывод информации о всех паспортах"""
        if not self.passports:
            print("Список паспортов пуст")
            return
        
        print("\n" + "="*50)
        print("СПИСОК ВСЕХ ПАСПОРТОВ:")
        print("="*50)
        
        for i, passport in enumerate(self.passports, 1):
            print(f"\n{i}. ", end="")
            passport.print_info()
    
    def count_by_type(self):
        """Подсчет количества паспортов каждого типа"""
        regular_count = 0
        foreign_count = 0
        
        for passport in self.passports:
            if isinstance(passport, ForeignPassport):
                foreign_count += 1
            elif isinstance(passport, Passport):
                regular_count += 1
        
        print("\n" + "="*50)
        print("СТАТИСТИКА ПО ТИПАМ ПАСПОРТОВ:")
        print(f"Обычных паспортов: {regular_count}")
        print(f"Заграничных паспортов: {foreign_count}")
        print(f"Всего документов: {len(self.passports)}")


def main():
    """Основная функция программы"""
    
    # Создаем список паспортов
    passport_list = PassportList()
    
    # Создаем несколько обычных паспортов
    passport1 = Passport(
        "Иванов", 
        "Иван", 
        "Иванович",
        "15.05.1990",
        "45 01",
        "123456"
    )
    
    passport2 = Passport(
        "Петрова", 
        "Мария", 
        "Сергеевна",
        "22.11.1985",
        "46 02",
        "654321"
    )
    
    # Создаем заграничные паспорта
    foreign_passport1 = ForeignPassport(
        "Иванов", 
        "Иван", 
        "Иванович",
        "15.05.1990",
        "45 01",
        "123456",
        "72",
        "345678",
        ["Шенгенская виза (2023-2024)", "Виза США (2022-2023)"]
    )
    
    foreign_passport2 = ForeignPassport(
        "Сидоров", 
        "Алексей", 
        "Дмитриевич",
        "30.07.1995",
        "47 03",
        "789012",
        "73",
        "456789"
    )
    
    # Добавляем паспорта в список
    print("\nДобавляем паспорта в список:")
    passport_list.add_passport(passport1)
    passport_list.add_passport(passport2)
    passport_list.add_passport(foreign_passport1)
    passport_list.add_passport(foreign_passport2)
    
    # Выводим информацию о всех паспортах
    passport_list.print_all_info()
    
    # Выводим статистику
    passport_list.count_by_type()
    
    # Демонстрация полиморфизма
    print("\n" + "="*50)
    print("ДЕМОНСТРАЦИЯ ПОЛИМОРФИЗМА:")
    print("="*50)
    
    # Создаем список для демонстрации полиморфизма
    documents = [passport1, foreign_passport1, passport2]
    
    for i, doc in enumerate(documents, 1):
        print(f"\nДокумент {i}:")
        doc.print_info()  # Будет вызван соответствующий метод для каждого типа


# Запуск программы
if __name__ == "__main__":
    main()