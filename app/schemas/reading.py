"""Pydantic schemas for tarot reading responses."""

from typing import Literal, Optional

from pydantic import BaseModel

Orientation = Literal["upright", "reversed"]
ReadingCategory = Literal["love", "career", "general"]


class ReadingCard(BaseModel):
    """A tarot card as presented within a reading."""

    id: int
    name: str
    orientation: Orientation
    meaning: str
    keywords: list[str]
    position: Optional[Literal["past", "present", "future"]] = None


class RandomReading(BaseModel):
    """A one-card random reading."""

    reading_type: Literal["random"]
    card: ReadingCard


class DailyReading(BaseModel):
    """A reading consistent for a given UTC date."""

    reading_type: Literal["daily"]
    date: str
    card: ReadingCard


class ThreeCardReading(BaseModel):
    """A past, present, and future reading."""

    reading_type: Literal["three-card"]
    cards: list[ReadingCard]


class CategoryReading(BaseModel):
    """A one-card reading for a selected category."""

    reading_type: Literal["category"]
    category: ReadingCategory
    card: ReadingCard
