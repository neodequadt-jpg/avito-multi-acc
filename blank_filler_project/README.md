# Blank Filler Pro - Заполнение бланков с сохранением стилей

**Профессиональный инструмент для вставки текста (печатного и рукописного) в сканированные бланки, формы и документы.**

---

## 📋 Возможности

✅ Вставка текста в PNG/JPG/GIF с сохранением фона  
✅ Печатный и рукописный текст  
✅ Автоматическое определение цвета из бланка  
✅ Поддержка множества шрифтов (включая кириллицу)  
✅ Управление прозрачностью (RGBA)  
✅ Поворот текста на любой угол  
✅ Многострочный текст с контролем межстрочного расстояния  
✅ JSON-конфигурация для автоматизации  
✅ PDF-поддержка (опционально)  
✅ Логирование всех операций  
✅ Кеширование шрифтов для производительности  

---

## 🛠️ Установка

### Базовые зависимости
```bash
pip install Pillow
```

### С поддержкой PDF
```bash
pip install Pillow PyPDF2 reportlab
```

### Debian/Ubuntu (системные шрифты)
```bash
sudo apt-get install fonts-dejavu fonts-liberation fonts-noto-cjk
```

### macOS
Шрифты уже установлены в `/System/Library/Fonts/` и `/Library/Fonts/`

### Windows
Используются встроенные шрифты из `C:\Windows\Fonts\`

---

## 🚀 Быстрый старт

### Способ 1: JSON конфигурация (рекомендуется)

```bash
python blank_filler.py config.json
```

**Структура config.json:**
```json
{
  "blank": {
    "input_path": "blank_form.png",
    "output_path": "filled_form.png",
    "auto_detect_color": true
  },
  "texts": [
    {
      "text": "Иван Петров",
      "x": 100,
      "y": 50,
      "font_size": 14,
      "style": "printed"
    }
  ]
}
```

### Способ 2: Прямой Python код

```python
from blank_filler import BlankFiller, BlankConfig, TextConfig, TextStyle

# Конфигурация бланка
blank_config = BlankConfig(
    input_path="blank.png",
    output_path="filled.png",
    auto_detect_color=True
)

# Создаем filler
filler = BlankFiller(blank_config)
filler.load_blank()

# Добавляем текст
text = TextConfig(
    text="Фамилия: Иванов",
    x=100,
    y=80,
    font_name="arial.ttf",
    font_size=14,
    style=TextStyle.PRINTED,
    color=(0, 0, 0)  # черный
)

filler.add_text(text)
filler.save("PNG")
```

---

## 📝 Параметры TextConfig

| Параметр | Тип | По умолчанию | Описание |
|----------|-----|--------------|---------|
| `text` | str | - | Текст для вставки (поддерживает `\n`) |
| `x` | int | - | X-координата (пиксели от левого края) |
| `y` | int | - | Y-координата (пиксели от верхнего края) |
| `font_name` | str | "arial.ttf" | Имя файла шрифта или путь |
| `font_size` | int | 12 | Размер шрифта в пунктах |
| `style` | TextStyle | PRINTED | `PRINTED`, `HANDWRITING`, `CURSIVE` |
| `color` | Tuple[R,G,B] | (0,0,0) | RGB цвет (0-255) |
| `opacity` | int | 255 | Прозрачность (0=прозрачный, 255=полный) |
| `rotation` | int | 0 | Угол поворота в градусах |
| `weight` | FontWeight | NORMAL | `NORMAL`, `BOLD`, `LIGHT` |
| `line_spacing` | int | 5 | Расстояние между строками (пиксели) |

---

## 🎨 Примеры использования

### Пример 1: Простое заполнение паспорта

```python
filler = BlankFiller(BlankConfig("passport_blank.png", "passport_filled.png"))
filler.load_blank()

# ФИО
filler.add_text(TextConfig(
    text="ИВАНОВ Иван Иванович",
    x=120, y=85, font_size=16,
    style=TextStyle.PRINTED,
    color=(0, 0, 0)
))

# Дата рождения
filler.add_text(TextConfig(
    text="30.01.1990",
    x=120, y=130, font_size=12,
    style=TextStyle.PRINTED
))

