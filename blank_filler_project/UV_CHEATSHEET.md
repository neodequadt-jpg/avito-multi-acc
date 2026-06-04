# ⚡ UV Шпаргалка для Blank Filler

Быстрый справочник UV команд

---

## 📦 Первый раз (инициализация)

```bash
# Скопировать файлы проекта
# - blank_filler.py
# - examples.py
# - utils.py
# - pyproject.toml (из outputs)
# - config_example.json

# Инициализировать окружение
uv sync
```

**Результат:**
- ✅ Создана папка `.venv/`
- ✅ Установлены зависимости
- ✅ Создан файл `uv.lock`

---

## 🚀 Запуск скриптов

```bash
# Запустить основной скрипт
uv run python blank_filler.py config.json

# Запустить примеры
uv run python examples.py

# Запустить утилиты
uv run python utils.py

# Запустить Python интерпретатор
uv run python

# После активации окружения - запускать без uv run
source .venv/bin/activate
python blank_filler.py config.json
```

---

## 📥 Управление зависимостями

```bash
# Синхронизировать (установить все)
uv sync

# Синхронизировать с опциональными (PDF)
uv sync --extra pdf

# Синхронизировать с dev зависимостями
uv sync --extra dev

# Все вместе
uv sync --extra pdf --extra dev

# Пересоздать окружение
uv sync --reinstall

# Обновить все зависимости
uv sync --upgrade

# Обновить конкретный пакет
uv add --upgrade Pillow
```

---

## ➕ Добавление пакетов

```bash
# Добавить новый пакет
uv add numpy

# Добавить с версией
uv add "numpy>=1.24.0"

# Добавить в dev зависимости
uv add --dev pytest

# Обновить версию
uv add --upgrade Pillow
```

---

## ➖ Удаление пакетов

```bash
# Удалить пакет
uv remove numpy

# Удалить dev пакет
uv remove --dev pytest
```

---

## 📋 Просмотр информации

```bash
# Список установленных пакетов
uv pip list

# Информация о пакете
uv pip show Pillow

# Версии Python в окружении
uv python list

# Версия uv
uv --version
```

---

## 🔒 Lock файл

```bash
# Обновить lock (после изменения pyproject.toml)
uv sync

# Посмотреть lock файл
cat uv.lock

# Пересоздать lock
uv lock --refresh
```

---

## 🧪 Разработка и тестирование

```bash
# Установить dev зависимости
uv sync --extra dev

# Запустить тесты
uv run pytest

# Форматировать код (black)
uv run black blank_filler.py

# Проверка типов (mypy)
uv run mypy blank_filler.py

# Lint (pylint)
uv run pylint blank_filler.py
```

---

## 🔄 Окружение

```bash
# Активировать окружение (Linux/macOS)
source .venv/bin/activate

# Активировать окружение (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Активировать окружение (Windows CMD)
.venv\Scripts\activate.bat

# Деактивировать окружение
deactivate

# Проверить активное окружение
which python  # Linux/macOS
where python  # Windows

# Удалить окружение (если нужно)
rm -rf .venv  # Linux/macOS
rmdir /s .venv  # Windows
uv sync  # пересоздать
```

---

## 🎯 Рабочие сценарии

### Сценарий 1: Использование готового проекта

```bash
cd blank_filler_project
uv sync
uv run python blank_filler.py config.json
```

### Сценарий 2: Разработка

```bash
uv sync --extra dev
source .venv/bin/activate
python blank_filler.py config.json
black blank_filler.py
pytest
```

### Сценарий 3: Batch-обработка

```bash
uv sync
uv run python examples.py
# Выбрать пример 3 (batch из CSV)
```

### Сценарий 4: Использование утилит

```bash
uv sync
uv run python utils.py
# Выбрать нужную утилиту (определение координат и т.д.)
```

### Сценарий 5: Обновление зависимостей

```bash
uv sync --upgrade
git add uv.lock
git commit -m "Update dependencies"
```

---

## 🆘 Частые проблемы

### UV не найден
```bash
# Переустановить uv
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Конфликт версий зависимостей
```bash
# Обновить все зависимости
uv sync --upgrade

# Или пересоздать с нуля
rm -rf .venv uv.lock
uv sync
```

### Окружение не активируется
```bash
# Переиздать окружение
uv sync --reinstall

# Активировать вручную
source .venv/bin/activate  # Linux/macOS
```

### Пакет не устанавливается
```bash
# Проверить pyproject.toml синтаксис
cat pyproject.toml

# Синхронизировать заново
uv sync

# Если не помогает - удалить и создать
rm uv.lock
uv sync
```

---

## 📊 UV vs другие

| Команда | pip | uv |
|---------|-----|-----|
| Создать venv | `python -m venv` | (встроено) |
| Установить | `pip install -r` | `uv sync` |
| Добавить | Ручное | `uv add pkg` |
| Скорость | 30с | 2-3с |
| Lock файл | Нет | `uv.lock` |

---

## 🔗 Полезные ссылки

- Документация UV: https://docs.astral.sh/uv/
- PyPI (пакеты): https://pypi.org/
- PEP 517/518 (pyproject.toml): https://www.python.org/dev/peps/pep-0517/

---

## ✅ Checklist

- [ ] UV установлен (`uv --version`)
- [ ] pyproject.toml скопирован в проект
- [ ] Выполнен `uv sync`
- [ ] Создана папка `.venv/`
- [ ] Создан `uv.lock`
- [ ] Скрипты работают (`uv run python ...`)
- [ ] Окружение активируется (source .venv/bin/activate)

---

## 💡 Pro Tips

1. **Всегда коммитьте uv.lock** - для воспроизводимости
2. **Используйте `uv add`** вместо ручного редактирования pyproject.toml
3. **Активируйте окружение** для более быстрого запуска (без `uv run`)
4. **Обновляйте регулярно** - `uv sync --upgrade`
5. **Указывайте версии** - `Pillow>=9.0.0`

---

**UV = скорость + простота + надежность 🚀**
