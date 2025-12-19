import json
import os
from utils import calculate_monthly_payment, translate_text

FILE_NAME = "MyData.json"

def main():
    # Намагаємось прочитати дані з файлу (Пункт 2.1)
    data = None
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except:
            data = None

    # Якщо файлу немає або він зламаний (Пункт 2.2 - ПРИКЛАД 1)
    if data is None:
        try:
            amount = float(input("Введіть суму вкладу (грн): "))
            years = float(input("Введіть строк договору (років): "))
            lang = input("Введіть мову інтерфейсу (uk/en): ").strip().lower()
            
            # Записуємо дані у файл
            data_to_save = {"amount": amount, "years": years, "lang": lang}
            with open(FILE_NAME, 'w', encoding='utf-8') as f:
                json.dump(data_to_save, f, ensure_ascii=False, indent=4)
            
            print(f"Дані збережено в файл {FILE_NAME}")
            return # Зупиняємо програму за умовою
        except ValueError:
            print("Помилка: введіть числа для суми та строку.")
            return

    # Якщо дані з файлу прочитані (Пункт 2.3 - ПРИКЛАД 2)
    amount = data['amount']
    years = data['years']
    lang = data['lang']
    
    payment, rate = calculate_monthly_payment(amount, years)
    
    print(f"Мова: {translate_text('lang_name', lang)}")
    print(translate_text('result_info', lang).format(amount, years, int(rate)))
    print(translate_text('monthly', lang).format(round(payment, 2)))

if __name__ == "__main__":
    main()