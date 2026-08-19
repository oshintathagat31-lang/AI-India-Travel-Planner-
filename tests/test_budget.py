"""
Tests for budget_service module.
Run with: python -m pytest tests/
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from budget_service import (
    calculate_budget_summary,
    calculate_day_costs,
    get_budget_status,
    format_inr,
    compare_budgets,
    validate_budget_inputs,
    get_cost_breakdown_for_chart,
    is_budget_sufficient,
    estimate_daily_budget_needed,
)


# ─────────────────────────────────────────────────────────
# Fixtures
# ─────────────────────────────────────────────────────────

@pytest.fixture
def sample_itinerary():
    return {
        "budget_breakdown": {
            "intercity_transport": 1600,
            "accommodation": 2700,
            "food": 2400,
            "activities": 1200,
            "local_transport": 900,
            "miscellaneous": 600,
        },
        "total_cost": 9400,
    }


@pytest.fixture
def sample_trip_request():
    return {
        "total_budget": 15000,
        "num_travelers": 2,
        "num_days": 3,
    }


# ─────────────────────────────────────────────────────────
# calculate_budget_summary
# ─────────────────────────────────────────────────────────

class TestCalculateBudgetSummary:
    def test_basic_summary_values(self, sample_itinerary, sample_trip_request):
        summary = calculate_budget_summary(sample_itinerary, sample_trip_request)
        assert summary["total_cost"] == 9400
        assert summary["total_budget"] == 15000
        assert summary["remaining_budget"] == pytest.approx(5600)
        assert summary["is_within_budget"] is True

    def test_cost_per_person(self, sample_itinerary, sample_trip_request):
        summary = calculate_budget_summary(sample_itinerary, sample_trip_request)
        assert summary["cost_per_person"] == pytest.approx(4700.0)

    def test_daily_average(self, sample_itinerary, sample_trip_request):
        summary = calculate_budget_summary(sample_itinerary, sample_trip_request)
        expected_daily = 9400 / 3
        assert summary["daily_average"] == pytest.approx(expected_daily)

    def test_over_budget_detected(self, sample_itinerary):
        trip = {"total_budget": 5000, "num_travelers": 2, "num_days": 3}
        summary = calculate_budget_summary(sample_itinerary, trip)
        assert summary["is_within_budget"] is False
        assert summary["remaining_budget"] < 0

    def test_budget_utilisation_pct(self, sample_itinerary, sample_trip_request):
        summary = calculate_budget_summary(sample_itinerary, sample_trip_request)
        expected_pct = 9400 / 15000 * 100
        assert summary["budget_utilisation_pct"] == pytest.approx(expected_pct)

    def test_single_traveler(self, sample_itinerary):
        trip = {"total_budget": 10000, "num_travelers": 1, "num_days": 2}
        summary = calculate_budget_summary(sample_itinerary, trip)
        assert summary["cost_per_person"] == pytest.approx(9400.0)

    def test_zero_travelers_no_crash(self, sample_itinerary):
        trip = {"total_budget": 10000, "num_travelers": 0, "num_days": 2}
        summary = calculate_budget_summary(sample_itinerary, trip)
        # Should not divide by zero
        assert summary["cost_per_person"] >= 0

    def test_total_from_breakdown_when_no_total_key(self):
        itin = {
            "budget_breakdown": {
                "intercity_transport": 1000,
                "accommodation": 2000,
                "food": 1000,
                "activities": 500,
                "local_transport": 300,
                "miscellaneous": 200,
            }
        }
        trip = {"total_budget": 10000, "num_travelers": 1, "num_days": 3}
        summary = calculate_budget_summary(itin, trip)
        assert summary["total_cost"] == 5000


# ─────────────────────────────────────────────────────────
# calculate_day_costs
# ─────────────────────────────────────────────────────────

class TestCalculateDayCosts:
    def test_sums_correctly(self):
        day = {
            "morning":   {"estimated_cost_per_person": 100},
            "afternoon": {"estimated_cost_per_person": 200},
            "evening":   {"estimated_cost_per_person": 50},
            "food_cost_per_person": 300,
            "local_transport_cost_per_person": 150,
        }
        costs = calculate_day_costs(day)
        assert costs["activity_cost"] == 350
        assert costs["food_cost"] == 300
        assert costs["transport_cost"] == 150
        assert costs["total"] == 800

    def test_missing_slots_handled(self):
        day = {
            "morning": {"estimated_cost_per_person": 100},
            "food_cost_per_person": 200,
            "local_transport_cost_per_person": 100,
        }
        costs = calculate_day_costs(day)
        assert costs["activity_cost"] == 100
        assert costs["total"] == 400

    def test_all_zero(self):
        costs = calculate_day_costs({})
        assert costs["total"] == 0


# ─────────────────────────────────────────────────────────
# get_budget_status
# ─────────────────────────────────────────────────────────

class TestGetBudgetStatus:
    def test_within_budget(self):
        status = get_budget_status(15000, 10000)
        assert "within budget" in status["status"].lower() or "✅" in status["status"]
        assert status["delta"] == 5000

    def test_over_budget(self):
        status = get_budget_status(10000, 12000)
        assert "over budget" in status["status"].lower() or "🔴" in status["status"]
        assert status["delta"] == -2000

    def test_tight_budget(self):
        status = get_budget_status(10000, 9600)
        # delta is positive but utilisation > 90%
        assert status["delta"] >= 0

    def test_zero_budget_no_crash(self):
        status = get_budget_status(0, 5000)
        assert isinstance(status, dict)


# ─────────────────────────────────────────────────────────
# format_inr
# ─────────────────────────────────────────────────────────

class TestFormatInr:
    def test_small_amount(self):
        assert format_inr(500) == "₹500"

    def test_thousands(self):
        result = format_inr(1500)
        assert "₹" in result
        assert "1" in result and "500" in result

    def test_lakhs(self):
        result = format_inr(150000)
        assert "₹" in result

    def test_zero(self):
        assert format_inr(0) == "₹0"

    def test_float_rounds(self):
        result = format_inr(1499.9)
        assert "1" in result


# ─────────────────────────────────────────────────────────
# validate_budget_inputs
# ─────────────────────────────────────────────────────────

class TestValidateBudgetInputs:
    def test_valid_inputs_no_errors(self):
        errors = validate_budget_inputs(15000, 2000, 2, 3)
        assert errors == []

    def test_zero_budget(self):
        errors = validate_budget_inputs(0, 0, 2, 3)
        assert len(errors) > 0

    def test_negative_budget(self):
        errors = validate_budget_inputs(-500, 0, 2, 3)
        assert len(errors) > 0

    def test_too_many_travelers(self):
        errors = validate_budget_inputs(15000, 2000, 25, 3)
        assert len(errors) > 0

    def test_zero_travelers(self):
        errors = validate_budget_inputs(15000, 2000, 0, 3)
        assert len(errors) > 0

    def test_too_many_days(self):
        errors = validate_budget_inputs(15000, 2000, 2, 35)
        assert len(errors) > 0

    def test_very_low_budget_warning(self):
        errors = validate_budget_inputs(100, 50, 1, 1)
        assert len(errors) > 0


# ─────────────────────────────────────────────────────────
# compare_budgets
# ─────────────────────────────────────────────────────────

class TestCompareBudgets:
    def test_savings_calculated(self):
        orig = {"intercity_transport": 2000, "accommodation": 3000, "food": 2000}
        opt  = {"intercity_transport": 1500, "accommodation": 2000, "food": 1800}
        result = compare_budgets(orig, opt)
        assert result["total_savings"] == 1700
        assert result["original_total"] == 7000
        assert result["optimized_total"] == 5300

    def test_no_savings(self):
        orig = {"food": 1000}
        opt  = {"food": 1000}
        result = compare_budgets(orig, opt)
        assert result["total_savings"] == 0
        assert result["savings_pct"] == 0


# ─────────────────────────────────────────────────────────
# is_budget_sufficient
# ─────────────────────────────────────────────────────────

class TestIsBudgetSufficient:
    def test_sufficient(self):
        assert is_budget_sufficient(15000, 10000) is True

    def test_just_enough(self):
        assert is_budget_sufficient(10000, 9500) is True

    def test_insufficient(self):
        assert is_budget_sufficient(8000, 10000) is False

    def test_exact_no_buffer(self):
        # With default 5% buffer: budget must be >= cost * 1.05
        assert is_budget_sufficient(10000, 10000) is False  # 10000 < 10500
        assert is_budget_sufficient(11000, 10000) is True   # 11000 >= 10500


# ─────────────────────────────────────────────────────────
# get_cost_breakdown_for_chart
# ─────────────────────────────────────────────────────────

class TestGetCostBreakdownForChart:
    def test_returns_lists(self, sample_itinerary, sample_trip_request):
        summary = calculate_budget_summary(sample_itinerary, sample_trip_request)
        labels, values = get_cost_breakdown_for_chart(summary)
        assert isinstance(labels, list)
        assert isinstance(values, list)
        assert len(labels) == len(values)

    def test_excludes_zero_categories(self):
        summary = {
            "categories": {
                "intercity_transport": 1000,
                "accommodation": 0,
                "food": 500,
                "activities": 0,
                "local_transport": 200,
                "miscellaneous": 0,
            }
        }
        labels, values = get_cost_breakdown_for_chart(summary)
        assert 0 not in values


# ─────────────────────────────────────────────────────────
# estimate_daily_budget_needed
# ─────────────────────────────────────────────────────────

class TestEstimateDailyBudget:
    def test_correct_calculation(self):
        result = estimate_daily_budget_needed(9000, 3)
        assert result == pytest.approx(3000.0)

    def test_single_day(self):
        result = estimate_daily_budget_needed(5000, 1)
        assert result == pytest.approx(5000.0)

    def test_zero_days_no_crash(self):
        result = estimate_daily_budget_needed(5000, 0)
        assert result >= 0
