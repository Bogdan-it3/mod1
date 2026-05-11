

def kmh_to_ms(v_kmh):
    """Конвертує швидкість з км/год у м/с."""
    return round(v_kmh / 3.6, 1)


def ms_to_kmh(v_ms):
    """Конвертує швидкість з м/с у км/год."""
    return round(v_ms * 3.6, 1)



TRANSLATIONS = {
    "uk": {
        "lang_name":   "Українська",
        "enter_v1":    "Введіть швидкість v1 (км/год): ",
        "enter_v2":    "Введіть швидкість v2 (м/с): ",
        "enter_lang":  "Введіть мову інтерфейсу: ",
        "saved":       "Дані збережено в файл",
        "speed_v1":    "Швидкість v1 (км/год):",
        "speed_v2":    "Швидкість v2 (м/с):",
        "conv_v1":     "Швидкість {v1} км/год = {ms} м/с",
        "conv_v2":     "Швидкість {v2} м/с = {kmh} км/год",
        "v1_less":     "Швидкість v1={v1} км/год менша ніж швидкість v2={v2} м/с",
        "v2_less":     "Швидкість v2={v2} м/с менша ніж швидкість v1={v1} км/год",
        "equal":       "Швидкості v1={v1} км/год та v2={v2} м/с рівні",
        "lang_label":  "Мова:",
    },
    "en": {
        "lang_name":   "English",
        "enter_v1":    "Enter speed v1 (km/h): ",
        "enter_v2":    "Enter speed v2 (m/s): ",
        "enter_lang":  "Enter interface language: ",
        "saved":       "Data saved to file",
        "speed_v1":    "Speed v1 (km/h):",
        "speed_v2":    "Speed v2 (m/s):",
        "conv_v1":     "Speed {v1} km/h = {ms} m/s",
        "conv_v2":     "Speed {v2} m/s = {kmh} km/h",
        "v1_less":     "Speed v1={v1} km/h is less than speed v2={v2} m/s",
        "v2_less":     "Speed v2={v2} m/s is less than speed v1={v1} km/h",
        "equal":       "Speeds v1={v1} km/h and v2={v2} m/s are equal",
        "lang_label":  "Language:",
    },
}

DEFAULT_LANG = "uk"


def translate(key, lang, **kwargs):
    """Повертає перекладений рядок за ключем і мовою."""
    lang_dict = TRANSLATIONS.get(lang, TRANSLATIONS[DEFAULT_LANG])
    template = lang_dict.get(key, TRANSLATIONS[DEFAULT_LANG].get(key, key))
    return template.format(**kwargs) if kwargs else template
