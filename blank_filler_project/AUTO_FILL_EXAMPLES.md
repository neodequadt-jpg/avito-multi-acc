# Примеры данных для автоматического заполнения

## 📄 people.csv

```csv
name,year,email,phone,address
Иван Петров,1990,ivan@mail.ru,+7 999 123-45-67,"ул. Ленина, д. 5"
Мария Сидорова,1985,maria@mail.ru,+7 999 234-56-78,"пр. Мира, д. 10"
Петр Иванов,1995,petr@mail.ru,+7 999 345-67-89,"ул. Грибоедова, д. 15"
Анна Соколова,1992,anna@mail.ru,+7 999 456-78-90,"пр. Ленинский, д. 20"
Юрий Морозов,1988,yuri@mail.ru,+7 999 567-89-01,"ул. Достоевского, д. 25"
```

### Использование:
```python
from blank_filler_auto import auto_fill_from_csv

mapping = {
    'full_name': 'name',
    'birth_year': 'year',
    'email': 'email',
    'phone': 'phone',
    'address': 'address'
}

auto_fill_from_csv(
    template_path='blank.png',
    csv_path='people.csv',
    output_dir='output',
    field_mapping=mapping
)
```

---

## 📋 employees.json

```json
[
  {
    "id": "EMP001",
    "full_name": "Иван Петров",
    "position": "Инженер",
    "department": "IT",
    "start_date": "01.01.2020",
    "salary": "150000"
  },
  {
    "id": "EMP002",
    "full_name": "Мария Сидорова",
    "position": "Дизайнер",
    "department": "Creative",
    "start_date": "15.03.2019",
    "salary": "120000"
  },
  {
    "id": "EMP003",
    "full_name": "Петр Иванов",
    "position": "Менеджер",
    "department": "Sales",
    "start_date": "10.06.2021",
    "salary": "100000"
  }
]
```

### Использование:
```python
from blank_filler_auto import auto_fill_from_json

mapping = {
    'full_name': 'full_name',
    'position': 'position',
    'department': 'department',
    'start_date': 'start_date'
}

auto_fill_from_json(
    template_path='employee_form.png',
    json_path='employees.json',
    output_dir='output',
    field_mapping=mapping
)
```

---

## 📊 passport_data.csv

```csv
фио,год_рождения,место_рождения,серия,номер
ИВАНОВ Иван Иванович,30.01.1990,г. Москва,1234,567890
ПЕТРОВ Петр Петрович,15.05.1985,г. СПб,5678,901234
СИДОРОВ Сергей Сидорович,20.11.1995,г. Казань,9012,345678
```

### Использование с pattern detection:
```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('passport_blank.png')

# Обнаружить поля по шаблону
patterns = {
    'Фамилия': 'фио',
    'Год рождения': 'год_рождения',
    'Место рождения': 'место_рождения',
    'Серия': 'серия',
    'Номер': 'номер'
}

filler.detect_fields(method='pattern', patterns=patterns)
filler.batch_fill('passport_data.csv')
```

---

## 🎓 students.json

```json
{
  "students": [
    {
      "name": "Иванов А.И.",
      "group": "ПМ-21",
      "subject": "Математика",
      "grade": "5",
      "date": "15.06.2026"
    },
    {
      "name": "Петрова М.В.",
      "group": "ПМ-21",
      "subject": "Физика",
      "grade": "4",
      "date": "15.06.2026"
    },
    {
      "name": "Сидоров И.П.",
      "group": "ПМ-22",
      "subject": "Информатика",
      "grade": "5",
      "date": "15.06.2026"
    }
  ]
}
```

---

## 🏥 patients.csv

```csv
фио,дата_рождения,диагноз,врач,дата_приема
Иванов И.И.,30.01.1990,ОРЗ,Сидоров А.В.,15.06.2026
Петрова П.П.,25.05.1985,Грипп,Иванова М.И.,15.06.2026
Сидоров С.С.,10.03.1995,Бронхит,Петров И.А.,15.06.2026
```

---

## 💼 contracts.json

```json
[
  {
    "number": "001-2026",
    "date": "01.01.2026",
    "client": "ООО Рога и Копыта",
    "amount": "500000",
    "manager": "Иван Петров",
    "signature_date": "01.01.2026"
  },
  {
    "number": "002-2026",
    "date": "05.01.2026",
    "client": "АО Ветер и Солнце",
    "amount": "750000",
    "manager": "Мария Сидорова",
    "signature_date": "05.01.2026"
  }
]
```

