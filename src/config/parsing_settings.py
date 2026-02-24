from enum import Enum
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict



class OcrEngineType(str, Enum):
    TESSERACT = "tesseract"
    EASYOCR = "easyocr"

class ParsingSettings(BaseSettings):
    """Настройки парсинга и OCR"""
    ocr_engine: OcrEngineType = OcrEngineType.TESSERACT

    # Языки (важно: Tesseract использует 3 буквы 'rus', EasyOCR 2 буквы 'ru')
    tesseract_langs: List[str] = ["rus", "bel",]
    easyocr_langs: List[str] = ["ru", "be"]

    # Путь к binary Tesseract (если нужен)
    tesseract_cmd: str = "tesseract"

    # Масштабирование изображений
    images_scale: float = 2.0

    do_table_structure: bool = True
    generate_page_images: bool = False

    model_config = SettingsConfigDict(env_prefix="DOC_PARSE_")
