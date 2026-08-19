"""
Tests for travel_service module.
Run with: python -m pytest tests/
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from datetime import date

from travel_service import (
    validate_trip_request,
    haversine_km,
    travel_time_minutes,
    group_attractions_by_proximity,
    extract_map_markers,
    get_recommendations,
    build_trip_data_dict,
    get_supported_destinations,
)
from data.destinations import get_destination, get_intercity_cost, AVAILABLE_CITIES


# ─────────────────────────────────────────────────────────
# validate_trip_request
# ─────────────────────────────────────────────────────────

class TestValidateTripRequest:
    def _valid_form(self):
        return {
            "origin": "Nagpur",
            "destination": "Goa",
            "start_date": date.today(),
            "end_date": date.today().replace(day=date.today().day + 3),
            "num_travelers": 2,
            "total_budget": 15000,
            "num_days": 4,
        }

    def test_valid_form_no_errors(self):
        errors = validate_trip_request(self._valid_form())
        assert errors == []

    def test_missing_origin(self):
        form = self._valid_form()
        form["origin"] = ""
        errors = validate_trip_request(form)
        assert any("starting" in e.lower() or "origin" in e.lower() for e in errors)

    def test_missing_destination(self):
        form = self._valid_form()
        form["destination"] = ""
        errors = validate_trip_request(form)
        assert any("destination" in e.lower() for e in errors)

    def test_unsupported_destination(self):
        form = self._valid_form()
        form["destination"] = "Atlantis"
        errors = validate_trip_request(form)
        assert any("not supported" in e.lower() or "atlantis" in e.lower() for e in errors)

    def test_same_origin_and_destination(self):
        form = self._valid_form()
        form["destination"] = "Nagpur"
        errors = validate_trip_request(form)
        assert any("same" in e.lower() for e in errors)

    def test_end_before_start(self):
        form = self._valid_form()
        form["start_date"] = date(2030, 6, 10)
        form["end_date"] = date(2030, 6, 8)
        errors = validate_trip_request(form)
        assert any("after" in e.lower() or "before" in e.lower() or "end date" in e.lower() for e in errors)

    def test_zero_travelers(self):
        form = self._valid_form()
        form["num_travelers"] = 0
        errors = validate_trip_request(form)
        assert len(errors) > 0

    def test_too_many_travelers(self):
        form = self._valid_form()
        form["num_travelers"] = 25
        errors = validate_trip_request(form)
        assert len(errors) > 0

    def test_zero_budget(self):
        form = self._valid_form()
        form["total_budget"] = 0
        errors = validate_trip_request(form)
        assert len(errors) > 0


# ─────────────────────────────────────────────────────────
# haversine_km
# ─────────────────────────────────────────────────────────

class TestHaversineKm:
    def test_same_point_is_zero(self):
        dist = haversine_km(19.076, 72.877, 19.076, 72.877)
        assert dist == pytest.approx(0.0, abs=0.001)

    def test_known_distance_mumbai_to_pune(self):
        # Mumbai (~19.076, 72.877) to Pune (~18.520, 73.856) ≈ 120 km by air
        dist = haversine_km(19.076, 72.877, 18.520, 73.856)
        assert 100 < dist < 145

    def test_returns_positive(self):
        dist = haversine_km(28.614, 77.209, 26.912, 75.787)
        assert dist > 0


# ─────────────────────────────────────────────────────────
# travel_time_minutes
# ─────────────────────────────────────────────────────────

class TestTravelTimeMinutes:
    def test_auto_10km(self):
        mins = travel_time_minutes(10, "auto")
        assert mins == pytest.approx(24, abs=5)

    def test_walking_is_slower_than_car(self):
        walk = travel_time_minutes(5, "walking")
        car  = travel_time_minutes(5, "car")
        assert walk > car

    def test_minimum_5_minutes(self):
        mins = travel_time_minutes(0.01, "car")
        assert mins >= 5

    def test_unknown_mode_defaults_to_auto(self):
        mins = travel_time_minutes(10, "helicopter")
        assert mins > 0


# ─────────────────────────────────────────────────────────
# group_attractions_by_proximity
# ─────────────────────────────────────────────────────────

class TestGroupAttractionsByProximity:
    def _make_attrs(self):
        return [
            {"name": "A", "lat": 15.544, "lon": 73.754},  # Calangute area
            {"name": "B", "lat": 15.556, "lon": 73.752},  # Baga – nearby A
            {"name": "C", "lat": 15.010, "lon": 74.023},  # Palolem – far south
        ]

    def test_groups_nearby_together(self):
        attrs = self._make_attrs()
        groups = group_attractions_by_proximity(attrs, max_group_km=5.0)
        # A and B should be in same group
        for group in groups:
            names = [a["name"] for a in group]
            if "A" in names:
                assert "B" in names

    def test_empty_list_returns_empty(self):
        assert group_attractions_by_proximity([]) == []

    def test_no_coords_handled(self):
        attrs = [{"name": "X"}, {"name": "Y"}]
        groups = group_attractions_by_proximity(attrs)
        # Should not crash; all end up in one group
        total = sum(len(g) for g in groups)
        assert total == 2


# ─────────────────────────────────────────────────────────
# extract_map_markers
# ─────────────────────────────────────────────────────────

class TestExtractMapMarkers:
    def _sample_itinerary(self):
        return {
            "days": [
                {
                    "day_number": 1,
                    "morning": {
                        "activity": "Calangute Beach",
                        "category": "Beaches",
                        "estimated_cost_per_person": 0,
                        "is_free": True,
                        "description": "Great beach",
                        "lat": 15.544, "lon": 73.754,
                    },
                    "afternoon": None,
                    "evening": None,
                }
            ]
        }

    def test_returns_list(self):
        markers = extract_map_markers(self._sample_itinerary(), "Goa")
        assert isinstance(markers, list)

    def test_includes_destination_centre(self):
        markers = extract_map_markers(self._sample_itinerary(), "Goa")
        names = [m["name"] for m in markers]
        assert any("Goa" in n for n in names)

    def test_includes_activity_marker(self):
        markers = extract_map_markers(self._sample_itinerary(), "Goa")
        names = [m["name"] for m in markers]
        assert "Calangute Beach" in names

    def test_empty_itinerary_no_crash(self):
        markers = extract_map_markers({}, "Goa")
        assert isinstance(markers, list)


# ─────────────────────────────────────────────────────────
# get_destination (from data.destinations)
# ─────────────────────────────────────────────────────────

class TestGetDestination:
    def test_known_destination_returned(self):
        dest = get_destination("Goa")
        assert dest is not None
        assert "attractions" in dest
        assert "coordinates" in dest

    def test_case_insensitive(self):
        dest = get_destination("goa")
        assert dest is not None

    def test_unknown_returns_none(self):
        dest = get_destination("Atlantis")
        assert dest is None

    def test_all_destinations_have_required_fields(self):
        for city in AVAILABLE_CITIES:
            dest = get_destination(city)
            assert dest is not None, f"Missing: {city}"
            assert "coordinates" in dest, f"No coordinates for {city}"
            assert "attractions" in dest, f"No attractions for {city}"
            assert "accommodation" in dest, f"No accommodation for {city}"
            assert dest["coordinates"].get("lat"), f"No lat for {city}"
            assert dest["coordinates"].get("lon"), f"No lon for {city}"


# ─────────────────────────────────────────────────────────
# get_intercity_cost
# ─────────────────────────────────────────────────────────

class TestGetIntercityCost:
    def test_known_route_returns_positive(self):
        cost = get_intercity_cost("Nagpur", "Goa", "Bus")
        assert cost > 0

    def test_unknown_route_returns_fallback(self):
        cost = get_intercity_cost("Atlantis", "Goa", "Bus")
        assert cost > 0  # fallback value

    def test_flight_costs_more_than_bus(self):
        bus_cost   = get_intercity_cost("Mumbai", "Goa", "Bus")
        flight_cost = get_intercity_cost("Mumbai", "Goa", "Flight")
        assert flight_cost > bus_cost


# ─────────────────────────────────────────────────────────
# build_trip_data_dict
# ─────────────────────────────────────────────────────────

class TestBuildTripDataDict:
    def test_num_days_calculated(self):
        data = build_trip_data_dict(
            origin="Nagpur", destination="Goa",
            start_date=date(2025, 12, 1), end_date=date(2025, 12, 3),
            num_travelers=2, total_budget=15000, daily_budget=2000,
            transport_mode="Bus", accommodation_type="Budget Hotel",
            interests=["Beaches"], food_preference="Vegetarian",
            travel_style="Budget-friendly",
        )
        assert data["num_days"] == 3

    def test_budget_per_person(self):
        data = build_trip_data_dict(
            origin="Nagpur", destination="Goa",
            start_date=date(2025, 12, 1), end_date=date(2025, 12, 3),
            num_travelers=2, total_budget=15000, daily_budget=2000,
            transport_mode="Bus", accommodation_type="Budget Hotel",
            interests=[], food_preference="Vegetarian",
            travel_style="Budget-friendly",
        )
        assert data["budget_per_person"] == pytest.approx(7500.0)

    def test_dates_serialised_as_strings(self):
        data = build_trip_data_dict(
            origin="Nagpur", destination="Goa",
            start_date=date(2025, 12, 1), end_date=date(2025, 12, 3),
            num_travelers=1, total_budget=10000, daily_budget=1500,
            transport_mode="Train", accommodation_type="Hostel",
            interests=[], food_preference="No preference",
            travel_style="Cheapest possible",
        )
        assert isinstance(data["start_date"], str)
        assert isinstance(data["end_date"], str)


# ─────────────────────────────────────────────────────────
# get_supported_destinations
# ─────────────────────────────────────────────────────────

class TestGetSupportedDestinations:
    def test_returns_non_empty_list(self):
        cities = get_supported_destinations()
        assert len(cities) > 0

    def test_includes_key_cities(self):
        cities = get_supported_destinations()
        for city in ["Goa", "Manali", "Jaipur", "Delhi", "Mumbai"]:
            assert city in cities
