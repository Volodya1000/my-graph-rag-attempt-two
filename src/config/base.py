from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseAppSettings(BaseSettings):
    """
    Базовый класс настроек.

    Правило: из .env загружаются ТОЛЬКО секреты.
    Всё остальное — значения по умолчанию в коде.
    Если нужно переопределить не-секрет — через переменные окружения.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # игнорировать неизвестные переменные
        # НЕ используем env_prefix — у каждого класса свой prefix
    )