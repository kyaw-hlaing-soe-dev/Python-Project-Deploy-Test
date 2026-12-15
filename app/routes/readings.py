"""Endpoints for generating tarot readings."""

from typing import Literal

from fastapi import APIRouter

from app.schemas.reading import (
    CategoryReading,
    DailyReading,
    RandomReading,
    ThreeCardReading,
)
from app.services.tarot_service import (
    get_category_reading,
    get_daily_reading,
    get_random_reading,
    get_three_card_reading,
)

router = APIRouter(prefix="/api/v1/readings", tags=["readings"])

ReadingCategory = Literal["love", "career", "general"]


@router.get("/random", response_model=RandomReading, summary="Get a random reading")
def random_reading() -> RandomReading:
    """Draw one random card and provide its general interpretation."""
    return get_random_reading()


@router.get("/daily", response_model=DailyReading, summary="Get the daily reading")
def daily_reading() -> DailyReading:
    """Get the reading shared by all users for the current UTC date."""
    return get_daily_reading()


@router.get(
    "/three-card",
    response_model=ThreeCardReading,
    summary="Get a three-card reading",
)
def three_card_reading() -> ThreeCardReading:
    """Draw unique cards for past, present, and future."""
    return get_three_card_reading()


@router.get(
    "/category/{category}",
    response_model=CategoryReading,
    summary="Get a category reading",
)
def category_reading(category: ReadingCategory) -> CategoryReading:
    """Draw a card interpreted for love, career, or general reflection."""
    return get_category_reading(category)
