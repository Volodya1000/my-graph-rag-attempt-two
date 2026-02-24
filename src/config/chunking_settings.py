from pydantic_settings import BaseSettings, SettingsConfigDict

class ChunkingSettings(BaseSettings):
    """Настройки нарезки текста (Chunking)"""
    tokenizer_model: str = "ai-forever/FRIDA"
    max_tokens: int = 1024
    merge_peers: bool = True

    model_config = SettingsConfigDict(env_prefix="DOC_CHUNK_")
