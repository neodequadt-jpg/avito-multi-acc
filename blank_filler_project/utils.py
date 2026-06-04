#!/usr/bin/env python3
"""
Вспомогательные утилиты для blank_filler
Utilities: coordinate detection, format conversion, validation, etc.
"""

import json
from pathlib import Path
from typing import Tuple, List, Dict, Optional
from PIL import Image, ImageDraw, ImageFont, ImageOps
import logging

logger = logging.getLogger(__name__)


# ============================================================================
# COORDINATE DETECTOR (для определения координат вручную)
# ============================================================================
class CoordinateDetector:
    """Интерактивное определение координат кликом"""
    
    def __init__(self, image_path: str):
        self.image_path = image_path
        self.image = None
        self.coordinates: List[Tuple[int, int, str]] = []
        
    def load_image(self) -> bool:
        """Загрузить изображение"""
        try:
            self.image = Image.open(self.image_path)
            print(f"Загружено: {self.image_path}")
            print(f"Размер: {self.image.size}")
            return True
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            return False
    
    def generate_marked_image(self, output_path: str, grid_step: int = 50):
        """Создать изображение с сеткой для помощи в определении координат"""
        if not self.image:
            print("Изображение не загружено")
            return
        
        marked = self.image.copy()
        draw = ImageDraw.Draw(marked)
        
        width, height = marked.size
        
        # Рисуем сетку
        for x in range(0, width, grid_step):
            draw.line([(x, 0), (x, height)], fill=(200, 200, 200), width=1)
            if x % (grid_step * 5) == 0:
                draw.text((x + 5, 5), str(x), fill=(100, 100, 100))
        
        for y in range(0, height, grid_step):
            draw.line([(0, y), (width, y)], fill=(200, 200, 200), width=1)
            if y % (grid_step * 5) == 0:
                draw.text((5, y + 5), str(y), fill=(100, 100, 100))
        
        marked.save(output_path)
        print(f"✓ Сохранено: {output_path}")
        print(f"Используйте эту сетку для определения координат X и Y")
    
    def manual_input(self) -> Dict[str, Tuple[int, int]]:
        """Ручной ввод координат"""
        coordinates = {}
        
        print("\nВведите координаты для полей (введите 'stop' для завершения)")
        print("Формат: поле_название x y\n")
        
        while True:
            try:
                input_str = input("Координаты: ").strip()
                
                if input_str.lower() == 'stop':
                    break
                
                parts = input_str.split()
                if len(parts) < 3:
                    print("Формат: имя_поля x y")
                    continue
                
                field_name = parts[0]
                x = int(parts[1])
                y = int(parts[2])
                
                coordinates[field_name] = (x, y)
                print(f"✓ Добавлено: {field_name} -> ({x}, {y})")
            
            except ValueError:
                print("✗ Ошибка ввода (используйте числа для X и Y)")
        
        return coordinates


# ============================================================================
# CONFIG GENERATOR (для автоматического создания конфигов)
# ============================================================================
class ConfigGenerator:
    """Генерация JSON конфигов"""
    
    @staticmethod
    def generate_from_coordinates(
        blank_path: str,
        output_path: str,
        coordinates: Dict[str, Tuple[int, int, str]],
        auto_detect_color: bool = True
    ) -> bool:
        """
        Создать конфиг из координат
        coordinates: {'field_name': (x, y, 'text')}
        """
        try:
            config = {
                "blank": {
                    "input_path": blank_path,
                    "output_path": output_path,
                    "blur_handwriting": 0.3,
                    "auto_detect_color": auto_detect_color,
                    "sample_point": [50, 50]
                },
                "texts": []
            }
            
            for field_name, (x, y, text) in coordinates.items():
                config["texts"].append({
                    "text": text,
                    "x": x,
                    "y": y,
                    "font_name": "arial.ttf",
                    "font_size": 12,
                    "style": "printed",
                    "color": [0, 0, 0],
                    "opacity": 255
                })
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            
            print(f"✓ Конфиг создан: {output_path}")
            return True
        
        except Exception as e:
            print(f"✗ Ошибка: {e}")
            return False


