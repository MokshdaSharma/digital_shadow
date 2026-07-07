"""
Digital Shadow Engine
Application Entry Point

Starts the complete Digital Shadow Engine.
"""

from __future__ import annotations

import asyncio

from digital_shadow.app.bootstrap import Bootstrap
from digital_shadow.configs.logging import logger


async def main() -> None:
    """
    Entry point of the application.
    """

    logger.info("=" * 60)
    logger.info("Digital Shadow Engine")
    logger.info("=" * 60)

    bootstrap = Bootstrap()

    orchestrator = bootstrap.initialize()

    await orchestrator.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.warning("Application terminated by user.")