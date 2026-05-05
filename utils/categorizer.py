"""utils.categorizer
=====================

Simple keyword‑based categorisation for expense descriptions.

The project requires a lightweight, beginner‑friendly implementation that does
not rely on machine‑learning or heavy NLP libraries.  This module provides a
single public function :func:`categorize` which returns one of the predefined
categories based on the presence of certain keywords in the description.

Categories
~~~~~~~~~~
* **Food** – restaurants, groceries, etc.
* **Travel** – flights, taxis, hotels, etc.
* **Shopping** – clothes, electronics, online purchases.
* **Bills** – utilities, rent, mortgage.
* **Health** – pharmacy, doctor, gym.
* **Entertainment** – movies, concerts, streaming services.
* **Other** – fallback when no keywords match.

Example
~~~~~~~
>>> from utils.categorizer import categorize
>>> categorize("Dinner at a sushi place")
"Food"
>>> categorize("Monthly electricity bill")
"Bills"

The implementation is deliberately straightforward: a dictionary maps each
category to a list of lower‑case keywords.  The description is lower‑cased and
checked for the presence of any keyword.  If multiple categories could match,
the first one defined in the dictionary wins – this deterministic behaviour is
acceptable for the simple use‑case.
"""

from __future__ import annotations

from typing import Dict, List

# ---------------------------------------------------------------------------
# Keyword configuration
# ---------------------------------------------------------------------------
_CATEGORY_KEYWORDS: Dict[str, List[str]] = {
    "Food": [
        "restaurant",
        "cafe",
        "coffee",
        "dinner",
        "lunch",
        "breakfast",
        "pizza",
        "burger",
        "sushi",
        "food",
        "groceries",
        "supermarket",
    ],
    "Travel": [
        "flight",
        "airline",
        "taxi",
        "uber",
        "lyft",
        "train",
        "bus",
        "hotel",
        "accommodation",
        "travel",
        "trip",
    ],
    "Shopping": [
        "clothes",
        "apparel",
        "shoes",
        "electronics",
        "amazon",
        "mall",
        "shopping",
        "store",
        "purchase",
    ],
    "Bills": [
        "electricity",
        "water",
        "gas",
        "internet",
        "phone",
        "bill",
        "utility",
        "rent",
        "mortgage",
    ],
    "Health": [
        "pharmacy",
        "medicine",
        "doctor",
        "hospital",
        "clinic",
        "health",
        "gym",
        "fitness",
    ],
    "Entertainment": [
        "movie",
        "cinema",
        "concert",
        "theatre",
        "games",
        "netflix",
        "spotify",
        "entertainment",
    ],
}


def _matches(description: str, keywords: List[str]) -> bool:
    """Return ``True`` if any keyword appears in *description* (case‑insensitive)."""

    lowered = description.lower()
    return any(keyword in lowered for keyword in keywords)


def categorize(description: str) -> str:
    """Return a category for *description* based on keyword matching.

    Parameters
    ----------
    description:
        The expense description provided by the user.

    Returns
    -------
    str
        One of the predefined categories.  ``"Other"`` is returned when no
        keywords match.
    """

    if not isinstance(description, str):
        raise TypeError("description must be a string")

    for category, keywords in _CATEGORY_KEYWORDS.items():
        if _matches(description, keywords):
            return category
    return "Other"


__all__ = ["categorize"]
