"""Pydantic schemas for tarot cards."""

from pydantic import BaseModel, ConfigDict


class Card(BaseModel):
    """A Major Arcana card and its interpretations."""

    model_config = ConfigDict(frozen=True)

    id: int
    name: str
    description: str
    upright_meaning: str
    reversed_meaning: str
    love_meaning: str
    career_meaning: str
    keywords: list[str]
