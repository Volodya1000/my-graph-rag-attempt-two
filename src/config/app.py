from pydantic import Field
from pydantic_settings import SettingsConfigDict

from src.config.base import BaseAppSettings
from src.config.neo4j import Neo4jSettings


class AppSettings(BaseAppSettings):
    """
    Корневой класс настроек.
    Агрегирует все подсистемы.

    Пример .env файла (только секреты):
        NEO4J_PASSWORD=my_secret_password

    Всё остальное — дефолты или env-переменные.
    """

    model_config = SettingsConfigDict(env_prefix="APP_")

    debug: bool = False
    log_level: str = "INFO"

    # Подсистемы — создаются автоматически
    # из своих env-переменных
    neo4j: Neo4jSettings = Field(default_factory=Neo4jSettings)
