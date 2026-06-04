#!/usr/bin/env python3
"""
Blank Filler Pro - Extended Edition
Автоматическое распознавание полей на шаблоне и заполнение из файла
"""

import json
import csv
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
import logging

from PIL import Image, ImageDraw, ImageFont

# Optional: OCR support
try:
    import pytesseract
    from PIL import ImageOps
    OCR_SUPPORT = True
except ImportError:
    OCR_SUPPORT = False
    print("[WARNING] OCR support disabled. Install: pip install pytesseract")
    print("         Also install Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")

# Import from original blank_filler
try:
    from blank_filler import (
        BlankFiller, BlankConfig, TextConfig, TextStyle,
        FontManager, ColorAnalyzer
    )
except ImportError:
    print("Error: blank_filler.py not found in same directory")


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ============================================================================
# FIELD DETECTION & MAPPING
# ============================================================================

@dataclass
class FieldInfo:
    """Информация об обнаруженном поле"""
    label: str
    x: int
    y: int
    confidence: float = 1.0
    text_content: str = ""


class TemplateFieldDetector:
    """Распознавание и определение полей на шаблоне"""
    
    def __init__(self, template_path: str):
        self.template_path = template_path
        self.image = None
        self.fields: List[FieldInfo] = []
        
    def load_template(self) -> bool:
        """Загрузить шаблон"""
        try:
            self.image = Image.open(self.template_path)
            logger.info(f"Loaded template: {self.template_path}")
            return True
        except Exception as e:
            logger.error(f"Error loading template: {e}")
            return False
    
    def detect_fields_by_ocr(self) -> List[FieldInfo]:
        """Распознать поля на шаблоне методом OCR"""
        if not OCR_SUPPORT:
            logger.error("OCR not available. Install pytesseract and tesseract-ocr")
            return []
        
        if not self.image:
            logger.error("Template not loaded")
            return []
        
        try:
            logger.info("Detecting fields using OCR...")
            
            # Получить текст с координатами (требует pytesseract-dev)
            data = pytesseract.image_to_data(self.image, output_type=pytesseract.Output.DICT)
            
            fields = []
            
            for i, text in enumerate(data['text']):
                if text.strip():  # Если текст не пустой
                    confidence = float(data['conf'][i]) / 100.0
                    
                    # Фильтруем по уверенности
                    if confidence > 0.5:
                        field = FieldInfo(
                            label=text.strip(),
                            x=data['left'][i],
                            y=data['top'][i],
                            confidence=confidence,
                            text_content=text.strip()
                        )
                        fields.append(field)
                        logger.info(f"  Found: '{text.strip()}' at ({field.x}, {field.y}) [conf: {confidence:.0%}]")
            
            self.fields = fields
            return fields
        
        except Exception as e:
            logger.error(f"OCR error: {e}")
            return []
    
    def detect_fields_by_pattern(self, patterns: Dict[str, str]) -> List[FieldInfo]:
        """
        Распознать поля по шаблону слов/ключевым словам
        patterns: {'Год Рождения': 'birth_year', 'ФИО': 'full_name'}
        """
        if not OCR_SUPPORT:
            logger.error("Pattern detection requires OCR")
            return []
        
        try:
            logger.info("Detecting fields by pattern...")
            
            data = pytesseract.image_to_data(self.image, output_type=pytesseract.Output.DICT)
            
            fields = []
            detected_patterns = set()
            
            for i, text in enumerate(data['text']):
                text_lower = text.lower().strip()
                
                for pattern, field_name in patterns.items():
                    pattern_lower = pattern.lower()
                    
                    # Простой поиск по вхождению
                    if pattern_lower in text_lower and field_name not in detected_patterns:
                        confidence = float(data['conf'][i]) / 100.0
                        
                        field = FieldInfo(
                            label=field_name,
                            x=data['left'][i] + data['width'][i] + 10,  # Правее текста
                            y=data['top'][i],
                            confidence=confidence,
                            text_content=text.strip()
                        )
                        fields.append(field)
                        detected_patterns.add(field_name)
                        
                        logger.info(f"  Matched '{pattern}' -> field '{field_name}' at ({field.x}, {field.y})")
            
            self.fields = fields
            return fields
        
        except Exception as e:
            logger.error(f"Pattern detection error: {e}")
            return []
    
    def save_fields_config(self, output_path: str) -> bool:
        """Сохранить обнаруженные поля в JSON конфиг"""
        try:
            config = {
                "template": str(self.template_path),
                "fields": [
                    {
                        "name": field.label,
                        "x": field.x,
                        "y": field.y,
                        "confidence": field.confidence,
                        "original_text": field.text_content
                    }
                    for field in self.fields
                ]
            }
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Fields config saved: {output_path}")
            return True
        except Exception as e:
            logger.error(f"Error saving config: {e}")
            return False


