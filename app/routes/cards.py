"""Endpoints for browsing the tarot card library."""

from fastapi import APIRouter, HTTPException, Query

from app.schemas.card import Card
from app.services.tarot_service import get_all_cards, get_card_by_id, search_cards

router = APIRouter(prefix="/api/v1/cards", tags=["cards"])


@router.get("", response_model=list[Card], summary="Get all tarot cards")
def list_cards() -> list[Card]:
    """Return all Major Arcana cards."""
    return get_all_cards()


@router.get("/search", response_model=list[Card], summary="Search tarot cards")
def find_cards(
    q: str = Query(..., min_length=1, description="Card name to search for"),
) -> list[Card]:
    """Find cards whose names contain the query, ignoring letter case."""
    return search_cards(q)


@router.get("/{id}", response_model=Card, summary="Get a tarot card")
def read_card(id: int) -> Card:
    """Return one card by its ID."""
    card = get_card_by_id(id)
    if card is None:
        raise HTTPException(status_code=404, detail="Tarot card not found")
    return card
