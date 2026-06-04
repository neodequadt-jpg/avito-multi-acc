# 🚀 Blank Filler + UV Package Manager

Руководство по использованию `uv` для управления окружением и зависимостями

---

## 📦 Что такое UV?

**UV** - это **быстрый**, современный пакетный менеджер для Python (альтернатива pip/venv/poetry)

**Преимущества:**
- ⚡ В 10-100 раз быстрее pip
- 🔒 Лучше управление зависимостями
- 📦 Встроенный venv (не нужно создавать отдельно)
- 🎯 Простой синтаксис
- 🔄 Автоматическое обновление lock файла

---

## 1️⃣ Установка UV

### На Linux/macOS
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### На Windows
```bash
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Проверка установки
```bash
uv --version
```

---

## 2️⃣ Структура проекта с UV

```
blank_filler_project/
├── pyproject.toml          ← КОНФИГ ПРОЕКТА (важно!)
├── uv.lock                 ← LOCK FILE (автогенерируется)
├── .venv/                  ← ВИРТУАЛЬНОЕ ОКРУЖЕНИЕ (автогенерируется)
│
├── blank_filler.py
├── examples.py
├── utils.py
├── config_example.json
│
├── samples/
│   └── blank_form.png
│
└── output/
    └── filled_form.png
```

---

## 3️⃣ Создание pyproject.toml

Создайте файл `pyproject.toml` в корне проекта:

```toml
[project]
name = "blank-filler"
version = "1.0.0"
description = "Профессиональный инструмент для заполнения сканированных бланков"
requires-python = ">=3.8"
authors = [
    {name = "Your Name", email = "your.email@example.com"}
]

# Основные зависимости
dependencies = [
    "Pillow>=9.0.0",
]

# Опциональные зависимости (для PDF)
[project.optional-dependencies]
pdf = [
    "PyPDF2>=3.0.0",
    "reportlab>=4.0.0",
]

# Development зависимости
dev = [
    "black>=22.0.0",
    "mypy>=0.990",
    "pytest>=7.0.0",
]

[tool.black]
line-length = 100
target-version = ['py38']

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = "test_*.py"
```

---

## 4️⃣ Инициализация проекта с UV

### Вариант A: Создание нового проекта
```bash
uv init blank_filler
cd blank_filler
```

### Вариант B: Инициализация существующего проекта
```bash
cd /path/to/blank_filler_project
uv sync
```

Команда `uv sync` создаст:
- ✅ `.venv/` (виртуальное окружение)
- ✅ `uv.lock` (lock file с зависимостями)

---

## 5️⃣ Основные команды UV

### Установка зависимостей
```bash
# Установить все из pyproject.toml
uv sync

# Установить с опциональными зависимостями (PDF)
uv sync --extra pdf

# Установить dev зависимости
uv sync --extra dev
```

### Добавление новой зависимости
```bash
# Добавить новый пакет
uv add pillow

# Добавить определенную версию
uv add "pillow>=10.0.0"

# Добавить в dev зависимости
uv add --dev black
```

### Удаление зависимости
```bash
uv remove pillow
```

### Обновление зависимостей
```bash
# Обновить все
uv sync --upgrade

# Обновить конкретный пакет
uv add --upgrade pillow
```

### Просмотр установленных пакетов
```bash
uv pip list
# или
uv pip freeze
```

---

## 6️⃣ Запуск скриптов с UV

### Запуск Python скрипта
```bash
# Активировать окружение и запустить
uv run python blank_filler.py config.json

# Или прямо (без активации)
uv run python blank_filler.py config.json

# Запустить примеры
uv run python examples.py

# Запустить утилиты
uv run python utils.py
```

### Запуск интерпретатора Python
```bash
uv run python

# Или просто (если в .venv активировано)
python
```

### Запуск произвольной команды
```bash
uv run <команда>

# Примеры:
uv run pytest
uv run black blank_filler.py
uv run mypy blank_filler.py
```

---

## 7️⃣ Активация/Деактивация окружения

### Linux/macOS
```bash
# Активировать
source .venv/bin/activate

# Деактивировать
deactivate
```

### Windows (PowerShell)
```bash
# Активировать
.\.venv\Scripts\Activate.ps1

# Деактивировать
deactivate
```

### Windows (CMD)
```bash
# Активировать
.venv\Scripts\activate.bat

# Деактивировать
deactivate
```

После активации вы можете запускать скрипты без `uv run`:
```bash
python blank_filler.py config.json
python examples.py
```

---

## 8️⃣ Пример: Полный workflow

### Шаг 1: Создать проект
```bash
mkdir blank_filler_project
cd blank_filler_project
uv init
```

### Шаг 2: Создать pyproject.toml
```bash
# Скопируйте содержимое из пункта 3 выше
cat > pyproject.toml << 'EOF'
[project]
name = "blank-filler"
version = "1.0.0"
description = "..."
requires-python = ">=3.8"
dependencies = ["Pillow>=9.0.0"]

