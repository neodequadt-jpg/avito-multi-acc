# ⚡ Blank Filler с UV - Старт за 2 минуты

---

## 📋 Требования

- ✅ Python 3.8+
- ✅ UV установлен (`curl -LsSf https://astral.sh/uv/install.sh | sh`)

---

## 🚀 Установка (30 секунд)

### Шаг 1️⃣: Скопировать файлы в папку

```
my_project/
├── blank_filler.py          ← скопировать
├── examples.py              ← скопировать
├── utils.py                 ← скопировать
├── pyproject.toml           ← скопировать
├── config_example.json      ← скопировать
└── samples/
    └── blank_form.png       ← ваш сканированный бланк
```

### Шаг 2️⃣: Инициализировать окружение

```bash
cd my_project
uv sync
```

**Готово!** ✅ Окружение создано

---

## ✨ Запуск (30 секунд)

### Способ 1: С uvrun (без активации)

```bash
# Создать конфиг (или используйте config_example.json)
cat > config.json << 'EOF'
{
  "blank": {
    "input_path": "samples/blank_form.png",
    "output_path": "output/filled.png",
    "auto_detect_color": true
  },
  "texts": [
    {"text": "Иван Петров", "x": 100, "y": 50, "font_size": 14}
  ]
}
EOF

# Запустить
uv run python blank_filler.py config.json
```

**Результат в `output/filled.png`** ✓

### Способ 2: После активации (более быстро)

```bash
# Активировать окружение
source .venv/bin/activate  # Linux/macOS
# или
.\.venv\Scripts\activate.ps1  # Windows PowerShell

# Теперь можете запускать без uv run
python blank_filler.py config.json
python examples.py
python utils.py

# Выход из окружения
deactivate
```

---

## 📚 Примеры (выбрать один)

```bash
# Запустить интерактивные примеры
uv run python examples.py
```

Выберите:
1. Простая анкета
2. Паспорт РФ
3. Batch из CSV
4. JSON конфиг
...и другие

---

## 🔧 Утилиты

```bash
# Определить координаты (с сеткой)
uv run python utils.py
# Выбрать пункт 2

# Проверить конфиг
uv run python utils.py
# Выбрать пункт 3

# Анализировать изображение
uv run python utils.py
# Выбрать пункт 1
```

---

## 📦 Управление зависимостями

```bash
# Обновить все (очень редко нужно)
uv sync --upgrade

# Если что-то сломалось - пересоздать
rm -rf .venv uv.lock
uv sync
```

---

## 🎯 Типичный workflow

```bash
# 1. Первый раз
cd my_project
uv sync

# 2. Разработка
source .venv/bin/activate
python blank_filler.py config.json

# 3. Батч
python examples.py  # выбрать пример 3

# 4. Выход
deactivate
```

---

## ✅ Проверка

```bash
# Проверить что всё работает
uv run python -c "from blank_filler import BlankFiller; print('✓ OK')"
```

---

## 🐛 Если что-то не работает

```bash
# Пересоздать окружение
rm -rf .venv uv.lock
uv sync

# Проверить версию Python
uv run python --version

# Проверить установленные пакеты
uv run python -m pip list
```

---

## 📁 Структура после setup

```
my_project/
├── .venv/              ← создана автоматически
├── uv.lock             ← создан автоматически
├── blank_filler.py
├── examples.py
├── utils.py
├── pyproject.toml
├── config.json         ← ваш конфиг
├── config_example.json
├── samples/
│   └── blank_form.png
└── output/             ← результаты
    └── filled.png
```

---

## 🎓 Дальше

- **Требуется помощь?** → Читайте `README.md`
- **Хотите больше примеров?** → Запустите `examples.py`
- **Нужны инструменты?** → Запустите `utils.py`
- **Вопросы по UV?** → Смотрите `UV_GUIDE.md`

---

## 💡 Самое важное

```bash
# Установка (один раз)
uv sync

# Запуск (каждый раз)
uv run python blank_filler.py config.json

# Или после активации
source .venv/bin/activate
python blank_filler.py config.json
```

---

## ⚡ Профессиональные tips

1. **Используйте `auto_detect_color: true`** - цвет подберется автоматически
2. **Сохраняйте конфиги** - для повторного использования
3. **Тестируйте на одном документе** перед batch'ем
4. **Активируйте окружение** для частых запусков

---

**Готово! Можешь начинать заполнять формы 🚀**

Вопросы? Запусти `uv run python utils.py` для диагностики.