# ============================================================================
# DATA LOADER (CSV, JSON, и т.д.)
# ============================================================================

class DataLoader:
    """Загрузка данных из различных источников"""
    
    @staticmethod
    def load_csv(csv_path: str) -> List[Dict[str, str]]:
        """Загрузить данные из CSV"""
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data = list(reader)
            logger.info(f"Loaded {len(data)} rows from CSV")
            return data
        except Exception as e:
            logger.error(f"Error loading CSV: {e}")
            return []
    
    @staticmethod
    def load_json(json_path: str) -> List[Dict]:
        """Загрузить данные из JSON"""
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Если это словарь - преобразовать в список
            if isinstance(data, dict):
                data = [data]
            
            logger.info(f"Loaded {len(data)} records from JSON")
            return data
        except Exception as e:
            logger.error(f"Error loading JSON: {e}")
            return []
    
    @staticmethod
    def load_data(path: str) -> List[Dict]:
        """Автоматически определить формат и загрузить"""
        path = Path(path)
        
        if path.suffix.lower() == '.csv':
            return DataLoader.load_csv(path)
        elif path.suffix.lower() == '.json':
            return DataLoader.load_json(path)
        else:
            logger.error(f"Unsupported format: {path.suffix}")
            return []


# ============================================================================
# AUTOMATIC FILLER
# ============================================================================

class AutomaticBlankFiller:
    """Автоматическое заполнение бланков на основе обнаруженных полей"""
    
    def __init__(self, template_path: str, output_dir: str = "output"):
        self.template_path = template_path
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.detector = TemplateFieldDetector(template_path)
        self.fields: List[FieldInfo] = []
        self.font_manager = FontManager()
    
    def detect_fields(self, method: str = "ocr", patterns: Optional[Dict] = None) -> bool:
        """
        Обнаружить поля на шаблоне
        method: "ocr" или "pattern"
        """
        if not self.detector.load_template():
            return False
        
        if method == "pattern" and patterns:
            self.fields = self.detector.detect_fields_by_pattern(patterns)
        else:
            self.fields = self.detector.detect_fields_by_ocr()
        
        return len(self.fields) > 0
    
    def fill_from_data(self, data: Dict[str, str], output_file: str) -> bool:
        """
        Заполнить бланк данными из словаря
        
        data: {'birth_year': '1990', 'full_name': 'Иван Петров'}
        """
        try:
            config = BlankConfig(
                input_path=self.template_path,
                output_path=str(self.output_dir / output_file),
                auto_detect_color=True
            )
            
            filler = BlankFiller(config)
            if not filler.load_blank():
                return False
            
            filled_count = 0
            
            for field in self.fields:
                # Попытаться найти значение по имени поля или по оригинальному тексту
                value = data.get(field.label) or data.get(field.text_content)
                
                if value:
                    text_config = TextConfig(
                        text=str(value),
                        x=field.x,
                        y=field.y,
                        font_size=12,
                        style=TextStyle.PRINTED
                    )
                    
                    # Авто-определение цвета
                    text_config = filler.add_auto_color(text_config)
                    filler.add_text(text_config)
                    
                    filled_count += 1
                    logger.info(f"  Filled '{field.label}' with '{value}'")
            
            filler.save()
            logger.info(f"✓ Filled {filled_count}/{len(self.fields)} fields")
            return True
        
        except Exception as e:
            logger.error(f"Error filling form: {e}")
            return False
    
    def batch_fill(self, data_path: str, field_mapping: Optional[Dict[str, str]] = None) -> int:
        """
        Пакетное заполнение из CSV/JSON
        
        data_path: путь к CSV или JSON
        field_mapping: маппирование полей {'field_name': 'data_key'}
        """
        # Загрузить данные
        data_list = DataLoader.load_data(data_path)
        
        if not data_list:
            logger.error("No data loaded")
            return 0
        
        filled = 0
        
        for idx, record in enumerate(data_list, 1):
            # Применить маппирование если нужно
            if field_mapping:
                mapped_record = {}
                for field_name, data_key in field_mapping.items():
                    if data_key in record:
                        mapped_record[field_name] = record[data_key]
                record = mapped_record
            
            output_file = f"filled_{idx:03d}.png"
            
            if self.fill_from_data(record, output_file):
                filled += 1
                logger.info(f"[{idx}] ✓ {output_file}")
            else:
                logger.warning(f"[{idx}] ✗ Failed")
        
        logger.info(f"\n✓ Filled {filled}/{len(data_list)} documents")
        return filled