# ============================================================================
# IMAGE ANALYZER (анализ свойств изображения)
# ============================================================================
class ImageAnalyzer:
    """Анализ изображения и его свойств"""
    
    @staticmethod
    def analyze(image_path: str) -> Dict:
        """Полный анализ изображения"""
        try:
            img = Image.open(image_path)
            
            # Базовая информация
            info = {
                "filename": Path(image_path).name,
                "size": img.size,
                "width": img.width,
                "height": img.height,
                "mode": img.mode,
                "format": img.format,
                "dpi": img.info.get('dpi', 'unknown'),
            }
            
            # Анализ цветов
            if img.mode in ('RGB', 'RGBA'):
                pixels = list(img.convert('RGB').getdata())
                
                avg_r = sum(p[0] for p in pixels) // len(pixels)
                avg_g = sum(p[1] for p in pixels) // len(pixels)
                avg_b = sum(p[2] for p in pixels) // len(pixels)
                
                info["average_color"] = (avg_r, avg_g, avg_b)
                
                # Яркость
                gray = ImageOps.grayscale(img)
                brightness = sum(gray.getdata()) / (img.width * img.height * 255)
                info["brightness"] = f"{brightness:.1%}"
            
            return info
        
        except Exception as e:
            print(f"✗ Ошибка анализа: {e}")
            return {}
    
    @staticmethod
    def print_analysis(image_path: str):
        """Вывести анализ в консоль"""
        analysis = ImageAnalyzer.analyze(image_path)
        
        if not analysis:
            return
        
        print(f"\n📊 Анализ изображения: {analysis['filename']}")
        print("=" * 50)
        print(f"  Размер: {analysis['size']} пиксели")
        print(f"  Ширина: {analysis['width']} px")
        print(f"  Высота: {analysis['height']} px")
        print(f"  Формат: {analysis['mode']} ({analysis['format']})")
        
        if 'dpi' in analysis and analysis['dpi'] != 'unknown':
            print(f"  DPI: {analysis['dpi']}")
        
        if 'average_color' in analysis:
            rgb = analysis['average_color']
            print(f"  Средний цвет: RGB({rgb[0]}, {rgb[1]}, {rgb[2]})")
        
        if 'brightness' in analysis:
            print(f"  Яркость: {analysis['brightness']}")
        
        print("=" * 50)
        print()


# ============================================================================
# BATCH CONVERTER (конвертация форматов)
# ============================================================================
class BatchConverter:
    """Пакетная конвертация форматов"""
    
    @staticmethod
    def convert_format(
        input_dir: str,
        output_dir: str,
        input_format: str = "png",
        output_format: str = "jpg",
        quality: int = 95
    ) -> int:
        """
        Конвертировать все файлы в папке
        """
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        converted = 0
        
        pattern = f"*.{input_format.lower()}"
        for file in input_path.glob(pattern):
            try:
                img = Image.open(file)
                
                # Конвертировать режим для JPG
                if output_format.upper() == "JPG":
                    img = img.convert('RGB')
                
                output_file = output_path / f"{file.stem}.{output_format.lower()}"
                
                if output_format.upper() == "JPG":
                    img.save(output_file, quality=quality)
                else:
                    img.save(output_file)
                
                print(f"✓ {file.name} -> {output_file.name}")
                converted += 1
            
            except Exception as e:
                print(f"✗ {file.name}: {e}")
        
        return converted
    
    @staticmethod
    def resize_batch(
        input_dir: str,
        output_dir: str,
        width: int = 1000,
        height: Optional[int] = None,
        maintain_aspect: bool = True
    ) -> int:
        """Изменить размер всех изображений в папке"""
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        resized = 0
        
        for file in input_path.glob("*.png") + tuple(input_path.glob("*.jpg")):
            try:
                img = Image.open(file)
                
                if maintain_aspect and height is None:
                    img.thumbnail((width, width), Image.Resampling.LANCZOS)
                else:
                    height = height or width
                    img = img.resize((width, height), Image.Resampling.LANCZOS)
                
                output_file = output_path / file.name
                img.save(output_file)
                
                print(f"✓ {file.name} -> {img.size}")
                resized += 1
            
            except Exception as e:
                print(f"✗ {file.name}: {e}")
        
        return resized


# ============================================================================
# CONFIG VALIDATOR (проверка конфигов)
# ============================================================================
class ConfigValidator:
    """Проверка корректности конфигов"""
    
    @staticmethod
    def validate(config_path: str) -> Tuple[bool, List[str]]:
        """Проверить конфиг на ошибки"""
        errors = []
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
        except json.JSONDecodeError as e:
            return False, [f"JSON ошибка: {e}"]
        except Exception as e:
            return False, [f"Ошибка чтения: {e}"]
        
        # Проверяем структуру
        if 'blank' not in config:
            errors.append("Отсутствует поле 'blank'")
        else:
            blank = config['blank']
            
            if 'input_path' not in blank:
                errors.append("blank.input_path отсутствует")
            elif not Path(blank['input_path']).exists():
                errors.append(f"Файл не найден: {blank['input_path']}")
            
            if 'output_path' not in blank:
                errors.append("blank.output_path отсутствует")
        
        if 'texts' not in config:
            errors.append("Отсутствует поле 'texts'")
        else:
            texts = config['texts']
            
            if not isinstance(texts, list):
                errors.append("'texts' должен быть списком")
            else:
                for idx, text in enumerate(texts):
                    if 'text' not in text:
                        errors.append(f"texts[{idx}] отсутствует 'text'")
                    if 'x' not in text:
                        errors.append(f"texts[{idx}] отсутствует 'x'")
                    if 'y' not in text:
                        errors.append(f"texts[{idx}] отсутствует 'y'")
                    
                    # Проверяем типы
                    if isinstance(text.get('x'), (list, dict)):
                        errors.append(f"texts[{idx}].x должен быть числом")
                    if isinstance(text.get('y'), (list, dict)):
                        errors.append(f"texts[{idx}].y должен быть числом")
        
        return len(errors) == 0, errors
    
    @staticmethod
    def print_validation(config_path: str):
        """Вывести результаты проверки"""
        is_valid, errors = ConfigValidator.validate(config_path)
        
        print(f"\n✓ Проверка конфига: {Path(config_path).name}")
        print("=" * 50)
        
        if is_valid:
            print("✓ Конфиг корректен!")
        else:
            print(f"✗ Найдено ошибок: {len(errors)}\n")
            for error in errors:
                print(f"  • {error}")
        
        print("=" * 50)
        print()


