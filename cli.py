from api_client import get_currency_rates
from storage import save_to_file, read_from_file, is_cache_fresh

TARGET_CURRENCIES = ["RUB", "EUR", "GBP"]

def get_data(base_currency):
    """Получает данные: из кэша или с API."""
    if is_cache_fresh():
        print("Используем сохраненные данные (кэш).")
        data = read_from_file()
        if data and data.get("base_code") == base_currency:
            return data
    print("Загружаем свежие данные с API...")
    data = get_currency_rates(base_currency)
    if data:
        save_to_file(data)
    return data

def show_rates(data):
    """Выводит курсы для целевых валют."""
    rates = data.get("rates", {})
    print(f"\nКурсы валют относительно {data['base_code']}:")
    for curr in TARGET_CURRENCIES:
        if curr in rates:
            print(f"  1 {data['base_code']} = {rates[curr]} {curr}")
        else:
            print(f"  Валюта {curr} не найдена.")

def convert_currency(data):
    """Конвертер суммы."""
    rates = data.get("rates", {})
    base = data["base_code"]
    
    print("\n--- Конвертер валют ---")
    from_curr = input(f"Из валюты (по умолчанию {base}): ").strip().upper() or base
    to_curr = input("В валюту: ").strip().upper()
    
    if from_curr not in rates:
        print(f"Ошибка: код {from_curr} не найден в списке.")
        return
    if to_curr not in rates:
        print(f"Ошибка: код {to_curr} не найден в списке.")
        return
        
    try:
        amount = float(input("Сумма: "))
    except ValueError:
        print("Ошибка: введите число.")
        return
        
    # Переводим в базовую, потом в целевую
    rate_from = rates[from_curr]
    rate_to = rates[to_curr]
    result = (amount / rate_from) * rate_to
    
    print(f"\n{amount} {from_curr} = {result:.4f} {to_curr}")

def main_menu():
    print("Добро пожаловать в Конвертер Валют!")
    base = input("Введите базовую валюту (например, USD): ").strip().upper()
    if not base:
        base = "USD"
        
    data = get_data(base)
    if not data:
        print("Не удалось получить данные. Выход.")
        return
        
    while True:
        print("\n--- Меню ---")
        print("1. Показать курсы (RUB, EUR, GBP)")
        print("2. Конвертировать сумму")
        print("0. Выход")
        choice = input("Выбор: ").strip()
        
        if choice == "1":
            show_rates(data)
        elif choice == "2":
            convert_currency(data)
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main_menu()
