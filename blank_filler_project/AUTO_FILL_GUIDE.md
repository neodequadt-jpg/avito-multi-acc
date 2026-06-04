# 🤖 Автоматическое заполнение бланков

**Автоматическое распознавание полей на шаблоне и заполнение из файла данных (CSV, JSON)**

---

## 📌 Что это?

Скрипт автоматически:
1. ✅ Распознает поля на сканированном бланке (по тексту "Год Рождения", "ФИО" и т.д.)
2. ✅ Читает данные из CSV или JSON файла
3. ✅ Подставляет данные в соответствующие поля
4. ✅ Генерирует заполненные бланки в количестве N штук

---

## 🚀 Быстрый старт

### Шаг 1: Подготовить данные

**people.csv:**
```csv
name,year,email
Иван Петров,1990,ivan@mail.ru
Мария Сидорова,1985,maria@mail.ru
```

### Шаг 2: Запустить заполнение

```bash
# Способ 1: Интерактивно
uv run python auto_fill_examples.py

# Способ 2: В своем скрипте
python -c "from blank_filler_auto import auto_fill_from_csv; auto_fill_from_csv('blank.png', 'people.csv')"
```

### Шаг 3: Результаты в output/

```
output/
├── filled_001.png
├── filled_002.png
├── detected_fields.json
└── ...
```

---

## 📖 Подробно

### Способ 1: Простой (из CSV)

```python
from blank_filler_auto import auto_fill_from_csv

# Маппирование: какая колонка CSV = какое поле на бланке
mapping = {
    'full_name': 'name',      # поле "full_name" <- колонка "name"
    'birth_year': 'year',     # поле "birth_year" <- колонка "year"
    'email': 'email'          # поле "email" <- колонка "email"
}

# Заполнить
count = auto_fill_from_csv(
    template_path='blank.png',
    csv_path='people.csv',
    output_dir='output',
    field_mapping=mapping
)

print(f"✓ Заполнено {count} документов")
```

**Что происходит:**
1. Открывает `blank.png`
2. Автоматически распознает поля (требует Tesseract OCR)
3. Читает `people.csv`
4. Заполняет бланки по маппированию
5. Сохраняет в `output/filled_001.png`, `filled_002.png` и т.д.

---

### Способ 2: Автоматическое распознавание (OCR)

```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('blank.png', 'output')

# Автоматически обнаружить все поля на бланке
if filler.detect_fields():
    print("Найденные поля:")
    for field in filler.fields:
        print(f"  • {field.label} at ({field.x}, {field.y})")
    
    # Сохранить конфиг для последующего использования
    filler.detector.save_fields_config('detected_fields.json')
    
    # Заполнить из CSV
    filler.batch_fill('people.csv')
else:
    print("Поля не найдены - требуется Tesseract OCR")
```

**Требует установки Tesseract OCR:**

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-rus
pip install pytesseract
```

**macOS:**
```bash
brew install tesseract
pip install pytesseract
```

**Windows:**
- Скачать: https://github.com/UB-Mannheim/tesseract/wiki
- Установить
- `pip install pytesseract`

---

### Способ 3: Распознавание по шаблону (БЕЗ OCR)

```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('blank.png')

# Искать поля по ключевым словам (не требует OCR!)
patterns = {
    'Фамилия': 'surname',
    'Имя': 'name',
    'Год рождения': 'birth_year',
    'Email': 'email',
    'Телефон': 'phone'
}

filler.detect_fields(method='pattern', patterns=patterns)

if filler.fields:
    print(f"Найдено {len(filler.fields)} полей")
    filler.batch_fill('people.csv')
```

**Преимущества:**
- ✅ Не требует Tesseract
- ✅ Быстро
- ✅ Работает на любой ОС

**Недостатки:**
- ❌ Нужно указать ключевые слова вручную
- ❌ Работает только если слова есть на бланке

---

### Способ 4: Ручное определение полей

Если OCR не работает или нужен полный контроль:

```python
from blank_filler_auto import AutomaticBlankFiller, FieldInfo

