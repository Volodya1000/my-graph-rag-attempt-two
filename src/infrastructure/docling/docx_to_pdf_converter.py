import logging
import time
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Optional

logger = logging.getLogger(__name__)

class DocxToPdfConverter:
    def __init__(self, libreoffice_path: str = "libreoffice"):
        self.libreoffice_path = libreoffice_path

    def convert_to_pdf(self, docx_path: Path, output_dir: Optional[Path] = None) -> Path:
        """
        Конвертирует DOCX в PDF с ожиданием создания файла.
        """
        if not docx_path.exists() or docx_path.suffix.lower() != '.docx':
            raise ValueError(f"Файл не найден или неверный формат: {docx_path}")

        # Если output_dir не указан — сохраняем рядом с исходным файлом
        if output_dir is None:
            output_dir = docx_path.parent

        output_dir.mkdir(parents=True, exist_ok=True)
        pdf_filename = docx_path.with_suffix('.pdf').name
        final_pdf_path = output_dir / pdf_filename

        # Временная директория только для промежуточного результата
        with TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            temp_pdf = temp_path / pdf_filename

            logger.info(f"Конвертируем: {docx_path} → {temp_pdf}")

            try:
                result = subprocess.run(
                    [
                        self.libreoffice_path,
                        '--headless',
                        '--convert-to', 'pdf:writer_pdf_Export',
                        '--outdir', str(temp_path),
                        str(docx_path)
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                    timeout=60          # ← защита от зависания
                )
                logger.debug(f"LibreOffice stdout:\n{result.stdout}")
                logger.debug(f"LibreOffice stderr:\n{result.stderr}")

            except subprocess.TimeoutExpired:
                raise RuntimeError("LibreOffice превысил время ожидания (60 сек)")
            except subprocess.CalledProcessError as e:
                logger.error(f"LibreOffice ошибка:\nstdout: {e.stdout}\nstderr: {e.stderr}")
                raise RuntimeError(f"Конвертация провалилась:\n{e}")

            # Ждём реального появления файла (критически важно!)
            max_wait = 12.0
            waited = 0.0
            while waited < max_wait:
                if temp_pdf.exists() and temp_pdf.stat().st_size > 2048:  # минимум 2 КБ
                    logger.info(f"PDF успешно создан за {waited:.1f} сек: {temp_pdf}")
                    break
                time.sleep(0.3)
                waited += 0.3
            else:
                if temp_pdf.exists():
                    logger.warning(f"PDF появился, но слишком маленький ({temp_pdf.stat().st_size} байт)")
                raise FileNotFoundError(
                    f"PDF не создан за {max_wait} секунд!\n"
                    f"Проверьте:\n  • LibreOffice установлен?\n  • Права на запись в {temp_dir}\n"
                    f"  • Запустите вручную: libreoffice --headless --convert-to pdf '{docx_path}'"
                )

            # Перемещаем в постоянное место
            if final_pdf_path.exists():
                final_pdf_path.unlink()  # удаляем старый, если был

            temp_pdf.rename(final_pdf_path)
            logger.info(f"Готовый PDF: {final_pdf_path}")

            return final_pdf_path