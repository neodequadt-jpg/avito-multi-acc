#!/usr/bin/env python3
"""
Практические примеры использования blank_filler
Examples for common use cases
"""

from blank_filler import (
    BlankFiller, BlankConfig, TextConfig, TextStyle,
    ConfigLoader, FontWeight, ColorAnalyzer
)
from pathlib import Path
import csv


# ============================================================================
# ПРИМЕР 1: Заполнение простого бланка анкеты
# ============================================================================
def example_1_simple_form():
    """Заполнение простой анкеты"""
    print("[ПРИМЕР 1] Простая анкета\n")
    
    blank_config = BlankConfig(
        input_path="samples/form.png",
        output_path="output/form_filled.png",
        auto_detect_color=True
    )
    
    filler = BlankFiller(blank_config)
    
    if not filler.load_blank():
        print("Ошибка: не найден файл бланка")
        return
    
    # Заполняем поля
    fields = [
        TextConfig(text="Иван Петров", x=150, y=80, font_size=14),
        TextConfig(text="30.01.1990", x=150, y=120, font_size=12),
        TextConfig(text="Москва, Россия", x=150, y=160, font_size=12),
        TextConfig(text="+7 (999) 123-45-67", x=150, y=200, font_size=12),
    ]
    
    for field in fields:
        filler.add_text(field)
    
    filler.save()
    print("✓ Сохранено: output/form_filled.png\n")


# ============================================================================
# ПРИМЕР 2: Паспорт РФ (сложный)
# ============================================================================
def example_2_passport():
    """Заполнение паспорта РФ"""
    print("[ПРИМЕР 2] Паспорт РФ\n")
    
    blank_config = BlankConfig(
        input_path="samples/passport_blank.png",
        output_path="output/passport_filled.png",
        auto_detect_color=True,
        sample_point=(200, 100)
    )
    
    filler = BlankFiller(blank_config)
    
    if not filler.load_blank():
        print("Ошибка: не найден файл паспорта")
        return
    
    # Основная информация (печатная)
    passport_data = {
        "surname": ("ИВАНОВ", 280, 285),
        "name": ("Иван", 280, 328),
        "patronymic": ("Иванович", 280, 365),
        "birth_date": ("30 января 1990 г.", 100, 410),
        "birth_place": ("г. Москва", 100, 450),
    }
    
    for key, (value, x, y) in passport_data.items():
        text = TextConfig(
            text=value,
            x=x, y=y,
            font_size=12,
            style=TextStyle.PRINTED,
            color=(10, 10, 10)
        )
        filler.add_text(text)
    
    # Подпись (рукописная)
    signature = TextConfig(
        text="И.И. Иванов",
        x=150, y=550,
        font_name="cursive.ttf",
        font_size=18,
        style=TextStyle.HANDWRITING,
        color=(40, 40, 100),
        opacity=200,
        rotation=-5
    )
    filler.add_text(signature)
    
    # Дата заполнения
    date_text = TextConfig(
        text="15.06.2026",
        x=450, y=550,
        font_size=10,
        color=(80, 80, 80)
    )
    filler.add_text(date_text)
    
    filler.save()
    print("✓ Сохранено: output/passport_filled.png\n")


# ============================================================================
# ПРИМЕР 3: Заполнение из CSV (batch-обработка)
# ============================================================================
def example_3_batch_from_csv(csv_file="data.csv", blank_template="samples/form_blank.png"):
    """Заполнение нескольких бланков из CSV"""
    print("[ПРИМЕР 3] Batch-обработка из CSV\n")
    
    Path("output").mkdir(exist_ok=True)
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for idx, row in enumerate(reader, 1):
                print(f"  Обработка строки {idx}: {row.get('name', 'unknown')}")
                
                output_file = f"output/form_{idx:03d}_{row.get('id', 'x')}.png"
                
                config = BlankConfig(
                    input_path=blank_template,
                    output_path=output_file,
                    auto_detect_color=True
                )
                
                filler = BlankFiller(config)
                if not filler.load_blank():
                    print(f"    ✗ Ошибка загрузки бланка")
                    continue
                
                # Заполняем из CSV-данных
                texts = [
                    TextConfig(text=row.get('name', ''), x=100, y=80),
                    TextConfig(text=row.get('email', ''), x=100, y=120),
                    TextConfig(text=row.get('phone', ''), x=100, y=160),
                    TextConfig(text=row.get('address', ''), x=100, y=200),
                ]
                
                for text in texts:
                    filler.add_text(text)
                
                filler.save()
                print(f"    ✓ Сохранено: {output_file}")
        
        print(f"\n✓ Обработано {idx} документов\n")
    
    except FileNotFoundError:
        print(f"✗ CSV файл не найден: {csv_file}")
        print("Создайте CSV с колонками: id, name, email, phone, address\n")


