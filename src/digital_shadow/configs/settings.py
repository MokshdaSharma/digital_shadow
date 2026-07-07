"""
Digital Shadow Engine
Global Configuration

Centralized configuration loader.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT_DIR / "data"
MODELS_DIR = ROOT_DIR / "models"
LOG_DIR = ROOT_DIR / "logs"
CACHE_DIR = ROOT_DIR / "cache"

for directory in (
    DATA_DIR,
    MODELS_DIR,
    LOG_DIR,
    CACHE_DIR,
):
    directory.mkdir(parents=True, exist_ok=True)


@dataclass(slots=True)
class AppConfig:
    app_name: str = "Digital Shadow Engine"
    version: str = "0.1.0"

    debug: bool = os.getenv("DEBUG", "False").lower() == "true"

    host: str = os.getenv("HOST", "127.0.0.1")
    port: int = int(os.getenv("PORT", "8000"))

    fps: int = 60

    window_width: int = 1280
    window_height: int = 720

    database_url: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///digital_shadow.db",
    )

    vector_db_path: str = str(ROOT_DIR / "vector_db")

    model_path: str = str(MODELS_DIR)

    cache_path: str = str(CACHE_DIR)

    log_path: str = str(LOG_DIR)


config = AppConfig()