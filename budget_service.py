"""
Budget Service — calculates, formats, and presents budget breakdowns
for the AI Travel Planner. Works with raw itinerary dicts from ai_service.
"""

from typing import Optional


# ─────────────────────────────────────────────────────────
# Core calculation helpers
# ─────────────────────────────────────────────────────────

def calculate_budget_summary(itinerary_data: dict, trip_request: dict) -> dict:
    """
    Build a complete budget summary dict from an itinerary.

    Args:
        itinerary_data: dict returned by ai_service.generate_itinerary
        trip_request:   dict with keys: total_budget, num_travelers, num_days

    Returns:
        dict with summary fields suitable for display.
    """
    bb = itinerary_data.get("budget_breakdown", {})
    total_cost = itinerary_data.get("total_cost", sum(bb.values()))
    total_budget = float(trip_request.get("total_budget", 0))
    num_travelers = int(trip_request.get("num_travelers", 1))
    num_days = int(trip_request.get("num_days", 1))

    remaining = total_budget - total_cost
    cost_per_person = total_cost / max(1, num_travelers)
    daily_average = total_cost / max(1, num_days)
    daily_per_person = cost_per_person / max(1, num_days)

    return {
        "categories": bb,
        "total_cost": total_cost,
        "total_budget": total_budget,
        "remaining_budget": remaining,
        "is_within_budget": remaining >= 0,
        "cost_per_person": cost_per_person,
        "daily_average": daily_average,
        "daily_per_person": daily_per_person,
        "num_travelers": num_travelers,
        "num_days": num_days,
        "budget_utilisation_pct": (total_cost / total_budget * 100) if total_budget > 0 else 0,
    }


def calculate_day_costs(day_data: dict) -> dict:
    """Return per-day cost breakdown for a single day dict."""
    morning_cost = day_data.get("morning", {}).get("estimated_cost_per_person", 0)
    afternoon_cost = day_data.get("afternoon", {}).get("estimated_cost_per_person", 0)
    evening_cost = day_data.get("evening", {}).get("estimated_cost_per_person", 0)
    activity_cost = morning_cost + afternoon_cost + evening_cost
    food_cost = day_data.get("food_cost_per_person", 0)
    transport_cost = day_data.get("local_transport_cost_per_person", 0)
    total = activity_cost + food_cost + transport_cost

    return {
        "activity_cost": activity_cost,
        "food_cost": food_cost,
        "transport_cost": transport_cost,
        "total": total,
    }


def estimate_daily_budget_needed(total_cost: float, num_days: int) -> float:
    """Return the average daily spend from total cost."""
    return total_cost / max(1, num_days)


def is_budget_sufficient(total_budget: float, estimated_cost: float, buffer_pct: float = 0.05) -> bool:
    """Return True when budget covers estimated cost plus a buffer."""
    return total_budget >= estimated_cost * (1 + buffer_pct)


def get_budget_status(total_budget: float, estimated_cost: float) -> dict:
    """Return a status dict with label, color, and delta for UI display."""
    delta = total_budget - estimated_cost
    pct = (estimated_cost / total_budget * 100) if total_budget > 0 else 100

    if delta >= 0:
        if pct <= 80:
            status = "✅ Well within budget"
            color = "green"
        elif pct <= 95:
            status = "🟡 Close to budget"
            color = "orange"
        else:
            status = "⚠️ Very tight budget"
            color = "orange"
    else:
        status = "🔴 Over budget"
        color = "red"

    return {
        "status": status,
        "color": color,
        "delta": delta,
        "utilisation_pct": pct,
    }


def format_inr(amount: float) -> str:
    """Format a number as Indian Rupees string."""
    return f"₹{amount:,.0f}"


def get_cost_breakdown_for_chart(budget_summary: dict) -> tuple[list, list]:
    """Return (labels, values) lists for a Plotly pie chart."""
    categories = budget_summary.get("categories", {})
    label_map = {
        "intercity_transport": "Intercity Transport",
        "accommodation": "Accommodation",
        "food": "Food",
        "activities": "Activities",
        "local_transport": "Local Transport",
        "miscellaneous": "Miscellaneous",
    }
    labels = []
    values = []
    for key, label in label_map.items():
        val = categories.get(key, 0)
        if val > 0:
            labels.append(label)
            values.append(round(val))
    return labels, values


def compare_budgets(original: dict, optimized: dict) -> dict:
    """Return a comparison dict between two budget breakdowns."""
    orig_total = sum(original.values())
    opt_total = sum(optimized.values())
    savings = orig_total - opt_total

    comparison = {}
    all_keys = set(original) | set(optimized)
    for key in all_keys:
        orig_val = original.get(key, 0)
        opt_val = optimized.get(key, 0)
        comparison[key] = {
            "original": orig_val,
            "optimized": opt_val,
            "saving": orig_val - opt_val,
        }

    return {
        "line_items": comparison,
        "original_total": orig_total,
        "optimized_total": opt_total,
        "total_savings": savings,
        "savings_pct": (savings / orig_total * 100) if orig_total > 0 else 0,
    }


def validate_budget_inputs(
    total_budget: float,
    daily_budget: float,
    num_travelers: int,
    num_days: int,
) -> list[str]:
    """Return a list of validation error messages (empty list = valid)."""
    errors = []
    if total_budget <= 0:
        errors.append("Total budget must be greater than ₹0.")
    if total_budget < 500:
        errors.append("Total budget seems very low. Minimum recommended is ₹500.")
    if daily_budget < 0:
        errors.append("Daily budget cannot be negative.")
    if num_travelers < 1:
        errors.append("Number of travelers must be at least 1.")
    if num_travelers > 20:
        errors.append("Number of travelers cannot exceed 20.")
    if num_days < 1:
        errors.append("Trip duration must be at least 1 day.")
    if num_days > 30:
        errors.append("Trip duration cannot exceed 30 days.")
    return errors