[project.optional-dependencies]
pdf = ["PyPDF2>=3.0.0", "reportlab>=4.0.0"]
EOF
```

### Шаг 3: Добавить скрипты
```bash
# Скопируйте blank_filler.py, examples.py, utils.py
cp /path/to/blank_filler.py .
cp /path/to/examples.py .
cp /path/to/utils.py .
```

### Шаг 4: Синхронизировать зависимости
```bash
uv sync --extra pdf
```

### Шаг 5: Запустить
```bash
uv run python blank_filler.py config.json
# или
uv run python examples.py
```

---

## 9️⃣ UV скрипты (shortcuts)

Можно добавить скрипты в `pyproject.toml` для быстрого запуска:

```toml
[project.scripts]
blank-filler = "blank_filler:main"
examples = "examples:main"
utils = "utils:main"
```

Потом запускать просто:
```bash
uv run blank-filler config.json
uv run examples
uv run utils
```

---

## 🔟 Рекомендуемая структура

```
blank_filler_project/
├── pyproject.toml          ← Конфиг проекта (обязательно!)
├── uv.lock                 ← Генерируется автоматически
├── .gitignore              ← Исключить .venv, __pycache__
│
├── src/
│   └── blank_filler/
│       ├── __init__.py
│       ├── filler.py       ← Основной модуль
│       ├── utils.py        ← Утилиты
│       └── examples.py     ← Примеры
│
├── tests/
│   ├── __init__.py
│   ├── test_filler.py
│   └── test_utils.py
│
├── configs/
│   └── config_example.json
│
└── samples/
    └── blank_form.png
```

---

## 🔐 .gitignore

Добавьте в `.gitignore`:

```
# UV
.venv/
uv.lock

# Python
__pycache__/
*.py[cod]
*$py.class
*.egg-info/
dist/
build/

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Project
output/
*.log
```

---

## 📋 Полезные команды UV

```bash
# Создать новый проект
uv init my_project

# Синхронизировать зависимости
uv sync

# Добавить пакет
uv add package_name

# Удалить пакет
uv remove package_name

# Список установленных пакетов
uv pip list

# Показать дерево зависимостей
uv pip show package_name

# Запустить команду в venv
uv run command

# Обновить все зависимости
uv sync --upgrade

# Удалить .venv и пересоздать
uv sync --reinstall

# Проверить лок файл
uv pip compile pyproject.toml
```

---

## 🎯 Сравнение: pip vs uv

| Операция | pip | uv |
|----------|-----|-----|
| Создание venv | `python -m venv .venv` | Встроено |
| Установка | `pip install -r requirements.txt` | `uv sync` |
| Добавление пакета | Ручное редактирование | `uv add package` |
| Скорость | ~30 сек | ~2-3 сек |
| Lock файл | Нет | `uv.lock` |
| Управление версиями | Сложно | Встроено |

---

## ⚡ UV vs Poetry

| Функция | uv | poetry |
|---------|-----|---------|
| Скорость | ⚡⚡⚡⚡⚡ | ⚡⚡ |
| Простота | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Встроенный venv | ✅ | ❌ |
| Lock файл | ✅ | ✅ |
| Сборка пакетов | ✅ | ✅ |
| Кривая обучения | Низкая | Высокая |

---

## 🚨 Проблемы и решения

### Проблема: "uv not found"
```bash
# Переустановить uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Добавить в PATH (если нужно)
export PATH="$HOME/.cargo/bin:$PATH"
```

### Проблема: "Permission denied"
```bash
# Linux/macOS
chmod +x ~/.cargo/bin/uv

# Или переустановить
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Проблема: ".venv не активируется"
```bash
# Переиздать .venv
uv sync --reinstall

# Или активировать вручную
source .venv/bin/activate  # Linux/macOS
.\.venv\Scripts\activate.ps1  # Windows
```

### Проблема: Конфликт версий
```bash
# Показать конфликты
uv pip compile --emit-index-url pyproject.toml

# Обновить все
uv sync --upgrade
```

---

## 📊 Пример реального проекта

### pyproject.toml
```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "blank-filler"
version = "1.0.0"
description = "Professional blank form filler with text preservation"
readme = "README.md"
requires-python = ">=3.8"
authors = [
    {name = "Developer", email = "dev@example.com"}
]
keywords = ["forms", "documents", "pdf", "images"]

dependencies = [
    "Pillow>=9.0.0",
]

[project.optional-dependencies]
pdf = [
    "PyPDF2>=3.0.0",
    "reportlab>=4.0.0",
]
dev = [
    "black>=22.0.0",
    "mypy>=0.990",
    "pytest>=7.0.0",
    "pytest-cov>=3.0.0",
]

[project.scripts]
blank-filler = "blank_filler:main"

[tool.black]
line-length = 100
target-version = ["py38", "py39", "py310", "py311"]

[tool.mypy]
python_version = "3.8"
warn_return_any = true
warn_unused_configs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = "test_*.py"
addopts = "--cov=blank_filler --cov-report=html"
```

### Команды для работы
```bash
# Установка
uv sync --extra dev --extra pdf

# Разработка
uv run python examples.py
uv run black blank_filler.py
uv run mypy blank_filler.py
uv run pytest

# Использование
uv run python blank_filler.py config.json
```

---

## 🎓 Рекомендации

1. **Всегда используй pyproject.toml** - стандарт PEP 517/518
2. **Commit `uv.lock` в Git** - для воспроизводимости
3. **Используй `.venv` в `.gitignore`** - окружение не в репо
4. **Обновляй зависимости регулярно** - `uv sync --upgrade`
5. **Указывай минимальные версии** - `Pillow>=9.0.0`

---

## 🚀 Итого

### Для быстрого старта:
```bash
# 1. Создать pyproject.toml (из примера выше)
# 2. Синхронизировать
uv sync

# 3. Запустить
uv run python blank_filler.py config.json
```

### Для разработки:
```bash
# 1. Синхронизировать со всеми доп. зависимостями
uv sync --extra dev --extra pdf

# 2. Активировать окружение
source .venv/bin/activate

# 3. Разрабатывать
python blank_filler.py
black blank_filler.py
pytest
```

---

**UV - это будущее управления зависимостями в Python! 🚀**

Вопросы? Смотри официальную документацию: https://docs.astral.sh/uv/
