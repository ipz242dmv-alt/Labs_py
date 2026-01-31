import random
#Завдання 1
def find_primes(n, output_format):
    list_ = [random.randint(0, 100) for i in range(0, n)]
    #Створення масиву чисел від 0 до 100 з кількістю чисел n
    prime_numbers = [i for i in list_ if (i % 2) > 0] #Перевіряємо чи вони прості
    #Створюємо перевірку значень output_format
    match output_format:
        #Вивід результату списком
        case 'list':
            return prime_numbers
        #Вивід результату в стовпчик
        case 'column':
            text = ''
            for i in prime_numbers:
                text += f'{i}\n'
            return text
        #Вивід кількості чисел 
        case 'count':
            return len(prime_numbers)
while True:
    format = input('Введіть формат виводу (list, column, count): ')
    if format in ['list', 'column', 'count']:
        break
result = find_primes(20, format)
print('Завдання 1\n')
print(result)

#Завдання 2
nested_data = [[{"офіс": 100},{"маркетинг": 200}], [[{"офіс": 50},{"маркетинг": 150}],{"офіс": 200}], {"офіс": 300}, [{"офіс": 100, "extra": 1}]]

def analyze_nested_categories(data):
    #Словник для накопичення сум за категоріями
    category_totals = {}

    def traverse(item):
        #Якщо елемент — список, рекурсивно заходимо в кожний його елемент
        if isinstance(item, list):
            for sub_item in item:
                traverse(sub_item)
        
        #Якщо елемент — словник, обробляємо його ключі та значення
        elif isinstance(item, dict):
            for category, amount in item.items():
                #Додаємо суму до існуючої або створюємо нову категорію
                if category in category_totals:
                    category_totals[category] += amount
                else:
                    category_totals[category] = amount

    #Запускаємо обхід даних
    traverse(data)

    #Отримуємо список унікальних категорій
    unique_categories = list(category_totals.keys())

    return unique_categories, category_totals

result = analyze_nested_categories(nested_data)
print('Завдання 2\n')
print(result)

#Завдання 3
def analyze_clients(clients):
    #Словник з розультатами аналізу
    analyze_result = {
        'status_count': {"новий": 0, "постійний": 0},
        'invalid_emails': [],
        'new_clients':[],
        'errors': []
    }

    #Проходимось по списку клієнтів
    for i in clients:
        #Перевіряємо чи клієнт в кортежі та має 3 елементи
        if (type(i) == tuple) and (len(i) == 3):
            #Перевіряємо чи перший елемент текст(ім'я)
            #Далі перевіряємо чи клієнт "новий" або "постійний"
            #Остання перевірка чи має рядок 'mail.com'
            if (str(i[0]).isalpha()) and (i[1] == "новий" or "постійний") and ('mail.com' in str(i[2])):
                #Перевіряємо чи має рядок '@email.com'
                if '@email.com' in i[2]:
                    pass
                #Перевіряємо чи немає помилкової пошти в списку
                elif not i[2] in analyze_result['invalid_emails']:
                    analyze_result['invalid_emails'].append(i[2]) #Вносимо невірну пошту в список

                #Перевіряємо чи клієнт новий
                if i[1] == 'новий':
                    analyze_result['new_clients'].append(i[0]) #Вносимо в список нових клієнтів ім'я
                    analyze_result['status_count']['новий'] += 1 #Рахуємо кількість нових клієнтів
                #Перевіряємо чи клієнт постійний
                elif i[1] == 'постійний':
                    analyze_result['status_count']['новий'] += 1 #Рахуємо кількість нових клієнтів (через те що постійний спочатку був новим)
                    analyze_result['status_count']['постійний'] += 1 #Рахуємо кількість постійних клієнтів


        else: analyze_result["errors"].append(i) #Добавляємо інші дані які не пройшли минулі перевірки в помилки
    return analyze_result

result = analyze_clients([
("Іван", "новий", "ivan@email.com"),
("Олена", "постійний", "olena[at]mail.com"),
("", "новий", "ivan@email.com"), # некоректне ім'я
("Олена", "", "olena[at]mail.com"), # некоректний статус
("Іван", "новий", ""), # некоректний email
("", "", ""), # два некоректних поля (ім'я і статус)
("Петро", "", ""), # два некоректних поля (статус і email)
"не кортеж", # невірний формат даних
123, # невірний формат даних
None, # невірний формат даних
("Олена",), # невірний формат всередині кортежу
("Іван", "новий"), # невірний формат всередині кортежу
(123, "новий", "ivan@email.com"), # невірний тип для імені
("Іван", 123, "ivan@email.com"), # невірний тип для статусу
("Іван", "новий", 123), # невірний тип для email
])
print('Завдання 3\n')
print(result)

