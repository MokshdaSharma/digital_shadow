"""
Central logging configuration.
"""

from pathlib import Path
from loguru import logger

from digital_shadow.configs.settings import config


LOG_PATH = Path(config.log_path)
LOG_PATH.mkdir(parents=True, exist_ok=True)

logger.remove()

logger.add(
    LOG_PATH / "engine.log",
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    level="DEBUG",
    enqueue=True,
    backtrace=True,
    diagnose=True,
)

logger.add(
    lambda msg: print(msg, end=""),
    level="INFO",
)

__all__ = ["logger"]