filler = AutomaticBlankFiller('blank.png')

# Определить поля вручную
filler.fields = [
    FieldInfo(label='full_name', x=100, y=80),
    FieldInfo(label='birth_year', x=100, y=120),
    FieldInfo(label='email', x=100, y=160),
]

# Заполнить из CSV
filler.batch_fill('people.csv')
```

**Как найти координаты X, Y:**
1. Открыть `blank.png` в GIMP/Photoshop
2. Навести мышку на поле
3. Смотреть координаты в нижней левой части окна

Или использовать утилиту:
```bash
uv run python utils.py
# Выбрать пункт 2 (с сеткой)
```

---

## 📝 CSV vs JSON

### CSV (проще)

**Файл `people.csv`:**
```csv
name,year,email
Иван Петров,1990,ivan@mail.ru
Мария Сидорова,1985,maria@mail.ru
```

**Использование:**
```python
auto_fill_from_csv('blank.png', 'people.csv', field_mapping={...})
```

### JSON (сложнее, но гибче)

**Файл `people.json`:**
```json
[
  {
    "name": "Иван Петров",
    "year": "1990",
    "email": "ivan@mail.ru"
  },
  {
    "name": "Мария Сидорова",
    "year": "1985",
    "email": "maria@mail.ru"
  }
]
```

**Использование:**
```python
auto_fill_from_json('blank.png', 'people.json', field_mapping={...})
```

---

## 🎯 Примеры использования

### Пример 1: Заполнить паспорта

```python
from blank_filler_auto import auto_fill_from_csv

mapping = {
    'surname': 'фамилия',
    'name': 'имя',
    'patronymic': 'отчество',
    'birth_date': 'дата_рождения'
}

auto_fill_from_csv('passport_blank.png', 'people.csv', 
                  field_mapping=mapping)
```

### Пример 2: Заполнить договоры

```python
from blank_filler_auto import auto_fill_from_json

mapping = {
    'contract_number': 'номер',
    'client_name': 'клиент',
    'amount': 'сумма',
    'date': 'дата'
}

auto_fill_from_json('contract_template.png', 'contracts.json',
                   field_mapping=mapping)
```

### Пример 3: Сертификаты

```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('certificate_blank.png')

# Автоматически обнаружить
filler.detect_fields()

# Сохранить конфиг
filler.detector.save_fields_config('cert_fields.json')

# Заполнить из CSV
filler.batch_fill('students.csv', {
    'full_name': 'student_name',
    'course': 'course_name',
    'date': 'completion_date'
})
```

---

## ⚙️ Маппирование полей

**Маппирование** - это связь между:
- **Полем на бланке** (как он называется в распознавании)
- **Колонкой в CSV/JSON** (как называется в файле данных)

### Пример:

**CSV файл имеет:**
- Колонка 1: `фио` (ФИО)
- Колонка 2: `год` (Год рождения)
- Колонка 3: `email` (Email)

**Бланк имеет поля:**
- Поле 1: `full_name` (Полное имя)
- Поле 2: `birth_year` (Год рождения)
- Поле 3: `email` (Email)

**Маппирование:**
```python
mapping = {
    'full_name': 'фио',       # поле full_name <- колонка фио
    'birth_year': 'год',      # поле birth_year <- колонка год
    'email': 'email'          # поле email <- колонка email
}
```

---

## 🔧 Класс AutomaticBlankFiller

### Инициализация
```python
filler = AutomaticBlankFiller(
    template_path='blank.png',
    output_dir='output'
)
```

### Методы

#### `detect_fields(method='ocr', patterns=None)`
Обнаружить поля на шаблоне
```python
# OCR (требует Tesseract)
filler.detect_fields()

