#!/usr/bin/env python3
"""
Автоматическое заполнение бланков из CSV/JSON
Полностью готовый скрипт для использования
"""

import sys
from pathlib import Path
from blank_filler_auto import (
    AutomaticBlankFiller,
    auto_fill_from_csv,
    auto_fill_from_json
)


def example_1_simple_csv():
    """Пример 1: Простое заполнение из CSV"""
    print("\n" + "="*70)
    print("[ПРИМЕР 1] Простое заполнение из CSV")
    print("="*70)
    
    # Создать пример CSV если его нет
    csv_file = "people.csv"
    if not Path(csv_file).exists():
        print(f"Создаю пример CSV: {csv_file}")
        with open(csv_file, 'w', encoding='utf-8') as f:
            f.write("""name,year,email
Иван Петров,1990,ivan@mail.ru
Мария Сидорова,1985,maria@mail.ru
Петр Иванов,1995,petr@mail.ru
""")
        print(f"✓ Создан {csv_file}\n")
    
    # Маппирование полей
    mapping = {
        'full_name': 'name',
        'birth_year': 'year',
        'email': 'email'
    }
    
    # Заполнить
    count = auto_fill_from_csv(
        template_path='samples/blank_form.png',
        csv_path=csv_file,
        output_dir='output',
        field_mapping=mapping
    )
    
    print(f"✓ Заполнено {count} документов в папке output/\n")


def example_2_ocr_detection():
    """Пример 2: Автоматическое распознавание полей (OCR)"""
    print("\n" + "="*70)
    print("[ПРИМЕР 2] Автоматическое распознавание полей (OCR)")
    print("="*70)
    print()
    
    template = 'samples/blank_form.png'
    
    if not Path(template).exists():
        print(f"✗ Файл не найден: {template}")
        print("Используйте свой бланк\n")
        return
    
    print(f"Обнаруживаю поля на шаблоне: {template}\n")
    
    filler = AutomaticBlankFiller(template, 'output')
    
    # Обнаружить поля (требует Tesseract OCR)
    if filler.detect_fields():
        print("✓ Обнаруженные поля:\n")
        for i, field in enumerate(filler.fields, 1):
            print(f"  {i}. {field.label}")
            print(f"     Позиция: ({field.x}, {field.y})")
            print(f"     Уверенность: {field.confidence:.0%}")
            print()
        
        # Сохранить конфиг
        filler.detector.save_fields_config('output/detected_fields.json')
        print("✓ Конфиг сохранен: output/detected_fields.json\n")
    else:
        print("✗ Не удалось обнаружить поля")
        print("Требуется установка Tesseract OCR")
        print("Смотри: https://github.com/UB-Mannheim/tesseract/wiki\n")


def example_3_pattern_detection():
    """Пример 3: Распознавание по ключевым словам (без OCR)"""
    print("\n" + "="*70)
    print("[ПРИМЕР 3] Распознавание по шаблону (не требует OCR)")
    print("="*70)
    print()
    
    template = 'samples/blank_form.png'
    
    # Определить ключевые слова для поиска
    patterns = {
        'Фамилия': 'surname',
        'Имя': 'name',
        'Отчество': 'patronymic',
        'Год рождения': 'birth_year',
        'Email': 'email',
        'Телефон': 'phone',
        'Адрес': 'address'
    }
    
    print("Ищу поля по ключевым словам:\n")
    for pattern, field_name in patterns.items():
        print(f"  • '{pattern}' -> {field_name}")
    print()
    
    filler = AutomaticBlankFiller(template)
    
    if filler.detect_fields(method='pattern', patterns=patterns):
        print(f"✓ Найдено {len(filler.fields)} полей\n")
        filler.detector.save_fields_config('output/pattern_fields.json')
    else:
        print("✗ Поля не найдены\n")


def example_4_batch_with_mapping():
    """Пример 4: Batch-обработка с маппированием"""
    print("\n" + "="*70)
    print("[ПРИМЕР 4] Batch-обработка с маппированием полей")
    print("="*70)
    print()
    
    # Создать пример CSV с другими названиями колонок
    csv_file = "employees.csv"
    if not Path(csv_file).exists():
        print(f"Создаю пример CSV: {csv_file}\n")
        with open(csv_file, 'w', encoding='utf-8') as f:
            f.write("""фио,должность,отдел,телефон
Иван Петров,Инженер,IT,+7 999 123-45-67
Мария Сидорова,Дизайнер,Creative,+7 999 234-56-78
Петр Иванов,Менеджер,Sales,+7 999 345-67-89
""")
        print(f"✓ Создан {csv_file}\n")
    
    # Маппирование: какая колонка CSV соответствует какому полю
    mapping = {
        'full_name': 'фио',
        'position': 'должность',
        'department': 'отдел',
        'phone': 'телефон'
    }
    
    print("Маппирование полей:")
    for field, csv_col in mapping.items():
        print(f"  • {field} <- {csv_col}")
    print()
    
    filler = AutomaticBlankFiller('samples/blank_form.png', 'output')
    
    if filler.detect_fields():
        count = filler.batch_fill(csv_file, mapping)
        print(f"✓ Обработано {count} документов\n")
    else:
        print("✗ Не удалось обнаружить поля\n")


