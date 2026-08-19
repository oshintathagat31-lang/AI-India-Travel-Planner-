"""
Travel Service — business logic for trip validation, itinerary processing,
recommendation filtering, and location-aware activity grouping.
"""

import math
from datetime import date, datetime
from typing import Optional

from data.destinations import DESTINATIONS, AVAILABLE_CITIES, ALL_CITIES, get_destination


# ─────────────────────────────────────────────────────────
# Input validation
# ─────────────────────────────────────────────────────────

def validate_trip_request(form_data: dict) -> list[str]:
    """Return a list of validation error strings. Empty list = valid."""
    errors = []

    origin = form_data.get("origin", "").strip()
    destination = form_data.get("destination", "").strip()
    start_date = form_data.get("start_date")
    end_date = form_data.get("end_date")
    num_travelers = form_data.get("num_travelers", 0)
    total_budget = form_data.get("total_budget", 0)
    num_days = form_data.get("num_days", 0)

    if not origin:
        errors.append("Please enter a starting location.")
    if not destination:
        errors.append("Please select a destination.")
    if destination and destination not in AVAILABLE_CITIES:
        errors.append(f"Destination '{destination}' is not supported. Choose from: {', '.join(AVAILABLE_CITIES)}.")
    if origin and destination and origin.lower() == destination.lower():
        errors.append("Origin and destination cannot be the same city.")
    if not start_date:
        errors.append("Please select a start date.")
    if not end_date:
        errors.append("Please select an end date.")
    if start_date and end_date:
        try:
            sd = start_date if isinstance(start_date, date) else date.fromisoformat(str(start_date))
            ed = end_date if isinstance(end_date, date) else date.fromisoformat(str(end_date))
            if ed < sd:
                errors.append("End date must be on or after start date.")
            if (ed - sd).days > 30:
                errors.append("Trip duration cannot exceed 30 days.")
        except ValueError:
            errors.append("Invalid date format.")
    if num_travelers < 1:
        errors.append("Number of travelers must be at least 1.")
    if num_travelers > 20:
        errors.append("Number of travelers cannot exceed 20.")
    if total_budget <= 0:
        errors.append("Budget must be greater than ₹0.")
    if total_budget < 500:
        errors.append("Budget is very low. Minimum recommended is ₹500.")

    return errors


# ─────────────────────────────────────────────────────────
# Destination helpers
# ─────────────────────────────────────────────────────────

def get_destination_info(name: str) -> Optional[dict]:
    """Wrapper around destinations.get_destination with extra safety."""
    return get_destination(name)


def get_supported_destinations() -> list[str]:
    return AVAILABLE_CITIES


def get_all_cities() -> list[str]:
    return ALL_CITIES


def get_destination_tags(name: str) -> list[str]:
    dest = get_destination(name)
    return dest.get("tags", []) if dest else []


# ─────────────────────────────────────────────────────────
# Distance & location helpers
# ─────────────────────────────────────────────────────────

