# Mystic Tarot API

A lightweight REST API for exploring the 22 Major Arcana tarot cards and
generating random, daily, three-card, and category-based readings. Readings are
intended for entertainment and personal reflection, not factual predictions.

## Features

- Browse all Major Arcana cards, search by name, and retrieve a card by ID.
- Generate random, daily, past-present-future, love, career, and general
  readings.
- Keep daily readings consistent for the same UTC calendar date.
- Document the API with Swagger UI.
- Store the card library in a JSON file.

## Project structure

```text
app/
├── __init__.py
├── main.py
├── config.py
├── routes/
│   ├── __init__.py
│   ├── cards.py
│   └── readings.py
├── services/
│   ├── __init__.py
│   └── tarot_service.py
├── schemas/
│   ├── __init__.py
│   ├── card.py
│   └── reading.py
└── data/
    └── cards.json
.env.example
.gitignore
requirements.txt
README.md
```

## API endpoints

Interactive API documentation is available at `/docs`.

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Application information |
| GET | `/health` | Application health status |
| GET | `/api/v1/cards` | Get all tarot cards |
| GET | `/api/v1/cards/search?q=moon` | Search cards by name |
| GET | `/api/v1/cards/{id}` | Get a card by ID |
| GET | `/api/v1/readings/random` | Get a random card reading |
| GET | `/api/v1/readings/daily` | Get the daily UTC reading |
| GET | `/api/v1/readings/three-card` | Get past, present, and future cards |
| GET | `/api/v1/readings/category/{category}` | Get a love, career, or general reading |
