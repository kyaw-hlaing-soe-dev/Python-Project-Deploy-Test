"""Card-library access and tarot reading generation."""

import hashlib
import json
import logging
import random
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Literal, Optional

from app.schemas.card import Card
from app.schemas.reading import (
    CategoryReading,
    DailyReading,
    ReadingCard,
    RandomReading,
    ThreeCardReading,
)

logger = logging.getLogger(__name__)
CARDS_FILE = Path(__file__).resolve().parents[1] / "data" / "cards.json"
Orientation = Literal["upright", "reversed"]
ReadingCategory = Literal["love", "career", "general"]


@lru_cache(maxsize=1)
def get_all_cards() -> list[Card]:
    """Load and cache the card library from its JSON data file."""
    try:
        with CARDS_FILE.open(encoding="utf-8") as cards_file:
            card_data = json.load(cards_file)
        cards = [Card.model_validate(item) for item in card_data]
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        logger.exception("Unable to load tarot cards from %s", CARDS_FILE)
        raise
    return cards


def get_card_by_id(card_id: int) -> Optional[Card]:
    """Find a card by its numeric ID."""
    return next((card for card in get_all_cards() if card.id == card_id), None)


def search_cards(query: str) -> list[Card]:
    """Search card names without regard to letter case."""
    normalized_query = query.casefold()
    return [
        card for card in get_all_cards()
        if normalized_query in card.name.casefold()
    ]


def _draw_reading_card(card: Card, orientation: Orientation) -> ReadingCard:
    """Build the public card representation for a reading."""
    meaning = card.upright_meaning if orientation == "upright" else card.reversed_meaning
    return ReadingCard(
        id=card.id,
        name=card.name,
        orientation=orientation,
        meaning=meaning,
        keywords=card.keywords,
    )


def _random_orientation() -> Orientation:
    """Randomly choose an orientation."""
    return random.choice(("upright", "reversed"))


def get_random_reading() -> RandomReading:
    """Draw a random card with a random orientation."""
    card = random.choice(get_all_cards())
    return RandomReading(
        reading_type="random",
        card=_draw_reading_card(card, _random_orientation()),
    )


def get_daily_reading() -> DailyReading:
    """Return a deterministic card and orientation for today's UTC date."""
    today = datetime.now(timezone.utc).date()
    seed = int(hashlib.sha256(today.isoformat().encode("utf-8")).hexdigest(), 16)
    daily_random = random.Random(seed)
    card = daily_random.choice(get_all_cards())
    orientation: Orientation = daily_random.choice(("upright", "reversed"))
    return DailyReading(
        reading_type="daily",
        date=today.isoformat(),
        card=_draw_reading_card(card, orientation),
    )


def get_three_card_reading() -> ThreeCardReading:
    """Draw three different cards for past, present, and future."""
    cards = random.sample(get_all_cards(), k=3)
    positions = ("past", "present", "future")
    return ThreeCardReading(
        reading_type="three-card",
        cards=[
            _draw_reading_card(card, _random_orientation()).model_copy(
                update={"position": position}
            )
            for position, card in zip(positions, cards)
        ],
    )


def get_category_reading(category: ReadingCategory) -> CategoryReading:
    """Draw a card and select its interpretation for the requested category."""
    card = random.choice(get_all_cards())
    orientation = _random_orientation()
    if category == "love":
        meaning = card.love_meaning
    elif category == "career":
        meaning = card.career_meaning
    else:
        meaning = (
            card.upright_meaning
            if orientation == "upright"
            else card.reversed_meaning
        )
    return CategoryReading(
        reading_type="category",
        category=category,
        card=_draw_reading_card(card, orientation).model_copy(
            update={"meaning": meaning}
        ),
    )
