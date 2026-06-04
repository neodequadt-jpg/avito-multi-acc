#!/usr/bin/env python3
"""
Professional Blank Form Filler
Вставка текста в сканированные бланки с сохранением всех параметров
Supports: PNG, JPG, PDF
"""

import os
import sys
from pathlib import Path
from typing import Tuple, List, Dict, Optional, Union
from dataclasses import dataclass
from enum import Enum
import json

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import logging

# Optional: PDF support
try:
    from PyPDF2 import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas as rl_canvas
    from reportlab.lib.pagesizes import letter, A4
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False
    print("[WARNING] PDF support disabled. Install: pip install PyPDF2 reportlab")


# ============================================================================
# LOGGING SETUP
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ============================================================================
# ENUMS & DATA CLASSES
# ============================================================================
class TextStyle(Enum):
    """Стили текста"""
    PRINTED = "printed"      # Печатный
    HANDWRITING = "handwriting"  # Рукописный
    CURSIVE = "cursive"      # Курсив


class FontWeight(Enum):
    """Жирность шрифта"""
    NORMAL = "normal"
    BOLD = "bold"
    LIGHT = "light"


@dataclass
class TextConfig:
    """Конфиг для вставки текста"""
    text: str
    x: int
    y: int
    font_name: str = "arial.ttf"
    font_size: int = 12
    style: TextStyle = TextStyle.PRINTED
    color: Tuple[int, int, int] = (0, 0, 0)  # RGB
    opacity: int = 255  # 0-255 (RGBA alpha)
    rotation: int = 0  # градусы
    weight: FontWeight = FontWeight.NORMAL
    line_spacing: int = 5  # для многострочного текста
    

@dataclass
class BlankConfig:
    """Конфиг для бланка"""
    input_path: str
    output_path: str
    blur_handwriting: float = 0.3  # размытие для рукописи (0.0-1.0)
    auto_detect_color: bool = True  # авто-определение цвета из бланка
    sample_point: Tuple[int, int] = (50, 50)  # точка для определения цвета


# ============================================================================
# FONT MANAGER
# ============================================================================
class FontManager:
    """Управление шрифтами"""
    
    FONT_PATHS = {
        "arial.ttf": [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "C:\\Windows\\Fonts\\arial.ttf",
            "/System/Library/Fonts/Arial.ttf",
        ],
        "georgia.ttf": [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
            "C:\\Windows\\Fonts\\georgia.ttf",
        ],
        "courier.ttf": [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "C:\\Windows\\Fonts\\cour.ttf",
        ],
        "cursive.ttf": [
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
        ],
    }
    
    def __init__(self):
        self._cache = {}
        
    def get_font(self, font_name: str, size: int, weight: FontWeight = FontWeight.NORMAL) -> ImageFont.FreeTypeFont:
        """Получить шрифт с кешированием"""
        cache_key = (font_name, size, weight.value)
        
        if cache_key in self._cache:
            return self._cache[cache_key]
        
        font_path = self._find_font(font_name, weight)
        if not font_path:
            logger.warning(f"Font {font_name} not found, using fallback")
            font = ImageFont.load_default()
        else:
            try:
                font = ImageFont.truetype(font_path, size=size)
            except Exception as e:
                logger.error(f"Error loading font {font_path}: {e}")
                font = ImageFont.load_default()
        
        self._cache[cache_key] = font
        return font
    
    def _find_font(self, font_name: str, weight: FontWeight = FontWeight.NORMAL) -> Optional[str]:
        """Найти путь к шрифту в системе"""
        candidates = self.FONT_PATHS.get(font_name, [])
        
        for path in candidates:
            if os.path.exists(path):
                return path
        
        # Fallback: поиск в системных папках
        system_paths = [
            "/usr/share/fonts/truetype/",
            "C:\\Windows\\Fonts\\",
            "/System/Library/Fonts/",
            "/Library/Fonts/",
        ]
        
        for system_path in system_paths:
            if os.path.exists(system_path):
                for file in os.listdir(system_path):
                    if font_name.lower() in file.lower():
                        return os.path.join(system_path, file)
        
        return None


# ============================================================================
# COLOR ANALYZER
# ============================================================================
class ColorAnalyzer:
    """Анализ цветов из изображения"""
    
    @staticmethod
    def get_dominant_color(image: Image.Image, sample_point: Tuple[int, int] = (50, 50)) -> Tuple[int, int, int]:
        """Получить доминирующий цвет из точки на изображении"""
        try:
            pixel = image.getpixel(sample_point)
            if isinstance(pixel, tuple):
                return pixel[:3]  # RGB
            return (pixel, pixel, pixel)
        except Exception as e:
            logger.warning(f"Error detecting color: {e}, using default black")
            return (0, 0, 0)
    
    @staticmethod
    def get_average_brightness(image: Image.Image) -> float:
        """Получить среднюю яркость изображения (0.0-1.0)"""
        gray = ImageOps.grayscale(image)
        pixels = list(gray.getdata())
        avg = sum(pixels) / len(pixels) if pixels else 128
        return avg / 255.0