def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate great-circle distance between two GPS coordinates (km)."""
    R = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def travel_time_minutes(distance_km: float, transport: str = "auto") -> int:
    """Estimate travel time in minutes given distance and transport mode."""
    speeds = {
        "walking": 5,
        "auto": 25,
        "bus": 20,
        "car": 40,
        "scooter": 30,
    }
    speed = speeds.get(transport.lower(), 25)
    return max(5, int(distance_km / speed * 60))


def group_attractions_by_proximity(attractions: list[dict], max_group_km: float = 5.0) -> list[list[dict]]:
    """
    Group attractions geographically so a day's activities are close together.
    Returns a list of groups, each group is a list of attraction dicts.
    """
    if not attractions:
        return []

    # Only group those with coordinates
    with_coords = [a for a in attractions if a.get("lat") and a.get("lon")]
    without_coords = [a for a in attractions if not (a.get("lat") and a.get("lon"))]

    groups = []
    used = set()

    for i, anchor in enumerate(with_coords):
        if i in used:
            continue
        group = [anchor]
        used.add(i)
        for j, other in enumerate(with_coords):
            if j in used:
                continue
            dist = haversine_km(anchor["lat"], anchor["lon"], other["lat"], other["lon"])
            if dist <= max_group_km:
                group.append(other)
                used.add(j)
        groups.append(group)

    # Append no-coord attractions to existing groups or a new group
    if without_coords:
        if groups:
            groups[-1].extend(without_coords)
        else:
            groups.append(without_coords)

    return groups


# ─────────────────────────────────────────────────────────
# Itinerary processing
# ─────────────────────────────────────────────────────────

def extract_map_markers(itinerary_data: dict, destination: str) -> list[dict]:
    """
    Extract all lat/lon coordinates from an itinerary dict for map display.
    Returns a list of marker dicts: {name, lat, lon, category, cost, is_free}.
    """
    markers = []
    seen = set()

    # Add destination centre marker
    dest = get_destination(destination)
    if dest:
        centre = dest.get("coordinates", {})
        if centre.get("lat") and centre.get("lon"):
            markers.append({
                "name": f"{destination} (Centre)",
                "lat": centre["lat"],
                "lon": centre["lon"],
                "category": "Destination",
                "cost": 0,
                "is_free": True,
                "popup": dest.get("description", ""),
            })

    # Extract from each day's activities
    for day in itinerary_data.get("days", []):
        for slot_key in ("morning", "afternoon", "evening"):
            slot = day.get(slot_key, {})
            if not slot:
                continue
            lat = slot.get("lat")
            lon = slot.get("lon")
            name = slot.get("activity", "")
            if lat and lon and name and name not in seen:
                seen.add(name)
                markers.append({
                    "name": name,
                    "lat": lat,
                    "lon": lon,
                    "category": slot.get("category", ""),
                    "cost": slot.get("estimated_cost_per_person", 0),
                    "is_free": slot.get("is_free", False),
                    "popup": slot.get("description", ""),
                    "day": day.get("day_number", 1),
                })

    # Also add from destination attractions if coordinates not already shown
    if dest:
        for attr in dest.get("attractions", []):
            if attr.get("lat") and attr.get("lon") and attr.get("name") not in seen:
                seen.add(attr["name"])
                markers.append({
                    "name": attr["name"],
                    "lat": attr["lat"],
                    "lon": attr["lon"],
                    "category": attr.get("category", ""),
                    "cost": attr.get("cost", 0),
                    "is_free": attr.get("is_free", False),
                    "popup": attr.get("description", ""),
                    "day": None,
                })

    return markers


def get_recommendations(itinerary_data: dict, destination: str, interests: list[str]) -> list[dict]:
    """
    Combine AI recommendations with local dataset recommendations.
    Returns a deduplicated, sorted list of recommendation dicts.
    """
    recs = list(itinerary_data.get("recommendations", []))
    seen_names = {r.get("name", "").lower() for r in recs}

    dest = get_destination(destination)
    if dest:
        for attr in dest.get("attractions", []):
            if attr.get("name", "").lower() not in seen_names:
                # Prioritise if interest matches
                if not interests or attr.get("category") in interests:
                    recs.append({
                        "name": attr["name"],
                        "category": attr.get("category", ""),
                        "estimated_cost": attr.get("cost", 0),
                        "why_recommended": attr.get("description", ""),
                        "student_friendly": True,
                        "is_free": attr.get("is_free", False),
                    })
                    seen_names.add(attr["name"].lower())

    # Sort: free first, then by cost ascending
    recs.sort(key=lambda r: (not r.get("is_free", False), r.get("estimated_cost", 999)))
    return recs


def build_trip_data_dict(
    origin: str,
    destination: str,
    start_date,
    end_date,
    num_travelers: int,
    total_budget: float,
    daily_budget: float,
    transport_mode: str,
    accommodation_type: str,
    interests: list,
    food_preference: str,
    travel_style: str,
) -> dict:
    """Build a clean dict ready to pass to ai_service.generate_itinerary."""
    sd = start_date if isinstance(start_date, date) else date.fromisoformat(str(start_date))
    ed = end_date if isinstance(end_date, date) else date.fromisoformat(str(end_date))
    num_days = max(1, (ed - sd).days + 1)

    return {
        "origin": origin,
        "destination": destination,
        "start_date": sd.isoformat(),
        "end_date": ed.isoformat(),
        "num_travelers": num_travelers,
        "num_days": num_days,
        "total_budget": total_budget,
        "daily_budget": daily_budget,
        "budget_per_person": total_budget / max(1, num_travelers),
        "transport_mode": transport_mode,
        "accommodation_type": accommodation_type,
        "interests": interests,
        "food_preference": food_preference,
        "travel_style": travel_style,
    }


def serialize_itinerary(itinerary_data: dict) -> dict:
    """Ensure all values in the itinerary dict are JSON-serialisable."""
    import json
    return json.loads(json.dumps(itinerary_data, default=str))
