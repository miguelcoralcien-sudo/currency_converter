import requests


def get_currency_rates(base: str) -> dict:
    """
    Получает курсы валют для указанной базовой валюты.
    Возвращает словарь с данными или None в случае ошибки.
    """
    url = f"https://open.er-api.com/v6/latest/{base}"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            
            # Проверяем поле result в ответе
            if data.get("result") == "success":
                return data
            else:
                print(f"Ошибка API: {data.get('error-type', 'Неизвестная ошибка')}")
                return None
        else:
            print(f"Ошибка HTTP: статус {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        return None
