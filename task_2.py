import random # Імпортуємо модуль random для генерації випадкових чисел

def get_numbers_ticket(min, max, quantity): 
    '''Генерує набір унікальних випадкових чисел для лотерейного квитка.'''
    # Перевіряємо валідність вхідних даних
    unique_numbers = set() # Використовуємо множину для зберігання унікальних чисел
    if min < 1 or max > 1000 or quantity < 1 or quantity > (max - min + 1): # Перевіряємо, чи параметри відповідають вимогам. 
        return []  # Повертаємо пустий список, якщо параметри не відповідають вимогам. 
    while len(unique_numbers) < quantity: 
        number = random.randint(min, max) # Генеруємо випадкове число в діапазоні від min до max
        unique_numbers.add(number) # Додаємо число до множини (автоматично забезпечує унікальність)
    return sorted(unique_numbers) # Повертаємо відсортований список унікальних чисел
print(get_numbers_ticket(1, 49, 6))  # Приклад виклику функції