# ============================================================================
# FONT TESTER (для проверки шрифтов)
# ============================================================================
class FontTester:
    """Тестирование шрифтов на изображении"""
    
    @staticmethod
    def create_font_preview(
        blank_path: str,
        font_name: str,
        output_path: str,
        sizes: List[int] = [10, 12, 14, 16, 18, 20]
    ) -> bool:
        """Создать превью шрифта на бланке"""
        try:
            from blank_filler import FontManager
            
            img = Image.open(blank_path)
            if img.mode != 'RGBA':
                img = img.convert('RGBA')
            
            draw = ImageDraw.Draw(img)
            fm = FontManager()
            
            y_pos = 50
            for size in sizes:
                font = fm.get_font(font_name, size)
                text = f"{font_name} - размер {size}"
                
                draw.text((50, y_pos), text, fill=(0, 0, 0, 255), font=font)
                y_pos += size + 20
            
            img.save(output_path)
            print(f"✓ Превью создан: {output_path}")
            return True
        
        except Exception as e:
            print(f"✗ Ошибка: {e}")
            return False


# ============================================================================
# MAIN CLI
# ============================================================================
def main():
    """Интерактивное меню утилит"""
    
    print("\n" + "=" * 60)
    print("BLANK FILLER - Вспомогательные утилиты")
    print("=" * 60)
    print()
    
    print("Доступные утилиты:")
    print("  1. Анализ изображения")
    print("  2. Определение координат (с сеткой)")
    print("  3. Проверка конфига")
    print("  4. Конвертация формата (batch)")
    print("  5. Изменение размера (batch)")
    print("  6. Превью шрифта")
    print("  0. Выход")
    print()
    
    choice = input("Выберите опцию: ").strip()
    
    if choice == "1":
        image_path = input("Путь к изображению: ").strip()
        ImageAnalyzer.print_analysis(image_path)
    
    elif choice == "2":
        image_path = input("Путь к бланку: ").strip()
        detector = CoordinateDetector(image_path)
        
        if detector.load_image():
            grid_step = int(input("Шаг сетки (пиксели, по умолчанию 50): ") or "50")
            marked_path = f"{Path(image_path).stem}_marked.png"
            detector.generate_marked_image(marked_path, grid_step)
    
    elif choice == "3":
        config_path = input("Путь к конфигу: ").strip()
        ConfigValidator.print_validation(config_path)
    
    elif choice == "4":
        input_dir = input("Папка с исходными файлами: ").strip()
        output_dir = input("Папка с результатом: ").strip()
        input_fmt = input("Исходный формат (png): ") or "png"
        output_fmt = input("Результирующий формат (jpg): ") or "jpg"
        
        count = BatchConverter.convert_format(input_dir, output_dir, input_fmt, output_fmt)
        print(f"\n✓ Конвертировано: {count} файлов\n")
    
    elif choice == "5":
        input_dir = input("Папка с исходными файлами: ").strip()
        output_dir = input("Папка с результатом: ").strip()
        width = int(input("Ширина (px, по умолчанию 1000): ") or "1000")
        
        count = BatchConverter.resize_batch(input_dir, output_dir, width)
        print(f"\n✓ Изменено: {count} файлов\n")
    
    elif choice == "6":
        blank_path = input("Путь к бланку: ").strip()
        font_name = input("Имя шрифта (arial.ttf): ").strip() or "arial.ttf"
        output_path = input("Путь результата: ").strip()
        
        FontTester.create_font_preview(blank_path, font_name, output_path)
    
    elif choice == "0":
        print("До свидания!")
    
    else:
        print("✗ Неверный выбор")


if __name__ == "__main__":
    main()