# ============================================================================
# BLANK FILLER
# ============================================================================
class BlankFiller:
    """Основной класс для заполнения бланков"""
    
    def __init__(self, blank_config: BlankConfig):
        self.config = blank_config
        self.font_manager = FontManager()
        self.image = None
        self.original_image = None
        
    def load_blank(self) -> bool:
        """Загрузить изображение бланка"""
        try:
            self.image = Image.open(self.config.input_path)
            self.original_image = self.image.copy()
            
            # Конвертировать в RGBA для работы с прозрачностью
            if self.image.mode != 'RGBA':
                self.image = self.image.convert('RGBA')
            
            logger.info(f"Loaded blank: {self.config.input_path} ({self.image.size})")
            return True
        except Exception as e:
            logger.error(f"Error loading blank: {e}")
            return False
    
    def add_text(self, text_config: TextConfig) -> None:
        """Добавить текст в бланк"""
        if self.image is None:
            logger.error("No image loaded. Call load_blank() first")
            return
        
        logger.info(f"Adding text: '{text_config.text}' at ({text_config.x}, {text_config.y})")
        
        # Получить шрифт
        font = self.font_manager.get_font(
            text_config.font_name,
            text_config.font_size,
            text_config.weight
        )
        
        # Создать слой для текста
        text_layer = Image.new('RGBA', self.image.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(text_layer)
        
        # Подготовить цвет с прозрачностью
        color = (
            text_config.color[0],
            text_config.color[1],
            text_config.color[2],
            text_config.opacity
        )
        
        # Обработать многострочный текст
        lines = text_config.text.split('\n')
        current_y = text_config.y
        
        for line in lines:
            # Применить стиль текста
            if text_config.style == TextStyle.HANDWRITING:
                self._add_handwriting_text(
                    draw, line, text_config.x, current_y,
                    font, color, text_config.blur_handwriting
                )
            else:
                draw.text(
                    (text_config.x, current_y),
                    line,
                    fill=color,
                    font=font,
                    anchor="lt"
                )
            
            # Получить высоту строки для следующей строки
            bbox = draw.textbbox((0, 0), line, font=font)
            line_height = bbox[3] - bbox[1] + text_config.line_spacing
            current_y += line_height
        
        # Применить ротацию если нужна
        if text_config.rotation != 0:
            text_layer = text_layer.rotate(text_config.rotation, expand=False)
        
        # Накладить на основное изображение
        self.image = Image.alpha_composite(self.image, text_layer)
    
    def _add_handwriting_text(self, draw: ImageDraw.ImageDraw, text: str,
                             x: int, y: int, font: ImageFont.FreeTypeFont,
                             color: Tuple[int, int, int, int],
                             blur_amount: float = 0.3) -> None:
        """Добавить рукописный текст с эффектом натуральности"""
        import random
        
        # Добавить небольшой шум в позицию для эффекта рукописи
        for i, char in enumerate(text):
            char_x = x + i * font.size * 0.6 + random.randint(-1, 2)
            char_y = y + random.randint(-1, 1)
            char_rotation = random.randint(-5, 5)
            
            # Создать временный слой для символа
            char_layer = Image.new('RGBA', (font.size * 2, font.size * 2), (0, 0, 0, 0))
            char_draw = ImageDraw.Draw(char_layer)
            
            char_draw.text(
                (font.size // 2, font.size // 4),
                char,
                fill=color,
                font=font
            )
            
            # Применить легкое размытие для натуральности
            if blur_amount > 0:
                char_layer = char_layer.filter(
                    ImageFilter.GaussianBlur(radius=blur_amount)
                )
            
            # Ротировать символ
            if char_rotation != 0:
                char_layer = char_layer.rotate(char_rotation, expand=False)
            
            # Вставить в основной слой (на месте)
            # Это упрощение - реальная вставка сложнее
            draw.text((char_x, char_y), char, fill=color, font=font)
    
    def add_auto_color(self, text_config: TextConfig) -> TextConfig:
        """Автоматически определить цвет из бланка"""
        if not self.config.auto_detect_color or self.original_image is None:
            return text_config
        
        detected_color = ColorAnalyzer.get_dominant_color(
            self.original_image,
            self.config.sample_point
        )
        text_config.color = detected_color
        logger.info(f"Auto-detected color: {detected_color}")
        return text_config
    
    def save(self, output_format: str = "PNG") -> bool:
        """Сохранить результат"""
        if self.image is None:
            logger.error("No image to save")
            return False
        
        try:
            # Конвертировать обратно в RGB если нужно
            if output_format.upper() in ["JPG", "JPEG"]:
                self.image = self.image.convert('RGB')
            
            self.image.save(self.config.output_path, format=output_format.upper())
            logger.info(f"Saved to: {self.config.output_path}")
            return True
        except Exception as e:
            logger.error(f"Error saving: {e}")
            return False


# ============================================================================
# PDF HANDLER (если доступна поддержка)
# ============================================================================
if PDF_SUPPORT:
    class PDFBlankFiller:
        """Заполнение PDF-бланков"""
        
        def __init__(self, blank_config: BlankConfig):
            self.config = blank_config
            self.font_manager = FontManager()
        
        def add_text_to_pdf(self, text_configs: List[TextConfig]) -> bool:
            """Добавить текст в PDF"""
            try:
                # Читаем исходный PDF
                reader = PdfReader(self.config.input_path)
                writer = PdfWriter()
                
                # Создаем overlay с текстом
                overlay_path = "/tmp/overlay_temp.pdf"
                self._create_text_overlay(text_configs, overlay_path)
                
                # Накладываем на каждую страницу
                overlay_reader = PdfReader(overlay_path)
                
                for page_num, page in enumerate(reader.pages):
                    if page_num < len(overlay_reader.pages):
                        page.merge_page(overlay_reader.pages[page_num])
                    writer.add_page(page)
                
                # Сохраняем результат
                with open(self.config.output_path, 'wb') as f:
                    writer.write(f)
                
                logger.info(f"PDF saved: {self.config.output_path}")
                return True
            except Exception as e:
                logger.error(f"Error processing PDF: {e}")
                return False
        
        def _create_text_overlay(self, text_configs: List[TextConfig], output_path: str) -> None:
            """Создать PDF-слой с текстом"""
            c = rl_canvas.Canvas(output_path, pagesize=A4)
            c.setFillColor(0, 0, 0)  # black
            
            for text_config in text_configs:
                # Простое добавление текста
                # Для production нужно адаптировать шрифты
                c.drawString(text_config.x, text_config.y, text_config.text)
            
            c.save()


# ============================================================================
# CONFIGURATION LOADER
# ============================================================================
class ConfigLoader:
    """Загрузка конфигурации из JSON"""
    
    @staticmethod
    def load_from_json(config_path: str) -> Tuple[BlankConfig, List[TextConfig]]:
        """Загрузить конфигурацию из JSON-файла"""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Парсим BlankConfig
            blank_config = BlankConfig(
                input_path=data['blank']['input_path'],
                output_path=data['blank']['output_path'],
                blur_handwriting=data['blank'].get('blur_handwriting', 0.3),
                auto_detect_color=data['blank'].get('auto_detect_color', True),
            )
            
            # Парсим TextConfigs
            text_configs = []
            for text_data in data.get('texts', []):
                text_config = TextConfig(
                    text=text_data['text'],
                    x=text_data['x'],
                    y=text_data['y'],
                    font_name=text_data.get('font_name', 'arial.ttf'),
                    font_size=text_data.get('font_size', 12),
                    style=TextStyle(text_data.get('style', 'printed')),
                    color=tuple(text_data.get('color', [0, 0, 0])),
                    opacity=text_data.get('opacity', 255),
                    rotation=text_data.get('rotation', 0),
                )
                text_configs.append(text_config)
            
            logger.info(f"Loaded config from {config_path}")
            return blank_config, text_configs
        except Exception as e:
            logger.error(f"Error loading config: {e}")
            raise


# ============================================================================
# EXAMPLE USAGE & MAIN
# ============================================================================
def create_example_config():
    """Создать пример конфиг-файла"""
    example = {
        "blank": {
            "input_path": "blank_form.png",
            "output_path": "filled_form.png",
            "blur_handwriting": 0.3,
            "auto_detect_color": True,
            "sample_point": [50, 50]
        },
        "texts": [
            {
                "text": "Иван Петров",
                "x": 100,
                "y": 50,
                "font_name": "arial.ttf",
                "font_size": 14,
                "style": "printed",
                "color": [0, 0, 0],
                "opacity": 255,
                "rotation": 0
            },
            {
                "text": "30.01.1990",
                "x": 100,
                "y": 100,
                "font_name": "arial.ttf",
                "font_size": 12,
                "style": "printed",
                "color": [0, 0, 0],
                "opacity": 255
            },
            {
                "text": "Подпись",
                "x": 300,
                "y": 200,
                "font_name": "cursive.ttf",
                "font_size": 16,
                "style": "handwriting",
                "color": [0, 0, 100],
                "opacity": 200,
                "rotation": -5
            }
        ]
    }
    
    with open("config_example.json", "w", encoding="utf-8") as f:
        json.dump(example, f, indent=2, ensure_ascii=False)
    
    logger.info("Created example config: config_example.json")


def main():
    """Пример использования"""
    
    # Вариант 1: Использование JSON конфига
    if len(sys.argv) > 1:
        config_path = sys.argv[1]
        try:
            blank_config, text_configs = ConfigLoader.load_from_json(config_path)
            
            filler = BlankFiller(blank_config)
            if filler.load_blank():
                for text_config in text_configs:
                    # Авто-определение цвета если нужно
                    if blank_config.auto_detect_color:
                        text_config = filler.add_auto_color(text_config)
                    filler.add_text(text_config)
                
                filler.save()
        except Exception as e:
            logger.error(f"Error: {e}")
    
    # Вариант 2: Прямой код (для тестирования)
    else:
        logger.info("Usage: python blank_filler.py config.json")
        logger.info("Creating example config...")
        create_example_config()


if __name__ == "__main__":
    main()