# ============================================================================
# ПРИМЕР 4: Работа с JSON конфигом
# ============================================================================
def example_4_json_config(config_file="config_example.json"):
    """Использование JSON конфигурации"""
    print("[ПРИМЕР 4] JSON конфигурация\n")
    
    try:
        blank_config, text_configs = ConfigLoader.load_from_json(config_file)
        
        filler = BlankFiller(blank_config)
        if not filler.load_blank():
            print("Ошибка загрузки бланка")
            return
        
        for idx, text_config in enumerate(text_configs, 1):
            print(f"  [{idx}] Добавляю: '{text_config.text[:30]}...'")
            text_config = filler.add_auto_color(text_config)
            filler.add_text(text_config)
        
        filler.save()
        print(f"\n✓ Сохранено: {blank_config.output_path}\n")
    
    except FileNotFoundError:
        print(f"✗ Конфиг файл не найден: {config_file}\n")


# ============================================================================
# ПРИМЕР 5: Многострочный текст (письмо, документ)
# ============================================================================
def example_5_multiline_text():
    """Вставка многострочного текста"""
    print("[ПРИМЕР 5] Многострочный текст\n")
    
    blank_config = BlankConfig(
        input_path="samples/document_blank.png",
        output_path="output/document_filled.png"
    )
    
    filler = BlankFiller(blank_config)
    if not filler.load_blank():
        print("Ошибка: не найден файл")
        return
    
    # Основной текст письма
    letter_body = """Уважаемый Иван Иванович!

Направляем Вам документы согласно Вашему запросу.
Прилагаемые материалы содержат необходимую информацию.

С уважением,
Администрация"""
    
    text = TextConfig(
        text=letter_body,
        x=100, y=150,
        font_size=11,
        line_spacing=15,  # расстояние между строками
        color=(0, 0, 0)
    )
    
    filler.add_text(text)
    filler.save()
    print("✓ Сохранено: output/document_filled.png\n")


# ============================================================================
# ПРИМЕР 6: Цветной текст и прозрачность
# ============================================================================
def example_6_colors_and_opacity():
    """Работа с цветами и прозрачностью"""
    print("[ПРИМЕР 6] Цвета и прозрачность\n")
    
    blank_config = BlankConfig(
        input_path="samples/form_blank.png",
        output_path="output/form_colored.png"
    )
    
    filler = BlankFiller(blank_config)
    if not filler.load_blank():
        return
    
    # Разные цвета и прозрачность
    colored_texts = [
        # Черный - основной текст
        TextConfig(
            text="Основной текст",
            x=100, y=100,
            color=(0, 0, 0),
            opacity=255
        ),
        # Красный - важное
        TextConfig(
            text="ВАЖНО!",
            x=100, y=150,
            color=(255, 0, 0),
            opacity=255,
            font_size=14
        ),
        # Синий - ссылка/ссылка
        TextConfig(
            text="Дополнительно",
            x=100, y=200,
            color=(0, 0, 255),
            opacity=255
        ),
        # Серый прозрачный - справка
        TextConfig(
            text="Справочная информация",
            x=100, y=250,
            color=(128, 128, 128),
            opacity=150  # полупрозрачный
        ),
    ]
    
    for text in colored_texts:
        filler.add_text(text)
    
    filler.save()
    print("✓ Сохранено: output/form_colored.png\n")


# ============================================================================
# ПРИМЕР 7: Поворот текста (например, для подписей)
# ============================================================================
def example_7_rotated_text():
    """Текст под углом (подписи, штампы)"""
    print("[ПРИМЕР 7] Текст под углом\n")
    
    blank_config = BlankConfig(
        input_path="samples/document_blank.png",
        output_path="output/document_rotated.png"
    )
    
    filler = BlankFiller(blank_config)
    if not filler.load_blank():
        return
    
    rotations = [
        ("Горизонтально", 0),
        ("Слегка наклонено", -5),
        ("На углу", -30),
        ("Почти вертикально", -85),
    ]
    
    y_pos = 100
    for text, angle in rotations:
        filler.add_text(TextConfig(
            text=text,
            x=200, y=y_pos,
            rotation=angle,
            font_size=12,
            color=(0, 0, 150)
        ))
        y_pos += 100
    
    filler.save()
    print("✓ Сохранено: output/document_rotated.png\n")


# ============================================================================
# ПРИМЕР 8: Анализ цветов (auto-detect)
# ============================================================================
def example_8_color_detection():
    """Автоматическое определение цвета из бланка"""
    print("[ПРИМЕР 8] Определение цвета из бланка\n")
    
    blank_config = BlankConfig(
        input_path="samples/form_blank.png",
        output_path="output/form_auto_color.png",
        auto_detect_color=True,
        sample_point=(100, 100)  # откуда брать образец
    )
    
    filler = BlankFiller(blank_config)
    if not filler.load_blank():
        return
    
    # Анализируем исходные цвета
    from PIL import Image
    original = Image.open(blank_config.input_path)
    
    detected_color = ColorAnalyzer.get_dominant_color(original, blank_config.sample_point)
    brightness = ColorAnalyzer.get_average_brightness(original)
    
    print(f"  Обнаруженный цвет RGB: {detected_color}")
    print(f"  Яркость: {brightness:.2%}\n")
    
    # Используем обнаруженный цвет
    text = TextConfig(
        text="Этот текст подходит по цвету",
        x=100, y=100
    )
    text = filler.add_auto_color(text)
    filler.add_text(text)
    filler.save()
    
    print(f"✓ Сохранено: output/form_auto_color.png\n")


