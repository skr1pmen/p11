# ===============================
# ПЕРСОНАЛЬНЫЙ АНАЛИЗАТОР ФИНАНСОВЫХ ТРАТ
# ===============================

import os
from datetime import datetime


# ===============================
# ФУНКЦИИ ДЛЯ РАБОТЫ С ДАННЫМИ
# ===============================

def read_data(filepath):
    """
    Чтение данных из файла с обработкой ошибок
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        return [line.strip() for line in lines if line.strip()]
    except FileNotFoundError:
        print(f"Ошибка: Файл {filepath} не найден!")
        return []
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return []


def validate_date(date_string):
    """
    Проверка корректности даты
    """
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def parse_expense_data(lines):
    """
    Парсинг и валидация данных, преобразование в список словарей
    """
    expenses = []
    error_lines = []

    for i, line in enumerate(lines, 1):
        try:
            # Разделяем строку по точкам с запятой
            parts = line.split(';')
            if len(parts) != 4:
                error_lines.append(i)
                continue

            # Убираем лишние пробелы
            date = parts[0].strip()
            category = parts[1].strip()
            amount_str = parts[2].strip()
            payment_method = parts[3].strip()

            # Проверяем корректность данных
            if not validate_date(date):
                error_lines.append(i)
                continue

            # Пробуем преобразовать сумму в число
            amount = float(amount_str)
            if amount <= 0:
                error_lines.append(i)
                continue

            # Создаем словарь с тратой
            expense = {
                'date': date,
                'category': category,
                'amount': amount,
                'payment_method': payment_method
            }
            expenses.append(expense)

        except (ValueError, IndexError):
            error_lines.append(i)
            continue

    return expenses, error_lines


# ===============================
# ФУНКЦИИ ДЛЯ АНАЛИЗА ДАННЫХ
# ===============================

def calculate_total_expenses(expenses):
    """Общая сумма расходов"""
    return sum(expense['amount'] for expense in expenses)


def get_expenses_by_category(expenses):
    """Группировка расходов по категориям"""
    categories = {}
    for expense in expenses:
        category = expense['category']
        amount = expense['amount']
        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount
    return categories


def get_expenses_by_payment_method(expenses):
    """Группировка расходов по способам оплаты"""
    methods = {}
    for expense in expenses:
        method = expense['payment_method']
        amount = expense['amount']
        if method in methods:
            methods[method] += amount
        else:
            methods[method] = amount
    return methods


def get_top_expenses(expenses, n=3):
    """Топ-N самых крупных трат"""
    sorted_expenses = sorted(expenses, key=lambda x: x['amount'], reverse=True)
    return sorted_expenses[:n]


def generate_statistics_report(expenses):
    """Генерация полного отчета со статистикой"""
    if not expenses:
        return "Нет данных для анализа."

    report = []
    report.append("=" * 50)
    report.append("ПОЛНЫЙ ОТЧЕТ О РАСХОДАХ")
    report.append("=" * 50)

    # Общая статистика
    total = calculate_total_expenses(expenses)
    report.append(f"Общая сумма расходов: {total:.2f} руб.")
    report.append(f"Количество трат: {len(expenses)}")
    report.append("")

    # По категориям
    report.append("РАСХОДЫ ПО КАТЕГОРИЯМ:")
    categories = get_expenses_by_category(expenses)
    for category, amount in categories.items():
        percentage = (amount / total) * 100
        report.append(f"  - {category}: {amount:.2f} руб. ({percentage:.1f}%)")
    report.append("")

    # По способам оплаты
    report.append("РАСХОДЫ ПО СПОСОБАМ ОПЛАТЫ:")
    methods = get_expenses_by_payment_method(expenses)
    for method, amount in methods.items():
        percentage = (amount / total) * 100
        report.append(f"  - {method}: {amount:.2f} руб. ({percentage:.1f}%)")
    report.append("")

    # Крупнейшие траты
    report.append("САМЫЕ КРУПНЫЕ ТРАТЫ:")
    top_expenses = get_top_expenses(expenses, 3)
    for i, expense in enumerate(top_expenses, 1):
        report.append(f"  {i}. {expense['date']} - {expense['category']}: {expense['amount']:.2f} руб.")

    report.append("=" * 50)
    return "\n".join(report)


# ===============================
# ФУНКЦИИ ДЛЯ РАБОТЫ С ФАЙЛАМИ
# ===============================

def save_report_to_file(report_text, filename="report.txt"):
    """Сохранение отчета в файл"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(report_text)
        print(f"Отчет успешно сохранен в файл: {filename}")
    except Exception as e:
        print(f"Ошибка при сохранении отчета: {e}")