# ============================================================================
# EASY API - ПРОСТОЙ ИНТЕРФЕЙС
# ============================================================================

def auto_fill_from_csv(
    template_path: str,
    csv_path: str,
    output_dir: str = "output",
    field_mapping: Optional[Dict[str, str]] = None
) -> int:
    """
    Простая функция для заполнения из CSV
    
    Пример:
    --------
    mapping = {
        'birth_year': 'год',
        'full_name': 'фио'
    }
    auto_fill_from_csv('blank.png', 'data.csv', field_mapping=mapping)
    """
    filler = AutomaticBlankFiller(template_path, output_dir)
    
    # Автоматически определить поля через OCR
    if not filler.detect_fields():
        logger.error("Could not detect fields")
        return 0
    
    # Сохранить конфиг обнаруженных полей
    filler.detector.save_fields_config(f"{output_dir}/detected_fields.json")
    
    # Заполнить из CSV
    return filler.batch_fill(csv_path, field_mapping)


def auto_fill_from_json(
    template_path: str,
    json_path: str,
    output_dir: str = "output",
    field_mapping: Optional[Dict[str, str]] = None
) -> int:
    """
    Простая функция для заполнения из JSON
    """
    filler = AutomaticBlankFiller(template_path, output_dir)
    
    if not filler.detect_fields():
        logger.error("Could not detect fields")
        return 0
    
    filler.detector.save_fields_config(f"{output_dir}/detected_fields.json")
    return filler.batch_fill(json_path, field_mapping)


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

def main():
    """Пример использования"""
    
    print("\n" + "=" * 70)
    print("BLANK FILLER AUTO - Автоматическое заполнение бланков")
    print("=" * 70)
    print()
    
    # Пример 1: Обнаружить поля и сохранить конфиг
    print("[ПРИМЕР 1] Обнаружение полей и сохранение конфига\n")
    
    template = "samples/blank_form.png"
    output = "output"
    
    filler = AutomaticBlankFiller(template, output)
    
    if filler.detect_fields():
        filler.detector.save_fields_config(f"{output}/detected_fields.json")
        
        print("Обнаруженные поля:")
        for field in filler.fields:
            print(f"  • {field.label}: ({field.x}, {field.y}) [confidence: {field.confidence:.0%}]")
        
        print(f"\n✓ Конфиг сохранен: {output}/detected_fields.json\n")
    else:
        print("✗ Не удалось обнаружить поля (нужна Tesseract OCR)\n")
    
    # Пример 2: Заполнить один бланк
    print("[ПРИМЕР 2] Заполнение одного бланка\n")
    
    data = {
        'full_name': 'Иван Петров',
        'birth_year': '1990',
        'email': 'ivan@example.com'
    }
    
    if filler.fill_from_data(data, "single_filled.png"):
        print(f"✓ Сохранено: {output}/single_filled.png\n")
    
    # Пример 3: Batch-обработка из CSV
    print("[ПРИМЕР 3] Batch-обработка из CSV\n")
    
    csv_file = "people.csv"
    
    # Проверить существование файла
    if Path(csv_file).exists():
        mapping = {
            'full_name': 'name',
            'birth_year': 'year',
            'email': 'email'
        }
        
        count = filler.batch_fill(csv_file, mapping)
        print(f"✓ Обработано {count} документов\n")
    else:
        print(f"✗ Файл не найден: {csv_file}\n")
        print("Создайте CSV с колонками: name, year, email\n")


if __name__ == "__main__":
    main()