#Завдання 4
from datetime import datetime
def is_valid_date(date_str, date_format="%Y-%m-%d"):
    try:
        datetime.strptime(date_str, date_format)
        return True
    except (ValueError, TypeError):
        return False

def analyze_expenses(expenses):
    #Словник з розультатами аналізу
    analyze_result = {
        'category_totals': {"офіс": 0, "маркетинг": 0},
        'max_expense': None,
        'invalid_dates':[],
        'errors': []
    }

    #Проходимось по списку клієнтів
    for i in expenses:
        #Перевіряємо чи клієнт в кортежі та має 3 елементи
        if (type(i) == tuple) and (len(i) == 3):
            #Перевіряємо чи перший елемент число 
            #Далі перевіряємо чи вказана категорія
            #Остання перевірка чи має рядок дати
            if (type(i[0]) == int) and (type(i[1]) == str) and (type(i[2]) == str):
                #Сумуємо витрати по категоріям
                analyze_result['category_totals'][i[1]] += i[0]

                #Перевіряємо чи є найбільші витрати та чи є більші за вказаних
                if (analyze_result["max_expense"] == None) or (i[0] > analyze_result["max_expense"][0]):
                    analyze_result['max_expense'] = i #Вносимо найбільші втрати

                #Перевіряємо чи коректно введена дата
                if (not is_valid_date(i[2])) and (not i[2] in analyze_result['invalid_dates']):
                    analyze_result['invalid_dates'].append(i[2]) #Вносимо некоректну дату


        else: analyze_result["errors"].append(i) #Добавляємо інші дані які не пройшли минулі перевірки в помилки
    return analyze_result

result = analyze_expenses([
(100, "офіс", "2024-06-01"),
(200, "маркетинг", "2024-06-02"),
(50, "офіс", "2024-13-01"),
(None, "маркетинг", "2024-06-02"), # некоректна сума
(100, None, "2024-06-01"), # некоректна категорія
(100, "офіс", None), # некоректна дата
"не кортеж", # невірний формат даних
123, # невірний формат даних
None, # невірний формат даних
(100, "офіс"), # невірний формат всередині кортежу
(100,), # невірний формат всередині кортежу
(100, "офіс", "2024-06-01", "extra") # зайвий елемент у кортежі
])
print('Завдання 4\n')
print(result)

#Завдання 5
def filter_reports(reports, output_format, keyword):
    #Словник з розультатами аналізу
    analyze_result = []
    errors = []
    count = 0

    #Проходимось по списку клієнтів
    for i in reports:
        #Перевіряємо чи клієнт в кортежі та має 3 елементи
        if (type(i) == tuple) and (len(i) == 3):
            #Перевіряємо чи всі три значення є рядками
            if (len(i[0]) > 0) and (type(i[1]) == str) and (type(i[2]) == str):
                #Перевіряємо фільтри
                if (keyword in i[1]) and (output_format == i[2]):
                    analyze_result.append(i) #добавляємо те що пройшло фільтрацію
                    count += 1 #Рахуємо

            else: errors.append(i) #Добавляємо інші дані які не пройшли минулі перевірки в помилки
        else: errors.append(i) #Добавляємо інші дані які не пройшли минулі перевірки в помилки

    return analyze_result, count, errors

result = filter_reports(
[
("Звіт1", "Іван Іванов", "pdf"),
("Звіт2", "Олена Петрівна", "docx"),
("", "Іван Іванов", "pdf"), # некоректна назва
("Звіт3", "", "pdf"), # некоректний автор
("Звіт4", "Петро Сидоров", ""), # некоректний формат
"не кортеж", # невірний формат даних
123, # невірний формат даних
None, # невірний формат даних
("Звіт5",), # невірний формат всередині кортежу
("Звіт6", "Іван Іванов"), # невірний формат всередині кортежу
("Звіт7", "Іван Іванов", 123), # невірний тип для формату
],
"pdf",
"Іва"
)
print('Завдання 5\n')
print(result)