# Подпись (рукописная)
filler.add_text(TextConfig(
    text="И. И. Иванов",
    x=150, y=300, font_size=18,
    style=TextStyle.HANDWRITING,
    color=(40, 40, 100),
    opacity=200,
    rotation=-5
))

filler.save()
```

### Пример 2: Автоматическое определение цвета

```python
blank_config = BlankConfig(
    input_path="form.png",
    output_path="filled_form.png",
    auto_detect_color=True,  # автоматически определяет цвет
    sample_point=(50, 50)    # откуда брать образец цвета
)

filler = BlankFiller(blank_config)
filler.load_blank()

text_config = TextConfig(
    text="Прямоугольник",
    x=100, y=100
)

# Цвет будет автоматически определен из точки (50, 50)
text_config = filler.add_auto_color(text_config)
filler.add_text(text_config)
filler.save()
```

### Пример 3: Многострочный текст с сохранением интервалов

```python
address_text = """ул. Ленина, д. 5
кв. 42, Москва
Почтовый индекс: 101000"""

filler.add_text(TextConfig(
    text=address_text,
    x=100, y=150,
    font_size=11,
    line_spacing=15,  # интервал между строками
    style=TextStyle.PRINTED
))
```

### Пример 4: Работа с PDF (если установлена поддержка)

```python
from blank_filler import PDFBlankFiller

pdf_config = BlankConfig(
    input_path="form.pdf",
    output_path="filled_form.pdf"
)

pdf_filler = PDFBlankFiller(pdf_config)

texts = [
    TextConfig(text="Иван Петров", x=100, y=100),
    TextConfig(text="30.01.1990", x=100, y=150)
]

pdf_filler.add_text_to_pdf(texts)
```

---

## 📐 Определение координат

Чтобы найти правильные X, Y для текста:

### Способ 1: Python PIL
```python
from PIL import Image
import matplotlib.pyplot as plt

img = Image.open('blank.png')
plt.figure(figsize=(12, 8))
plt.imshow(img)
plt.grid(True, alpha=0.3)
plt.xlabel('X (pixels)')
plt.ylabel('Y (pixels)')
plt.title('Blank coordinates - Click to see coordinates')
plt.show()
```

### Способ 2: Через GIMP/Photoshop
1. Открыть бланк в GIMP
2. Hover над нужной точкой
3. Смотреть координаты в нижней левой части окна

### Способ 3: ImageMagick
```bash
identify -verbose blank.png | grep Geometry
```

---

## 🎯 Стили текста

### Печатный текст (PRINTED)
```python
TextConfig(
    text="Отпечатано",
    style=TextStyle.PRINTED,
    font_name="arial.ttf",
    font_size=12
)
```

### Рукописный текст (HANDWRITING)
```python
TextConfig(
    text="Подпись",
    style=TextStyle.HANDWRITING,
    font_name="cursive.ttf",
    font_size=16,
    opacity=200,  # слегка прозрачный
    blur_handwriting=0.3  # добавить небольшое размытие
)
```

### Курсив (CURSIVE)
```python
TextConfig(
    text="Примечание",
    style=TextStyle.CURSIVE,
    font_name="georgia.ttf",
    rotation=-5  # небольшой наклон
)
```

---

## 🎨 Цвета и прозрачность

### RGB Цвета (стандартные)
```python
(0, 0, 0)        # черный
(255, 255, 255)  # белый
(255, 0, 0)      # красный
(0, 255, 0)      # зеленый
(0, 0, 255)      # синий
(128, 128, 128)  # серый
```

### Прозрачность (Opacity)
```python
opacity=255      # полностью непрозрачный
opacity=200      # 78% видимости
opacity=128      # 50% видимости (полутрансп.)
opacity=0        # полностью прозрачный (невидим)
```

---

## 📊 JSON Конфигурация - Полный формат

```json
{
  "blank": {
    "input_path": "path/to/blank.png",
    "output_path": "path/to/output.png",
    "blur_handwriting": 0.3,
    "auto_detect_color": true,
    "sample_point": [50, 50]
  },
  "texts": [
    {
      "text": "Текст для вставки",
      "x": 100,
      "y": 100,
      "font_name": "arial.ttf",
      "font_size": 12,
      "style": "printed",
      "color": [0, 0, 0],
      "opacity": 255,
      "rotation": 0,
      "weight": "normal"
    }
  ]
}
```

---

## 🔧 Поддерживаемые шрифты

| Шрифт | Файл | Примечание |
|-------|------|-----------|
| Arial | arial.ttf | Стандартный без засечек |
| Georgia | georgia.ttf | С засечками |
| Courier | courier.ttf | Моноширинный |
| Cursive | cursive.ttf | Рукописный стиль |

**Добавить свой шрифт:**
1. Скопировать `.ttf` файл в папку проекта
2. Использовать полный путь или имя в конфиге

---

## ⚙️ Продвинутые техники

### Использование локальных шрифтов
```python
TextConfig(
    text="Текст",
    font_name="/path/to/custom_font.ttf"  # полный путь
)
```

### Заполнение из CSV
```python
import csv
from blank_filler import BlankFiller, TextConfig

