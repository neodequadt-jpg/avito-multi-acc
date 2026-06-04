# ⚡ QUICK START - Blank Filler

## 5 минут до первого заполненного документа

### Шаг 1️⃣: Установка (2 минуты)

```bash
# Базовая установка (только для PNG/JPG)
pip install Pillow

# С поддержкой PDF (опционально)
pip install Pillow PyPDF2 reportlab

# Системные шрифты (Linux)
sudo apt-get install fonts-dejavu fonts-liberation
```

### Шаг 2️⃣: Подготовка файлов

```
your_project/
├── blank_filler.py          # Основной скрипт
├── utils.py                 # Утилиты
├── examples.py              # Примеры
├── config_example.json      # Пример конфига
├── samples/
│   └── blank_form.png       # ← ВАША сканированная форма
└── output/                  # Сюда будут сохранены результаты
```

### Шаг 3️⃣: Первый запуск (3 минуты)

#### Вариант A: Через JSON конфиг (простой способ)

**1. Создайте `config.json`:**

```json
{
  "blank": {
    "input_path": "samples/blank_form.png",
    "output_path": "output/filled.png",
    "auto_detect_color": true
  },
  "texts": [
    {
      "text": "Иван Петров",
      "x": 100,
      "y": 50,
      "font_size": 14
    },
    {
      "text": "30.01.1990",
      "x": 100,
      "y": 100,
      "font_size": 12
    }
  ]
}
```

**2. Запустите:**

```bash
python blank_filler.py config.json
```

**3. Результат в `output/filled.png`** ✓

#### Вариант B: Через Python код (гибкий способ)

**1. Создайте `fill_my_form.py`:**

```python
from blank_filler import BlankFiller, BlankConfig, TextConfig, TextStyle

# Конфигурируем бланк
config = BlankConfig(
    input_path="samples/blank_form.png",
    output_path="output/filled.png",
    auto_detect_color=True  # автоматически определяет цвет
)

# Создаем объект для заполнения
filler = BlankFiller(config)
filler.load_blank()

# Добавляем текст
filler.add_text(TextConfig(
    text="Иван Петров",
    x=100,
    y=50,
    font_size=14,
    style=TextStyle.PRINTED
))

filler.add_text(TextConfig(
    text="30.01.1990",
    x=100,
    y=100,
    font_size=12
))

# Сохраняем результат
filler.save()
print("✓ Готово! Результат в output/filled.png")
```

**2. Запустите:**

```bash
python fill_my_form.py
```

---

## 🎯 Как узнать координаты X, Y?

### Способ 1️⃣: С помощью утилиты (автоматический)

```bash
python utils.py
# Выбираете пункт "2" → путь к бланку → получаете marked_image.png с сеткой
```

### Способ 2️⃣: GIMP/Photoshop

1. Открыть бланк в GIMP
2. Hover (навести) мышку над нужной точкой
3. Внизу слева видны координаты (X, Y)

### Способ 3️⃣: Python скрипт

```python
from PIL import Image

img = Image.open("blank.png")
print(f"Размер: {img.size}")  # Узнаете размер

# Откройте в программе (GIMP) и смотрите координаты при наведении
```

---

## 📋 Типичные координаты (примеры)

```
Паспорт РФ:
  - ФИО: (280, 285)
  - Дата рождения: (100, 410)
  - Место рождения: (100, 450)

Простая форма:
  - Поле 1: (100, 80)
  - Поле 2: (100, 120)
  - Поле 3: (100, 160)

Письмо/документ:
  - Основной текст: (100, 150)
  - Подпись: (300, 400)
  - Дата: (400, 400)
```

---

## 🔧 Типичные параметры текста

### Печатный текст (основной)
```python
TextConfig(
    text="Обычный текст",
    x=100, y=100,
    font_size=12,
    style=TextStyle.PRINTED,  # или просто не указывать
    color=(0, 0, 0)  # черный
)
```

### Рукописный текст (подпись)
```python
TextConfig(
    text="Подпись",
    x=300, y=400,
    font_size=16,
    style=TextStyle.HANDWRITING,  # рукописный стиль
    color=(40, 40, 100),  # синеватый
    opacity=200,  # полупрозрачный
    rotation=-5  # небольшой наклон
)
```

### Стандартные цвета RGB
```
(0, 0, 0)        черный
(255, 255, 255)  белый
(255, 0, 0)      красный
(0, 0, 255)      синий
(100, 100, 100)  серый
```

---

## 🚀 Batch-обработка (много документов)

### Из CSV файла

