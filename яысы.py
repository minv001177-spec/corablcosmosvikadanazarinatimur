class LifeSupportModule:
    """
    Класс, моделирующий систему жизнеобеспечения отсека космического корабля.
    """
    
    def __init__(self, oxygen_level=100, temperature=20, access_code="0000"):
        """
        Инициализация объекта с параметрами по умолчанию.
        
        Args:
            oxygen_level: начальный уровень кислорода (0-100)
            temperature: начальная температура (-50 до +50)
            access_code: код доступа (строка из 4 цифр)
        """
        self.__oxygen_level = self._validate_oxygen(oxygen_level)
        self.__temperature = self._validate_temperature(temperature)
        self.__access_code = self._validate_access_code(access_code)
    
    def _validate_oxygen(self, level):
        """Валидация уровня кислорода."""
        if 0 <= level <= 100:
            return level
        else:
            print(f"Ошибка: уровень кислорода {level} вне допустимого диапазона (0-100). Установлено значение по умолчанию 100.")
            return 100
    
    def _validate_temperature(self, temp):
        """Валидация температуры."""
        if -50 <= temp <= 50:
            return temp
        else:
            print(f"Ошибка: температура {temp} вне допустимого диапазона (-50..50). Установлено значение по умолчанию 20.")
            return 20
    
    def _validate_access_code(self, code):
        """Валидация кода доступа."""
        if isinstance(code, str) and len(code) == 4 and code.isdigit():
            return code
        else:
            print("Ошибка: код доступа должен быть строкой из 4 цифр. Установлено значение по умолчанию '0000'.")
            return "0000"
    
    # Геттеры
    def get_oxygen(self):
        """Возвращает текущий уровень кислорода."""
        return self.__oxygen_level
    
    def get_temperature(self):
        """Возвращает текущую температуру."""
        return self.__temperature
    
    def get_access_code(self, captain_password):
        """
        Возвращает код доступа, но только если передан правильный пароль капитана.
        
        Args:
            captain_password: пароль капитана для проверки
            
        Returns:
            код доступа или сообщение об ошибке
        """
        if captain_password == "admin123":
            return self.__access_code
        else:
            return "Доступ запрещен: неверный пароль капитана"
    
    # Сеттеры
    def set_oxygen(self, level):
        """
        Устанавливает уровень кислорода с проверкой диапазона.
        
        Args:
            level: новый уровень кислорода (0-100)
        """
        if 0 <= level <= 100:
            self.__oxygen_level = level
            print(f"Уровень кислорода успешно установлен на {level}%")
        else:
            print(f"Ошибка: уровень кислорода {level} вне допустимого диапазона (0-100)")
    
    def set_temperature(self, temp):
        """
        Устанавливает температуру с проверкой диапазона.
        
        Args:
            temp: новая температура (-50 до +50)
        """
        if -50 <= temp <= 50:
            self.__temperature = temp
            print(f"Температура успешно установлена на {temp}°C")
        else:
            print(f"Ошибка: температура {temp} вне допустимого диапазона (-50..50)")
    
    def set_access_code(self, old_code, new_code):
        """
        Меняет код доступа только после подтверждения старого кода.
        
        Args:
            old_code: старый код доступа для проверки
            new_code: новый код доступа (строка из 4 цифр)
        """
        if old_code == self.__access_code:
            if isinstance(new_code, str) and len(new_code) == 4 and new_code.isdigit():
                self.__access_code = new_code
                print("Код доступа успешно изменен")
            else:
                print("Ошибка: новый код должен быть строкой из 4 цифр")
        else:
            print("Ошибка: неверный старый код доступа")
    
    # Специальный метод
    def emergency_report(self, captain_password):
        """
        Выводит ВСЕ параметры отсека, но только если передан правильный пароль капитана.
        
        Args:
            captain_password: пароль капитана для проверки
            
        Returns:
            строка с параметрами или сообщение об ошибке
        """
        if captain_password == "admin123":
            report = (
                "=== АВАРИЙНЫЙ ОТЧЕТ СИСТЕМЫ ЖИЗНЕОБЕСПЕЧЕНИЯ ===\n"
                f"Уровень кислорода: {self.__oxygen_level}%\n"
                f"Температура: {self.__temperature}°C\n"
                f"Код доступа: {self.__access_code}\n"
                "==========================================="
            )
            print(report)
            return report
        else:
            error_msg = "ОШИБКА: АВАРИЙНЫЙ ДОСТУП ЗАПРЕЩЕН! Неверный пароль капитана."
            print(error_msg)
            return error_msg


# Пример использования
if __name__ == "__main__":
    # Создание объекта
    module = LifeSupportModule(oxygen_level=85, temperature=22, access_code="1234")
    
    print("=== ТЕСТИРОВАНИЕ КЛАССА ===\n")
    
    # Тестирование геттеров
    print("1. Проверка геттеров:")
    print(f"   Уровень кислорода: {module.get_oxygen()}%")
    print(f"   Температура: {module.get_temperature()}°C")
    print(f"   Код доступа (с правильным паролем): {module.get_access_code('admin123')}")
    print(f"   Код доступа (с неправильным паролем): {module.get_access_code('wrong')}\n")
    
    # Тестирование сеттеров
    print("2. Проверка сеттеров:")
    module.set_oxygen(95)
    module.set_temperature(18)
    module.set_access_code("1234", "5678")
    module.set_access_code("wrong", "0000")  # Неверный старый код
    print()
    
    # Тестирование аварийного отчета
    print("3. Проверка emergency_report:")
    print("   С правильным паролем:")
    module.emergency_report("admin123")
    print("\n   С неправильным паролем:")
    module.emergency_report("wrong")
    
    # Проверка на некорректные значения
    print("\n4. Проверка обработки некорректных значений:")
    module2 = LifeSupportModule(oxygen_level=150, temperature=100, access_code="abc")
    module2.set_oxygen(200)
    module2.set_temperature(60)
    module2.set_access_code("0000", "123")