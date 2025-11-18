# -*- coding: utf-8 -*-
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    """Абстрактный класс Фигура"""
    @abstractmethod
    def area(self):
        """Вычисляет площадь фигуры"""
        pass

    @abstractmethod
    def perimeter(self):
        """Вычисляет периметр фигуры"""
        pass

    def __str__(self):
        return f"{self.__class__.__name__}: площадь={self.area():.2f}, периметр={self.perimeter():.2f}"

class Rectangle(Shape):
    """Класс Прямоугольник"""
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    """Класс Круг"""
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

class Triangle(Shape):
    """Класс Треугольник (равносторонний)"""
    def __init__(self, side):
        self.side = side

    def area(self):
        return (math.sqrt(3) / 4) * self.side ** 2

    def perimeter(self):
        return 3 * self.side

class Counter:
    """Класс-счётчик с увеличением и уменьшением значения"""
    def __init__(self, initial_value=0):
        self._value = initial_value

    def increment(self, step=1):
        """Увеличивает значение счётчика"""
        self._value += step
        return self._value

    def decrement(self, step=1):
        """Уменьшает значение счётчика"""
        self._value -= step
        return self._value

    def reset(self):
        """Сбрасывает значение счётчика к нулю"""
        self._value = 0
        return self._value

    def get_value(self):
        """Возвращает текущее значение счётчика"""
        return self._value

    def __str__(self):
        return f"Текущее значение: {self._value}"

class SquareIterator:
    """Класс-итератор, возвращающий квадраты чисел"""
    def __init__(self, n):
        self.n = n
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.n:
            result = self.current ** 2
            self.current += 1
            return result
        else:
            raise StopIteration

class RangeIterator:
    """Класс-итератор для диапазона чисел с шагом"""
    def __init__(self, start, end, step=1):
        self.start = start
        self.end = end
        self.step = step
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if (self.step > 0 and self.current < self.end) or (self.step < 0 and self.current > self.end):
            result = self.current
            self.current += self.step
            return result
        else:
            raise StopIteration

class Singleton:
    """Реализация паттерна Singleton"""
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, name=None):
        if not hasattr(self, 'initialized'):
            self.name = name
            self.initialized = True

class DatabaseConnection(Singleton):
    """Пример использования Singleton для подключения к базе данных"""
    def __init__(self, connection_string=None):
        super().__init__()
        if not hasattr(self, 'connection_string'):
            self.connection_string = connection_string
            self.connected = False

    def connect(self):
        if not self.connected:
            print(f"Подключаемся к базе: {self.connection_string}")
            self.connected = True
        return self.connected

    def disconnect(self):
        if self.connected:
            print("Отключаемся от базы")
            self.connected = False

class Person:
    """Класс Person с использованием property для валидации"""
    def __init__(self, name, age):
        self._name = name
        self._age = age

    @property
    def name(self):
        """Getter для имени"""
        return self._name

    @name.setter
    def name(self, value):
        """Setter для имени с валидацией"""
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise ValueError("Имя должно быть непустой строкой")
        self._name = value.strip()

    @property
    def age(self):
        """Getter для возраста"""
        return self._age

    @age.setter
    def age(self, value):
        """Setter для возраста с валидацией"""
        if not isinstance(value, int) or value < 0 or value > 150:
            raise ValueError("Возраст должен быть целым числом от 0 до 150")
        self._age = value

    def __str__(self):
        return f"Person: {self.name}, {self.age} лет"

class Temperature:
    """Класс для работы с температурой с property"""
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        """Температура в градусах Цельсия"""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        self._celsius = value

    @property
    def fahrenheit(self):
        """Температура в градусах Фаренгейта (read-only)"""
        return (self._celsius * 9/5) + 32

    @property
    def kelvin(self):
        """Температура в Кельвинах (read-only)"""
        return self._celsius + 273.15

# ===== ИНТЕРАКТИВНОЕ МЕНЮ =====
def shapes_menu():
    """Меню для работы с фигурами"""
    print("\n--- РАБОТА С ФИГУРАМИ ---")
    print("1 - Прямоугольник")
    print("2 - Круг")
    print("3 - Треугольник")
    
    choice = input("Выберите тип фигуры: ")
    
    if choice == "1":
        width = float(input("Введите ширину прямоугольника: "))
        height = float(input("Введите высоту прямоугольника: "))
        rect = Rectangle(width, height)
        print(f"\nРезультат: {rect}")
        
    elif choice == "2":
        radius = float(input("Введите радиус круга: "))
        circle = Circle(radius)
        print(f"\nРезультат: {circle}")
        
    elif choice == "3":
        side = float(input("Введите длину стороны треугольника: "))
        triangle = Triangle(side)
        print(f"\nРезультат: {triangle}")
        
    else:
        print("Неверный выбор!")

