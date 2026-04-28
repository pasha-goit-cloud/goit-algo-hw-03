from datetime import datetime

def get_days_from_today(date_string):
    """розраховує кількість днів між заданою датою і поточною датою"""
    try:
        # Перетворюємо рядок у об'єкт datetime
        target_date = datetime.strptime(date_string, "%Y-%m-%d").date()
                # Отримуємо поточну дату (без часу)
        today = datetime.today().date()
                # Рахуємо різницю
        delta = today - target_date 
                # Повертаємо кількість днів як ціле число
        return delta.days
    except ValueError:
        # try, except: якщо формат дати неправильний
        return "Неправильний формат дати. Використовуйте РРРР-ММ-ДД"
# 'Введіть дату. Використовуйте формат РРРР-ММ-ДД '
date_string = input('Введіть дату. Використовуйте формат РРРР-ММ-ДД ')
print(get_days_from_today(date_string))