# ===============================
# ОСНОВНОЕ МЕНЮ И ЛОГИКА ПРОГРАММЫ
# ===============================

def display_menu():
    """Отображение главного меню"""
    print("\n" + "=" * 40)
    print("АНАЛИЗАТОР РАСХОДОВ - ГЛАВНОЕ МЕНЮ")
    print("=" * 40)
    print("1. Показать общую сумму расходов")
    print("2. Показать расходы по категориям")
    print("3. Показать расходы по способам оплаты")
    print("4. Показать топ-3 самых крупных трат")
    print("5. Сгенерировать полный отчет")
    print("6. Сохранить полный отчет в файл")
    print("0. Выйти из программы")
    print("=" * 40)


def main():
    """Основная функция программы"""
    print("Добро пожаловать в анализатор финансовых трат!")

    # Чтение и обработка данных
    filename = "expenses.txt"
    lines = read_data(filename)

    if not lines:
        print("Не удалось загрузить данные. Программа завершена.")
        return

    expenses, error_lines = parse_expense_data(lines)

    print(f"Данные успешно загружены!")
    print(f"Обработано корректных трат: {len(expenses)}")
    if error_lines:
        print(f"Найдено ошибок в строках: {', '.join(map(str, error_lines))}")

    # Главный цикл программы
    while True:
        display_menu()

        try:
            choice = input("Выберите пункт меню (0-6): ").strip()

            if choice == '0':
                print("Выход из программы. До свидания!")
                break

            elif choice == '1':
                total = calculate_total_expenses(expenses)
                print(f"\nОбщая сумма расходов: {total:.2f} руб.")

            elif choice == '2':
                print("\nРАСХОДЫ ПО КАТЕГОРИЯМ:")
                categories = get_expenses_by_category(expenses)
                total = calculate_total_expenses(expenses)
                for category, amount in categories.items():
                    percentage = (amount / total) * 100
                    print(f"- {category}: {amount:.2f} руб. ({percentage:.1f}%)")

            elif choice == '3':
                print("\nРАСХОДЫ ПО СПОСОБАМ ОПЛАТЫ:")
                methods = get_expenses_by_payment_method(expenses)
                total = calculate_total_expenses(expenses)
                for method, amount in methods.items():
                    percentage = (amount / total) * 100
                    print(f"- {method}: {amount:.2f} руб. ({percentage:.1f}%)")

            elif choice == '4':
                print("\nТОП-3 САМЫХ КРУПНЫХ ТРАТ:")
                top_expenses = get_top_expenses(expenses, 3)
                for i, expense in enumerate(top_expenses, 1):
                    print(f"{i}. {expense['date']} - {expense['category']}")
                    print(f"   Сумма: {expense['amount']:.2f} руб.")
                    print(f"   Способ оплаты: {expense['payment_method']}")

            elif choice == '5':
                report = generate_statistics_report(expenses)
                print("\n" + report)

            elif choice == '6':
                report = generate_statistics_report(expenses)
                save_report_to_file(report)

            else:
                print("Неверный выбор! Пожалуйста, выберите число от 0 до 6.")

        except ValueError:
            print("Ошибка: введите корректное число!")
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")


# ===============================
# ЗАПУСК ПРОГРАММЫ
# ===============================

if __name__ == "__main__":
    main()


# не хочу работать


# Захотел работать