def counter_menu():
    """Меню для работы со счетчиком"""
    print("\n--- РАБОТА СО СЧЕТЧИКОМ ---")
    start_value = int(input("Введите начальное значение счетчика: "))
    counter = Counter(start_value)
    
    while True:
        print(f"\nТекущее значение: {counter.get_value()}")
        print("1 - Увеличить")
        print("2 - Уменьшить")
        print("3 - Сбросить")
        print("0 - Назад")
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            step = int(input("Введите шаг увеличения: "))
            counter.increment(step)
            print(f"Увеличено на {step}")
            
        elif choice == "2":
            step = int(input("Введите шаг уменьшения: "))
            counter.decrement(step)
            print(f"Уменьшено на {step}")
            
        elif choice == "3":
            counter.reset()
            print("Счетчик сброшен!")
            
        elif choice == "0":
            break
            
        else:
            print("Неверный выбор!")

def iterator_menu():
    """Меню для работы с итераторами"""
    print("\n--- РАБОТА С ИТЕРАТОРАМИ ---")
    print("1 - Итератор квадратов")
    print("2 - Итератор диапазона")
    
    choice = input("Выберите тип итератора: ")
    
    if choice == "1":
        n = int(input("Введите количество чисел: "))
        squares = SquareIterator(n)
        print(f"Квадраты первых {n} чисел: {list(squares)}")
        
    elif choice == "2":
        start = int(input("Введите начальное число: "))
        end = int(input("Введите конечное число: "))
        step = int(input("Введите шаг: "))
        range_iter = RangeIterator(start, end, step)
        print(f"Числа от {start} до {end} с шагом {step}: {list(range_iter)}")
        
    else:
        print("Неверный выбор!")

def singleton_menu():
    """Меню для демонстрации Singleton"""
    print("\n--- ДЕМОНСТРАЦИЯ SINGLETON ---")
    
    conn_string1 = input("Введите первую строку подключения: ")
    db1 = DatabaseConnection(conn_string1)
    
    conn_string2 = input("Введите вторую строку подключения: ")
    db2 = DatabaseConnection(conn_string2)
    
    print(f"\nПервый объект: {db1.connection_string}")
    print(f"Второй объект: {db2.connection_string}")
    print(f"Это один и тот же объект? {db1 is db2}")
    
    action = input("\nПодключиться к базе? (y/n): ")
    if action.lower() == 'y':
        db1.connect()
        
    action = input("Отключиться от базы? (y/n): ")
    if action.lower() == 'y':
        db1.disconnect()

def property_menu():
    """Меню для демонстрации property"""
    print("\n--- ДЕМОНСТРАЦИЯ PROPERTY ---")
    print("1 - Класс Person")
    print("2 - Класс Temperature")
    
    choice = input("Выберите класс: ")
    
    if choice == "1":
        name = input("Введите имя: ")
        age = int(input("Введите возраст: "))
        
        try:
            person = Person(name, age)
            print(f"Создан: {person}")
            
            # Демонстрация изменения
            change = input("Хотите изменить имя? (y/n): ")
            if change.lower() == 'y':
                new_name = input("Введите новое имя: ")
                person.name = new_name
                print(f"Обновлено: {person}")
                
            change = input("Хотите изменить возраст? (y/n): ")
            if change.lower() == 'y':
                new_age = int(input("Введите новый возраст: "))
                person.age = new_age
                print(f"Обновлено: {person}")
                
        except ValueError as e:
            print(f"Ошибка: {e}")
            
    elif choice == "2":
        celsius = float(input("Введите температуру в градусах Цельсия: "))
        temp = Temperature(celsius)
        
        print(f"\nТемпература:")
        print(f"Цельсий: {temp.celsius:.2f}°C")
        print(f"Фаренгейт: {temp.fahrenheit:.2f}°F")
        print(f"Кельвин: {temp.kelvin:.2f}K")
        
        change = input("\nХотите изменить температуру? (y/n): ")
        if change.lower() == 'y':
            new_celsius = float(input("Введите новую температуру в °C: "))
            temp.celsius = new_celsius
            print(f"Обновленная температура:")
            print(f"Цельсий: {temp.celsius:.2f}°C")
            print(f"Фаренгейт: {temp.fahrenheit:.2f}°F")
            print(f"Кельвин: {temp.kelvin:.2f}K")
            
    else:
        print("Неверный выбор!")

def main():
    """Главное меню программы"""
    while True:
        print("\n" + "="*50)
        print("ГЛАВНОЕ МЕНЮ - ОБЪЕКТНО-ОРИЕНТИРОВАННОЕ ПРОГРАММИРОВАНИЕ")
        print("="*50)
        print("1 - Работа с фигурами")
        print("2 - Работа со счетчиком")
        print("3 - Работа с итераторами")
        print("4 - Демонстрация Singleton")
        print("5 - Демонстрация Property")
        print("0 - Выход из программы")
        
        choice = input("\nВыберите пункт меню: ")
        
        if choice == "1":
            shapes_menu()
        elif choice == "2":
            counter_menu()
        elif choice == "3":
            iterator_menu()
        elif choice == "4":
            singleton_menu()
        elif choice == "5":
            property_menu()
        elif choice == "0":
            print("Выход из программы...")
            break
        else:
            print("Неверный выбор! Попробуйте снова.")
        
        input("\nНажмите Enter чтобы продолжить...")

# Запуск программы
if __name__ == "__main__":
    main()