def example_5_from_json():
    """Пример 5: Заполнение из JSON"""
    print("\n" + "="*70)
    print("[ПРИМЕР 5] Заполнение из JSON")
    print("="*70)
    print()
    
    # Создать пример JSON
    json_file = "contracts.json"
    if not Path(json_file).exists():
        print(f"Создаю пример JSON: {json_file}\n")
        with open(json_file, 'w', encoding='utf-8') as f:
            f.write("""{
  "contracts": [
    {
      "number": "001-2026",
      "client": "ООО Альфа",
      "amount": "500000",
      "date": "01.06.2026"
    },
    {
      "number": "002-2026",
      "client": "АО Бета",
      "amount": "750000",
      "date": "05.06.2026"
    }
  ]
}
""")
        print(f"✓ Создан {json_file}\n")
    
    mapping = {
        'contract_number': 'number',
        'client_name': 'client',
        'contract_amount': 'amount',
        'contract_date': 'date'
    }
    
    print("Маппирование полей JSON:")
    for field, json_key in mapping.items():
        print(f"  • {field} <- {json_key}")
    print()
    
    count = auto_fill_from_json(
        template_path='samples/blank_form.png',
        json_path=json_file,
        output_dir='output',
        field_mapping=mapping
    )
    
    print(f"✓ Заполнено {count} документов из JSON\n")


def example_6_custom_script():
    """Пример 6: Пользовательский скрипт"""
    print("\n" + "="*70)
    print("[ПРИМЕР 6] Пользовательский скрипт заполнения")
    print("="*70)
    print()
    
    from blank_filler_auto import AutomaticBlankFiller, DataLoader
    
    template = 'samples/blank_form.png'
    
    # Загрузить данные из CSV
    data = DataLoader.load_csv('people.csv')
    
    if not data:
        print("Данные не загружены\n")
        return
    
    print(f"Загружены данные: {len(data)} записей\n")
    
    # Создать filler
    filler = AutomaticBlankFiller(template, 'output')
    
    # Обнаружить поля
    if not filler.detect_fields():
        print("✗ Поля не обнаружены\n")
        return
    
    print(f"Найдено полей: {len(filler.fields)}\n")
    
    # Заполнить вручную с логированием
    for idx, record in enumerate(data, 1):
        print(f"  [{idx}] Обработка: {record.get('name', 'Unknown')}")
        
        # Для каждого поля на бланке найти данные
        output_file = f"custom_{idx:03d}.png"
        filler.fill_from_data(record, output_file)
    
    print(f"\n✓ Заполнено {len(data)} документов\n")


def example_7_manual_fields():
    """Пример 7: Ручное определение полей"""
    print("\n" + "="*70)
    print("[ПРИМЕР 7] Ручное определение полей")
    print("="*70)
    print()
    
    from blank_filler_auto import AutomaticBlankFiller, FieldInfo
    
    template = 'samples/blank_form.png'
    
    filler = AutomaticBlankFiller(template, 'output')
    
    # Ручно определить поля
    filler.fields = [
        FieldInfo(label='full_name', x=100, y=80),
        FieldInfo(label='birth_year', x=100, y=120),
        FieldInfo(label='email', x=100, y=160),
    ]
    
    print("Определены поля:")
    for field in filler.fields:
        print(f"  • {field.label} at ({field.x}, {field.y})")
    print()
    
    # Заполнить из CSV
    filler.batch_fill('people.csv')
    
    print()


def main():
    """Главное меню"""
    
    print("\n" + "="*70)
    print("BLANK FILLER AUTO - Автоматическое заполнение бланков")
    print("="*70)
    print()
    
    print("Доступные примеры:")
    print("  1. Простое заполнение из CSV")
    print("  2. Автоматическое распознавание полей (OCR)")
    print("  3. Распознавание по шаблону (без OCR)")
    print("  4. Batch-обработка с маппированием")
    print("  5. Заполнение из JSON")
    print("  6. Пользовательский скрипт")
    print("  7. Ручное определение полей")
    print("  0. Выход")
    print()
    
    if len(sys.argv) > 1:
        choice = sys.argv[1]
    else:
        choice = input("Выберите номер примера: ").strip()
    
    examples = {
        '1': ('Простое заполнение из CSV', example_1_simple_csv),
        '2': ('OCR распознавание', example_2_ocr_detection),
        '3': ('Распознавание по шаблону', example_3_pattern_detection),
        '4': ('Batch с маппированием', example_4_batch_with_mapping),
        '5': ('Заполнение из JSON', example_5_from_json),
        '6': ('Пользовательский скрипт', example_6_custom_script),
        '7': ('Ручные поля', example_7_manual_fields),
    }
    
    if choice == '0':
        print("До встречи! 👋\n")
    elif choice in examples:
        name, func = examples[choice]
        try:
            func()
        except Exception as e:
            print(f"\n✗ Ошибка: {e}\n")
    else:
        print("✗ Неверный выбор\n")


if __name__ == "__main__":
    main()
