"""
Digital Shadow Engine
FastAPI Application Entry Point

Provides REST API routes for the Digital Shadow Engine.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from digital_shadow.configs.logging import logger
from digital_shadow.core.exceptions import DigitalShadowError


def create_app() -> FastAPI:
    """
    Factory function to create the FastAPI application.
    """
    app = FastAPI(
        title="Digital Shadow Engine API",
        description="REST API for the Digital Shadow AI platform.",
        version="0.1.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.exception_handler(DigitalShadowError)
    async def dse_exception_handler(
        request: Request,
        exc: DigitalShadowError,
    ) -> JSONResponse:
        logger.error(f"Engine Error: {exc}")
        return JSONResponse(
            status_code=400,
            content={"detail": str(exc)},
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        logger.exception("Unhandled Server Error")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal Server Error"},
        )

    @app.get("/health")
    async def health_check() -> dict[str, str]:
        """
        Basic health check endpoint.
        """
        return {"status": "ok", "service": "digital_shadow_engine"}

    from digital_shadow.dashboard.api.routes import router as dashboard_router
    app.include_router(dashboard_router)

    return app


app = create_app()
