from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class EmbeddingSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="EMBED_")

    model_name: str = "ai-forever/FRIDA"
    normalize: bool = True
    # Для ROCm GPU используйте "cuda", если torch настроен, или "cpu"
    device: Optional[str] = "cpu"
    dimension: int = 1536  # Размерность вектора FRIDA