# Или по шаблону
patterns = {'Год': 'birth_year', 'Имя': 'name'}
filler.detect_fields(method='pattern', patterns=patterns)
```

#### `fill_from_data(data, output_file)`
Заполнить один бланк
```python
data = {'full_name': 'Иван Петров', 'birth_year': '1990'}
filler.fill_from_data(data, 'filled_001.png')
```

#### `batch_fill(data_path, field_mapping=None)`
Заполнить много бланков из CSV/JSON
```python
mapping = {'full_name': 'name', 'birth_year': 'year'}
filler.batch_fill('people.csv', mapping)
```

### Свойства
```python
# Список обнаруженных полей
filler.fields  # List[FieldInfo]

# Детектор полей
filler.detector  # TemplateFieldDetector
```

---

## 📊 Структура FieldInfo

```python
@dataclass
class FieldInfo:
    label: str              # Название поля (например, 'full_name')
    x: int                  # X координата
    y: int                  # Y координата
    confidence: float = 1.0 # Уверенность при распознавании (0.0-1.0)
    text_content: str = ""  # Оригинальный текст с бланка
```

---

## 📈 Batch-обработка (много документов)

```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('blank.png', 'output')

# Обнаружить поля
filler.detect_fields()

# Заполнить 100 документов из CSV
count = filler.batch_fill('data_100_rows.csv', {
    'full_name': 'name',
    'email': 'email'
})

print(f"✓ Заполнено {count} документов")
```

**Результат:**
```
output/
├── filled_001.png
├── filled_002.png
├── filled_003.png
├── ...
├── filled_100.png
└── detected_fields.json
```

---

## 🐛 Решение проблем

### Проблема: "OCR not found"
```
OCR support disabled. Install: pip install pytesseract
```

**Решение:**
```bash
# Linux
sudo apt-get install tesseract-ocr
pip install pytesseract

# macOS
brew install tesseract
pip install pytesseract

# Windows
# 1. Скачать installer: https://github.com/UB-Mannheim/tesseract/wiki
# 2. Установить
# 3. pip install pytesseract
```

### Проблема: "No fields detected"
- Убедитесь что на бланке есть текст
- Попробуйте `method='pattern'` вместо OCR
- Проверьте кодировку CSV (должна быть UTF-8)

### Проблема: "Field coordinates are wrong"
- Используйте способ 4 (ручное определение)
- Используйте утилиту `utils.py` с сеткой
- Отредактируйте `detected_fields.json` вручную

### Проблема: "Data not matching"
- Проверьте маппирование полей
- Убедитесь что названия колонок CSV совпадают с маппированием
- Проверьте кодировку (должна быть UTF-8)

---

## 💡 Советы

1. **Всегда сохраняйте `detected_fields.json`** - для повторного использования
2. **Тестируйте на одном документе** перед batch-обработкой
3. **Используйте маппирование** если названия колонок не совпадают
4. **Проверяйте кодировку CSV** - должна быть UTF-8
5. **Используйте pattern detection** если нет Tesseract

---

## 📚 Дальше

- **Примеры:** `auto_fill_examples.py`
- **Примеры данных:** `AUTO_FILL_EXAMPLES.md`
- **Основной модуль:** `blank_filler_auto.py`
- **Использование UV:** `UV_QUICKSTART.md`

---

## 🎓 Полный workflow

### Шаг 1: Подготовить данные
```bash
# CSV файл
echo "name,year,email
Иван Петров,1990,ivan@mail.ru" > people.csv
```

### Шаг 2: Обнаружить поля
```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('blank.png')
filler.detect_fields()
filler.detector.save_fields_config('fields.json')
```

### Шаг 3: Заполнить
```python
count = filler.batch_fill('people.csv', {
    'full_name': 'name',
    'birth_year': 'year',
    'email': 'email'
})
print(f"✓ Заполнено {count} документов")
```

### Шаг 4: Использовать результаты
```bash
ls -la output/  # Смотреть заполненные бланки
```

---

**Готово к использованию! 🚀**

Запустите `auto_fill_examples.py` для примеров:
```bash
uv run python auto_fill_examples.py
```
