"""
Utility helpers for the AI Travel Planner.
"""

import json
import re
from datetime import date, datetime
from typing import Any


# ─────────────────────────────────────────────────────────
# Formatting helpers
# ─────────────────────────────────────────────────────────

def format_inr(amount: float) -> str:
    """Format a float as an INR string: ₹1,23,456"""
    try:
        # Indian number format: groups of 2 after the first 3 digits
        n = int(round(amount))
        s = str(n)
        if len(s) <= 3:
            return f"₹{s}"
        last3 = s[-3:]
        rest = s[:-3]
        groups = []
        while len(rest) > 2:
            groups.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            groups.append(rest)
        groups.reverse()
        return f"₹{','.join(groups)},{last3}"
    except (TypeError, ValueError):
        return f"₹{amount:.0f}"


def format_date(d: Any) -> str:
    """Format a date/datetime/string into DD MMM YYYY."""
    if isinstance(d, (date, datetime)):
        return d.strftime("%d %b %Y")
    if isinstance(d, str):
        try:
            return date.fromisoformat(d).strftime("%d %b %Y")
        except ValueError:
            return d
    return str(d)


def format_duration(hours: float) -> str:
    """Convert float hours to a human-readable string."""
    if hours < 1:
        return f"{int(hours * 60)} min"
    full_hours = int(hours)
    mins = int((hours - full_hours) * 60)
    if mins:
        return f"{full_hours}h {mins}m"
    return f"{full_hours}h"


# ─────────────────────────────────────────────────────────
# JSON helpers
# ─────────────────────────────────────────────────────────

def safe_json_loads(text: str, default: Any = None) -> Any:
    """Parse JSON string, returning default on failure."""
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return default


def safe_json_dumps(obj: Any) -> str:
    """Serialise to JSON string, converting non-serialisable types."""
    return json.dumps(obj, default=str, ensure_ascii=False)


# ─────────────────────────────────────────────────────────
# Input sanitisation
# ─────────────────────────────────────────────────────────

def sanitise_text(text: str, max_len: int = 200) -> str:
    """Strip whitespace, remove control chars, truncate."""
    text = re.sub(r"[\x00-\x1f\x7f]", "", str(text)).strip()
    return text[:max_len]


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a number between min and max."""
    return max(min_val, min(max_val, value))


# ─────────────────────────────────────────────────────────
# Trip card data helpers
# ─────────────────────────────────────────────────────────

def get_trip_card_data(saved_trip: dict) -> dict:
    """Extract display-ready fields from a saved_trip DB row."""
    itinerary = safe_json_loads(saved_trip.get("itinerary_json", "{}"), {})
    interests_raw = saved_trip.get("interests", "[]")
    interests = safe_json_loads(interests_raw, []) if isinstance(interests_raw, str) else interests_raw

    start = saved_trip.get("start_date", "")
    end = saved_trip.get("end_date", "")
    try:
        num_days = (date.fromisoformat(end) - date.fromisoformat(start)).days + 1
    except (ValueError, TypeError):
        num_days = saved_trip.get("num_days", "?")

    return {
        "id": saved_trip.get("id"),
        "destination": saved_trip.get("destination", "Unknown"),
        "origin": saved_trip.get("origin", "Unknown"),
        "start_date": format_date(start),
        "end_date": format_date(end),
        "num_days": num_days,
        "num_travelers": saved_trip.get("num_travelers", 1),
        "total_budget": saved_trip.get("total_budget", 0),
        "estimated_cost": saved_trip.get("estimated_cost", 0),
        "interests": interests,
        "created_at": format_date(saved_trip.get("created_at", "")[:10]),
        "itinerary": itinerary,
    }


def num_days_from_dates(start: Any, end: Any) -> int:
    """Compute number of days between two dates (inclusive)."""
    try:
        sd = start if isinstance(start, date) else date.fromisoformat(str(start))
        ed = end if isinstance(end, date) else date.fromisoformat(str(end))
        return max(1, (ed - sd).days + 1)
    except (ValueError, TypeError):
        return 1


def truncate(text: str, max_chars: int = 100) -> str:
    """Truncate text with ellipsis."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rstrip() + "…"


# ─────────────────────────────────────────────────────────
# Interest / preference label maps
# ─────────────────────────────────────────────────────────

INTEREST_EMOJI = {
    "Nature": "🌿",
    "Adventure": "🏔️",
    "Beaches": "🏖️",
    "History": "🏛️",
    "Museums": "🖼️",
    "Food": "🍜",
    "Shopping": "🛍️",
    "Photography": "📸",
    "Culture": "🎭",
    "Spiritual places": "🕌",
    "Nightlife": "🌙",
    "Local experiences": "🗺️",
    "Wildlife": "🐘",
}

TRANSPORT_EMOJI = {
    "Bus": "🚌",
    "Train": "🚆",
    "Flight": "✈️",
    "Car": "🚗",
    "Public transport": "🚇",
    "Any": "🔀",
}

ACCOMMODATION_EMOJI = {
    "Hostel": "🏨",
    "Budget Hotel": "🏩",
    "Homestay": "🏡",
    "Hotel": "🏪",
    "Any": "🏠",
}

TRAVEL_STYLE_EMOJI = {
    "Cheapest possible": "💰",
    "Budget-friendly": "💵",
    "Balanced": "⚖️",
    "Experience-focused": "✨",
}
