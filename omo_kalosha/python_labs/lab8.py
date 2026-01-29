class Student:
    """Класс для представления студента"""
    
    def __init__(self, full_name, group_number, progress):
        """Конструктор класса Student"""
        self.full_name = full_name
        self.group_number = group_number
        self.progress = progress  # список оценок
    
    def has_failing_grades(self):
        """Проверяет, есть ли у студента неудовлетворительные оценки (ниже 3)"""
        for grade in self.progress:
            if grade < 3:
                return True
        return False
    
    def get_average_grade(self):
        """Возвращает средний балл студента"""
        if len(self.progress) == 0:
            return 0
        return sum(self.progress) / len(self.progress)
    
    def __str__(self):
        """Строковое представление студента"""
        return f"{self.full_name} (группа {self.group_number}), оценки: {self.progress}"

def main():
    """Основная функция программы"""
    
    students = []
    
    # Ввод данных о студентах
    while True:
        print("\n" + "="*40)
        full_name = input("ФИО студента: ").strip()
        
        if not full_name:  # если пустая строка - завершаем ввод
            break
        
        group_number = input("Номер группы: ").strip()
        
        # Ввод оценок
        print("Введите оценки через пробел (например: 5 4 3 5):")
        progress_input = input().strip()
        
        try:
            # Преобразуем строку с оценками в список чисел
            if progress_input:
                progress = list(map(int, progress_input.split()))
            else:
                progress = []
            
            # Создаем объект студента и добавляем в список
            student = Student(full_name, group_number, progress)
            students.append(student)
            print(f"Студент {full_name} добавлен")
            
        except ValueError:
            print("Ошибка! Оценки должны быть целыми числами. Попробуйте снова.")
    
    # Если студентов не добавлено
    if not students:
        print("Не добавлено ни одного студента")
        return
    
    print("\n" + "="*40)
    print("СОРТИРОВКА СТУДЕНТОВ ПО ИМЕНИ:")
    
    # Сортируем студентов по имени
    students.sort(key=lambda x: x.full_name.lower())
    
    # Выводим отсортированный список
    for i, student in enumerate(students, 1):
        print(f"{i}. {student}")
    
    print("\n" + "="*40)
    print("СТУДЕНТЫ С НЕУДОВЛЕТВОРИТЕЛЬНЫМИ ОЦЕНКАМИ (ниже 3):")
    
    # Ищем студентов с неудовлетворительными оценками
    failing_students = [s for s in students if s.has_failing_grades()]
    
    if failing_students:
        for i, student in enumerate(failing_students, 1):
            print(f"{i}. {student.full_name} (группа {student.group_number})")
            print(f"   Оценки: {student.progress}")
            print(f"   Средний балл: {student.get_average_grade():.2f}")
    else:
        print("Нет студентов с неудовлетворительными оценками")
    
    # Дополнительная статистика
    print("\n" + "="*40)
    print("ОБЩАЯ СТАТИСТИКА:")
    print(f"Всего студентов: {len(students)}")
    print(f"С неудовлетворительными оценками: {len(failing_students)}")
    
    if students:
        avg_grades = [s.get_average_grade() for s in students]
        print(f"Средний балл по всем студентам: {sum(avg_grades)/len(avg_grades):.2f}")

# Запуск программы
if __name__ == "__main__":
    main()