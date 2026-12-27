"""Application configuration loaded from environment variables."""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent


class Settings:
    # LLM
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY", "")
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3")
    DEFAULT_LLM_PROVIDER: str = os.getenv("DEFAULT_LLM_PROVIDER", "ollama")

    # Voice
    STT_PROVIDER: str = os.getenv("STT_PROVIDER", "whisper")
    TTS_PROVIDER: str = os.getenv("TTS_PROVIDER", "edge")
    WAKE_WORD_ENABLED: bool = os.getenv("WAKE_WORD_ENABLED", "true").lower() == "true"
    WAKE_WORD: str = os.getenv("WAKE_WORD", "hey neron")

    # Vision
    SCREENSHOT_ENABLED: bool = os.getenv("SCREENSHOT_ENABLED", "true").lower() == "true"
    OCR_ENABLED: bool = os.getenv("OCR_ENABLED", "true").lower() == "true"

    # Memory
    MEMORY_PROVIDER: str = os.getenv("MEMORY_PROVIDER", "sqlite")
    VECTOR_STORE_PATH: str = os.getenv("VECTOR_STORE_PATH", str(BASE_DIR / "database" / "chroma"))
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

    # Plugin
    PLUGINS_ENABLED: bool = os.getenv("PLUGINS_ENABLED", "true").lower() == "true"
    PLUGIN_DIR: str = os.getenv("PLUGIN_DIR", str(BASE_DIR / "plugins"))

    # API
    BACKEND_HOST: str = os.getenv("BACKEND_HOST", "0.0.0.0")
    BACKEND_PORT: int = int(os.getenv("BACKEND_PORT", "8000"))
    CORS_ORIGINS: list[str] = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", str(BASE_DIR / "logs" / "neron.log"))


settings = Settings()