filler = BlankFiller(BlankConfig("blank.png", "filled.png"))
filler.load_blank()

with open('data.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        text = TextConfig(
            text=row['name'],
            x=int(row['x']),
            y=int(row['y']),
            font_size=int(row['font_size'])
        )
        filler.add_text(text)

filler.save()
```

### Batch-обработка (заполнение 100+ бланков)
```python
from pathlib import Path
from blank_filler import BlankFiller, BlankConfig, TextConfig

blank_dir = Path("blanks/")
output_dir = Path("filled/")
output_dir.mkdir(exist_ok=True)

for blank_file in blank_dir.glob("*.png"):
    print(f"Processing {blank_file.name}...")
    
    config = BlankConfig(
        input_path=str(blank_file),
        output_path=str(output_dir / f"filled_{blank_file.name}")
    )
    
    filler = BlankFiller(config)
    filler.load_blank()
    
    # Ваша логика заполнения...
    filler.add_text(TextConfig(text="Sample", x=100, y=100))
    filler.save()
```

---

## 🐛 Решение проблем

### Текст не совпадает по цвету
```python
# Используйте auto_detect_color
blank_config.auto_detect_color = True
blank_config.sample_point = (100, 100)  # точка с нужным цветом
```

### Текст размыт или пиксельный
```python
# Увеличьте размер шрифта
TextConfig(font_size=16)  # вместо 12

# Используйте лучший шрифт
TextConfig(font_name="georgia.ttf")
```

### Рукописный текст выглядит искусственно
```python
# Увеличьте размытие
blur_handwriting=0.5  # вместо 0.3

# Добавьте ротацию
rotation=-3  # небольшой наклон
```

### Шрифт не найден
Скрипт автоматически ищет в системных папках. Если не найден:
```python
# Используйте полный путь
TextConfig(font_name="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
```

---

## 📈 Производительность

- **Кеширование шрифтов**: один шрифт загружается один раз
- **RGBA-слои**: эффективно работает с прозрачностью
- **Batch-обработка**: 100 бланков за ~2-5 секунд

---

## 📄 Лицензия

MIT License - используй свободно в своих проектах

---

## 👨‍💻 Примеры для специальных случаев

### Паспорт РФ
```json
{
  "blank": {"input_path": "passport.png", "output_path": "filled_passport.png"},
  "texts": [
    {"text": "ИВАНОВ", "x": 280, "y": 285, "font_size": 16, "style": "printed"},
    {"text": "Иван", "x": 280, "y": 328, "font_size": 14, "style": "printed"},
    {"text": "Иванович", "x": 280, "y": 365, "font_size": 14, "style": "printed"}
  ]
}
```

### Анкета
```json
{
  "blank": {"input_path": "form.png", "output_path": "filled_form.png"},
  "texts": [
    {"text": "Иван Иванович Иванов", "x": 100, "y": 80, "font_size": 12},
    {"text": "30.01.1990", "x": 100, "y": 120, "font_size": 12},
    {"text": "✓", "x": 110, "y": 180, "font_size": 16}
  ]
}
```

---

Создано для профессиональной работы с документами и формами! 🚀
