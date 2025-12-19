def calculate_monthly_payment(amount, years):
    # Визначаємо відсоток за умовами 13 варіанту
    if 0.5 <= years < 1:
        rate = 0.06  # 6% річних
    elif years >= 1:
        rate = 0.08  # 8% річних
    else:
        rate = 0  # Менше півроку - відсотків немає
    
    # Формула: (Сума * Відсоток) / 12 місяців
    payment = (amount * rate) / 12
    return payment, rate * 100

def translate_text(key, lang):
    # Словник для перекладу (Пункт 2.5 завдання)
    translations = {
        'uk': {
            'sum_label': 'Введіть суму вкладу (грн): ',
            'term_label': 'Введіть строк договору (років): ',
            'lang_label': 'Введіть мову інтерфейсу (uk/en): ',
            'saved': 'Дані збережено в файл MyData.json',
            'lang_name': 'Українська',
            'result_info': 'Сума вкладу {0} грн на {1} рік/років під {2}% річних.',
            'monthly': 'Сума щомісячних виплат: {0} грн.'
        },
        'en': {
            'sum_label': 'Enter deposit amount (UAH): ',
            'term_label': 'Enter contract term (years): ',
            'lang_label': 'Enter interface language (uk/en): ',
            'saved': 'Data saved to MyData.json',
            'lang_name': 'English',
            'result_info': 'Deposit of {0} UAH for {1} years at {2}% per annum.',
            'monthly': 'Monthly payment amount: {0} UAH.'
        }
    }
    # Якщо мова не uk або en, ставимо українську (Пункт 2.3)
    selected_lang = translations.get(lang, translations['uk'])
    return selected_lang.get(key, key)