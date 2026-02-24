from pydantic_settings import SettingsConfigDict
from pydantic import SecretStr

from src.config.base import BaseAppSettings


class Neo4jSettings(BaseAppSettings):
    """
    Настройки Neo4j.

    Секреты (из .env):
        NEO4J_PASSWORD=your_password

    Не секреты (дефолты в коде, переопределяются через env):
        NEO4J_URI=bolt://localhost:7687
        NEO4J_USER=neo4j
        NEO4J_DATABASE=neo4j
    """

    model_config = SettingsConfigDict(env_prefix="NEO4J_")

    uri: str = "bolt://localhost:7687"
    user: str = "neo4j"
    password: SecretStr  # СЕКРЕТ — обязателен в .env, нет дефолта
    database: str = "neo4j"

    # Пул соединений
    max_connection_pool_size: int = 50
    connection_acquisition_timeout: float = 60.0