```python
import csv
from blank_filler import BlankFiller, BlankConfig, TextConfig

# CSV с колонками: name, birth_date
with open('people.csv', 'r') as f:
    reader = csv.DictReader(f)
    
    for idx, row in enumerate(reader, 1):
        config = BlankConfig(
            input_path="blank.png",
            output_path=f"output/filled_{idx:03d}.png"
        )
        
        filler = BlankFiller(config)
        filler.load_blank()
        
        filler.add_text(TextConfig(
            text=row['name'],
            x=100, y=100, font_size=14
        ))
        
        filler.add_text(TextConfig(
            text=row['birth_date'],
            x=100, y=150, font_size=12
        ))
        
        filler.save()
        print(f"✓ Обработан документ {idx}")
```

---

## 🎨 Примеры на разные случаи

### Пример 1: Простая анкета
```python
from blank_filler import *

filler = BlankFiller(BlankConfig("form.png", "form_filled.png"))
filler.load_blank()

# ФИО
filler.add_text(TextConfig("Иван Петров", 100, 80))
# Email
filler.add_text(TextConfig("ivan@mail.ru", 100, 120))
# Телефон  
filler.add_text(TextConfig("+7 999 123-45-67", 100, 160))

filler.save()
```

### Пример 2: Паспорт
```python
filler = BlankFiller(BlankConfig("passport.png", "passport_filled.png"))
filler.load_blank()

filler.add_text(TextConfig("ИВАНОВ", 280, 285, font_size=16))
filler.add_text(TextConfig("Иван", 280, 328))
filler.add_text(TextConfig("Иванович", 280, 365))

# Подпись (рукописная)
filler.add_text(TextConfig(
    "И.И. Иванов", 150, 550,
    font_name="cursive.ttf", font_size=18,
    style=TextStyle.HANDWRITING,
    opacity=200, rotation=-5
))

filler.save()
```

### Пример 3: Многострочный текст
```python
text = """Уважаемый Иван Иванович!

Направляем Вам документы.
С уважением,
Администрация"""

filler.add_text(TextConfig(
    text=text,
    x=100, y=150,
    font_size=11,
    line_spacing=15  # расстояние между строками
))
```

---

## ⚙️ Полезные утилиты

### Анализ изображения
```bash
python utils.py
# Пункт 1 → путь к файлу → информация о размере, цвете, яркости
```

### Проверка конфига
```bash
python utils.py
# Пункт 3 → путь к config.json → проверка на ошибки
```

### Определение координат (с сеткой)
```bash
python utils.py
# Пункт 2 → путь к бланку → создается marked_image.png с сеткой
```

---

## 🐛 Решение проблем

### Текст не видно
- Проверьте цвет: `color=(0, 0, 0)`
- Увеличьте opacity: `opacity=255`
- Проверьте координаты X, Y

### Текст размыт
- Используйте `font_size=14` вместо `12`
- Используйте `font_name="georgia.ttf"`

### Рукописный текст выглядит странно
- Увеличьте `blur_handwriting`: с 0.3 на 0.5
- Добавьте наклон: `rotation=-3`

### Шрифт не найден
```python
# Используйте полный путь
font_name="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
```

### Цвет не совпадает
```python
# Включите автоопределение
blank_config.auto_detect_color = True
```

---

## 📚 Дальше...

- **README.md** - полная документация
- **examples.py** - 10 практических примеров
- **utils.py** - вспомогательные инструменты
- **config_example.json** - шаблон конфига

---

## ✅ Checklist для первого документа

- [ ] Установлены зависимости (`pip install Pillow`)
- [ ] Подготовлен бланк (PNG/JPG)
- [ ] Определены координаты X, Y для полей
- [ ] Создан config.json или fill_script.py
- [ ] Запущен скрипт
- [ ] Результат в output/ папке
- [ ] Текст совпадает по стилю и цвету ✓

---

## 💡 Pro Tips

1. **Всегда используйте auto_detect_color** для автоматического подбора цвета
2. **Начните с простых текстов**, потом добавляйте сложные стили
3. **Сохраняйте конфиги в JSON** для повторного использования
4. **Для batch-обработки** используйте CSV + Python цикл
5. **Тестируйте на одном документе** перед обработкой 100+ файлов

---

## 🎓 Примеры использования

```bash
# Запуск примеров (интерактивно)
python examples.py

# Использование утилит
python utils.py

# Ваш скрипт
python fill_my_form.py

# Через конфиг
python blank_filler.py my_config.json
```

---

**Готово к работе! 🚀**

Успехов в заполнении документов!