# ============================================================================
# ПРИМЕР 9: Создание шаблона для повторного использования
# ============================================================================
def example_9_template_system():
    """Система шаблонов для разных типов документов"""
    print("[ПРИМЕР 9] Система шаблонов\n")
    
    # Определяем шаблоны для разных документов
    templates = {
        "passport": {
            "blank": "samples/passport_blank.png",
            "fields": [
                {"name": "surname", "x": 280, "y": 285},
                {"name": "name", "x": 280, "y": 328},
                {"name": "patronymic", "x": 280, "y": 365},
            ]
        },
        "form": {
            "blank": "samples/form_blank.png",
            "fields": [
                {"name": "full_name", "x": 100, "y": 80},
                {"name": "email", "x": 100, "y": 120},
                {"name": "phone", "x": 100, "y": 160},
            ]
        }
    }
    
    # Пример заполнения через шаблон
    def fill_from_template(template_name, data, output_file):
        if template_name not in templates:
            print(f"  ✗ Шаблон '{template_name}' не найден")
            return False
        
        template = templates[template_name]
        config = BlankConfig(
            input_path=template["blank"],
            output_path=output_file,
            auto_detect_color=True
        )
        
        filler = BlankFiller(config)
        if not filler.load_blank():
            return False
        
        for field in template["fields"]:
            if field["name"] in data:
                text = TextConfig(
                    text=str(data[field["name"]]),
                    x=field["x"],
                    y=field["y"],
                    font_size=12
                )
                filler.add_text(text)
        
        filler.save()
        print(f"  ✓ Сохранено: {output_file}")
        return True
    
    # Используем шаблон
    passport_data = {
        "surname": "ИВАНОВ",
        "name": "Иван",
        "patronymic": "Иванович",
    }
    fill_from_template("passport", passport_data, "output/passport_from_template.png")
    
    form_data = {
        "full_name": "Иван И. Иванов",
        "email": "ivan@example.com",
        "phone": "+7 999 123-45-67",
    }
    fill_from_template("form", form_data, "output/form_from_template.png")
    
    print()


# ============================================================================
# ПРИМЕР 10: Обработка ошибок и логирование
# ============================================================================
def example_10_error_handling():
    """Правильная обработка ошибок"""
    print("[ПРИМЕР 10] Обработка ошибок\n")
    
    test_cases = [
        ("несуществующий.png", "output/result.png"),
        ("samples/form_blank.png", "output/result.png"),
    ]
    
    for input_file, output_file in test_cases:
        print(f"  Попытка: {input_file}")
        
        config = BlankConfig(input_path=input_file, output_path=output_file)
        filler = BlankFiller(config)
        
        if not filler.load_blank():
            print(f"    ✗ Ошибка: файл не найден\n")
            continue
        
        try:
            text = TextConfig(text="Тест", x=100, y=100)
            filler.add_text(text)
            
            if filler.save():
                print(f"    ✓ Успешно\n")
            else:
                print(f"    ✗ Ошибка сохранения\n")
        
        except Exception as e:
            print(f"    ✗ Ошибка: {e}\n")


# ============================================================================
# MAIN
# ============================================================================
def main():
    """Запуск всех примеров"""
    
    print("=" * 70)
    print("BLANK FILLER - Практические примеры")
    print("=" * 70)
    print()
    
    # Создаем папку для output
    Path("output").mkdir(exist_ok=True)
    
    # Запускаем примеры
    examples = [
        ("1", "Простая анкета", example_1_simple_form),
        ("2", "Паспорт РФ", example_2_passport),
        ("3", "Batch из CSV", example_3_batch_from_csv),
        ("4", "JSON конфиг", example_4_json_config),
        ("5", "Многострочный текст", example_5_multiline_text),
        ("6", "Цвета и прозрачность", example_6_colors_and_opacity),
        ("7", "Поворот текста", example_7_rotated_text),
        ("8", "Auto-detect цвета", example_8_color_detection),
        ("9", "Система шаблонов", example_9_template_system),
        ("10", "Обработка ошибок", example_10_error_handling),
    ]
    
    print("Доступные примеры:")
    for num, name, _ in examples:
        print(f"  {num}. {name}")
    print()
    
    # Можно запустить конкретный пример или все
    response = input("Введите номер примера (или 'all' для всех): ").strip()
    
    if response.lower() == 'all':
        for num, name, func in examples:
            try:
                func()
            except Exception as e:
                print(f"✗ Ошибка в примере {num}: {e}\n")
    else:
        try:
            idx = int(response) - 1
            if 0 <= idx < len(examples):
                examples[idx][2]()
            else:
                print("Неверный номер")
        except (ValueError, IndexError):
            print("Неверный ввод")
    
    print("=" * 70)
    print("Примеры завершены!")
    print("=" * 70)


if __name__ == "__main__":
    main()