---

## 📝 invoices.csv

```csv
invoice_number,date,client,amount,tax,total,manager
ИНВ-001,01.06.2026,ООО Альфа,10000,1800,11800,И.П. Петров
ИНВ-002,05.06.2026,АО Бета,25000,4500,29500,М.В. Сидорова
ИНВ-003,10.06.2026,ЗАО Гамма,15000,2700,17700,П.С. Иванов
```

---

## 🎟️ certificates.json

```json
[
  {
    "certificate_number": "2026-001",
    "recipient": "Иван Иванович Петров",
    "course": "Python для начинающих",
    "completion_date": "15.06.2026",
    "instructor": "Сергей Сидоров",
    "rating": "5"
  },
  {
    "certificate_number": "2026-002",
    "recipient": "Мария Петровна Сидорова",
    "course": "Веб-разработка",
    "completion_date": "20.06.2026",
    "instructor": "Иван Петров",
    "rating": "5"
  }
]
```

---

## 🗒️ Примеры скриптов для заполнения

### Вариант 1: Простой (из CSV)

```python
from blank_filler_auto import auto_fill_from_csv

# Маппирование полей CSV -> поля на бланке
mapping = {
    'full_name': 'фио',
    'birth_year': 'год_рождения',
    'email': 'email'
}

# Заполнить
count = auto_fill_from_csv(
    template_path='template.png',
    csv_path='data.csv',
    output_dir='output',
    field_mapping=mapping
)

print(f"✓ Заполнено {count} документов")
```

### Вариант 2: Автоматическое распознавание

```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('template.png', 'output')

# Автоматически обнаружить поля на бланке (OCR)
if filler.detect_fields():
    print("Обнаруженные поля:")
    for field in filler.fields:
        print(f"  • {field.label} at ({field.x}, {field.y})")
    
    # Сохранить конфиг для дальнейшего использования
    filler.detector.save_fields_config('detected_fields.json')
    
    # Заполнить из CSV
    filler.batch_fill('data.csv')
else:
    print("Не удалось обнаружить поля")
```

### Вариант 3: По шаблону

```python
from blank_filler_auto import AutomaticBlankFiller

filler = AutomaticBlankFiller('passport.png')

# Искать поля по ключевым словам
patterns = {
    'Фамилия': 'surname',
    'Имя': 'name',
    'Отчество': 'patronymic',
    'Год рождения': 'birth_year'
}

filler.detect_fields(method='pattern', patterns=patterns)
filler.batch_fill('passport_data.csv')
```

### Вариант 4: Ручной контроль

```python
from blank_filler_auto import AutomaticBlankFiller
import json

filler = AutomaticBlankFiller('template.png')

# Обнаружить поля
filler.detect_fields()

# Сохранить и отредактировать конфиг вручную
filler.detector.save_fields_config('detected_fields.json')

# Затем использовать отредактированный конфиг
# for filling...
```

---

## 📋 Как подготовить свои данные

### CSV:
```
1. Открыть Excel или текстовый редактор
2. Создать таблицу с нужными колонками
3. Сохранить как CSV (кодировка UTF-8)
```

### JSON:
```
1. Создать массив объектов
2. Каждый объект = один документ
3. Ключи объекта = поля на бланке
```

---

## ⚙️ Обязательно!

Для использования **автоматического распознавания (OCR)** нужно установить:

### Linux (Ubuntu/Debian):
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-rus
pip install pytesseract
```

### macOS:
```bash
brew install tesseract
pip install pytesseract
```

### Windows:
1. Скачать: https://github.com/UB-Mannheim/tesseract/wiki
2. Установить Tesseract
3. `pip install pytesseract`

Или использовать mode='pattern' (не требует OCR):
```python
filler.detect_fields(method='pattern', patterns={...})
```

---

## 💡 Tips

1. **Используйте маппирование** для связи CSV колонок и полей бланка
2. **Сохраняйте `detected_fields.json`** для последующего использования
3. **Тестируйте на одном бланке** перед batch-обработкой
4. **Используйте pattern detection** если нет Tesseract
5. **Проверяйте кодировку файлов** (должна быть UTF-8)

---

**Готово к использованию! 🚀**
