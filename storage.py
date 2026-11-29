import json
import os
from datetime import datetime, timedelta


def save_to_file(data: dict, path="currency_rate.json"):
    """Сохраняет данные в JSON-файл."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print(f"Данные сохранены в {path}")


def read_from_file(path="currency_rate.json") -> dict:
    """Читает данные из JSON-файла."""
    if not os.path.exists(path):
        print(f"Файл {path} не найден.")
        return None
    
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data
    except json.JSONDecodeError:
        print(f"Ошибка чтения JSON из {path}")
        return None


def is_cache_fresh(path="currency_rate.json", max_age_hours=24) -> bool:
    """Проверяет, моложе ли файл 24 часов."""
    if not os.path.exists(path):
        return False
    
    file_time = datetime.fromtimestamp(os.path.getmtime(path))
    age = datetime.now() - file_time
    
    return age < timedelta(hours=max_age_hours)
