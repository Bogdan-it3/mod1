

import json
import os
from utils import kmh_to_ms, ms_to_kmh, translate, TRANSLATIONS, DEFAULT_LANG

DATA_FILE = "MyData.json"


def load_data():
    """Завантажує дані з файлу MyData.json. Повертає (v1, v2, lang) або None при помилці."""
    if not os.path.exists(DATA_FILE):
        return None
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        v1 = float(data["v1"])   # км/год
        v2 = float(data["v2"])   # м/с
        lang = str(data["lang"])
        return v1, v2, lang
    except (KeyError, ValueError, json.JSONDecodeError):
        return None


def save_data(v1, v2, lang):
    """Зберігає дані у файл MyData.json."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump({"v1": v1, "v2": v2, "lang": lang}, f, ensure_ascii=False, indent=2)


def input_and_save():
    """Запитує дані у користувача та зберігає їх у файл (Приклад 1)."""
    v1_raw = input("Введіть швидкість v1 (км/год): ")
    v2_raw = input("Введіть швидкість v2 (м/с): ")
    lang_raw = input("Введіть мову інтерфейсу: ").strip().lower()

    try:
        v1 = float(v1_raw)
        v2 = float(v2_raw)
    except ValueError:
        print("Некоректні дані. Спробуйте ще раз.")
        return

    save_data(v1, v2, lang_raw)
    print(f"Дані збережено в файл [{DATA_FILE}]")


def run_program(v1, v2, lang):
    """Виконує основну логіку програми (Приклад 2)."""
    if lang not in TRANSLATIONS:
        lang = DEFAULT_LANG

    lang_name = translate("lang_name", lang)
    print(f"\n{translate('lang_label', lang)} {lang_name}")
    print(f"{translate('speed_v1', lang)} {v1}")
    print(f"{translate('speed_v2', lang)} {v2}")
    print()

    v1_in_ms = kmh_to_ms(v1)
    v2_in_kmh = ms_to_kmh(v2)

    print(translate("conv_v1", lang, v1=v1, ms=v1_in_ms))
    print(translate("conv_v2", lang, v2=v2, kmh=v2_in_kmh))
    print()

    if v1_in_ms < v2:
        print(translate("v1_less", lang, v1=v1, v2=v2))
    elif v1_in_ms > v2:
        print(translate("v2_less", lang, v2=v2, v1=v1))
    else:
        print(translate("equal", lang, v1=v1, v2=v2))


def main():
    result = load_data()

    if result is None:
        input_and_save()
    else:
        v1, v2, lang = result
        run_program(v1, v2, lang)


if __name__ == "__main__":
    main()
