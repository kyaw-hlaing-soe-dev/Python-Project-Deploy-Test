"""FastAPI application entry point."""

import logging

from fastapi import FastAPI

from app.config import settings
from app.routes import cards, readings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "A lightweight tarot card library and reading API. "
        "Readings are for entertainment and personal reflection, "
        "not factual predictions."
    ),
)

app.include_router(cards.router)
app.include_router(readings.router)


@app.get("/", tags=["application"], summary="Application information")
def application_info() -> dict[str, str]:
    """Return basic application metadata."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
        "description": "Tarot readings for entertainment and personal reflection.",
    }


@app.get("/health", tags=["application"], summary="Health check")
def health_check() -> dict[str, str]:
    """Return a lightweight health status for monitoring."""
    logger.info("Health check requested")
    return {"status": "healthy", "service": "mystic-tarot-api"}
