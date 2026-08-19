"""
AI Service — integrates with a Generative AI provider (e.g. Google Gemini, OpenAI)
to generate personalized travel itineraries and budget optimizations.

Supports two modes:
  REAL  – calls the configured AI API (requires AI_API_KEY in .env)
  DEMO  – uses a deterministic local fallback (no API key needed)

Environment variables (set in .env):
  AI_API_KEY   – your API key
  AI_MODEL     – model name (e.g. "gemini-1.5-flash" or "gpt-4o-mini")
  AI_PROVIDER  – "google" (default) | "openai"
  AI_MODE      – "auto" (default) | "demo"
                 "auto" tries real AI first, falls back to demo on failure.
                 "demo" always uses the local fallback.
"""

import json
import os
import random
from datetime import date, timedelta
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────────────────────
# Configuration helpers
# ─────────────────────────────────────────────────────────

def _get_api_key() -> Optional[str]:
    key = os.getenv("AI_API_KEY", "").strip()
    return key if key and key not in ("your_api_key_here", "") else None


def _get_model() -> str:
    return os.getenv("AI_MODEL", "gemini-1.5-flash").strip()


def _get_provider() -> str:
    return os.getenv("AI_PROVIDER", "google").strip().lower()


def _get_mode() -> str:
    return os.getenv("AI_MODE", "auto").strip().lower()


def is_real_ai_available() -> bool:
    """True when a valid API key is present and mode is not forced to demo."""
    if _get_mode() == "demo":
        return False
    return _get_api_key() is not None


def get_current_mode_label() -> str:
    if is_real_ai_available():
        return "🤖 AI Mode: Generative AI"
    return "🔧 Demo Mode: Local Fallback"


# ─────────────────────────────────────────────────────────
# Prompt builder
# ─────────────────────────────────────────────────────────

def build_itinerary_prompt(trip_data: dict) -> str:
    """Build a structured prompt for itinerary generation."""
    return f"""You are an expert AI travel planner helping a student plan a budget-friendly trip to India.
Generate a detailed, personalized day-by-day travel itinerary based on the following student trip request.

TRIP DETAILS:
- Starting Location: {trip_data['origin']}
- Destination: {trip_data['destination']}
- Travel Dates: {trip_data['start_date']} to {trip_data['end_date']}
- Duration: {trip_data['num_days']} days
- Number of Travelers: {trip_data['num_travelers']}
- Total Budget: ₹{trip_data['total_budget']:,.0f} (for the entire group)
- Budget Per Person: ₹{trip_data.get('budget_per_person', trip_data['total_budget'] / max(1, trip_data['num_travelers'])):,.0f}
- Transportation: {trip_data['transport_mode']}
- Accommodation: {trip_data['accommodation_type']}
- Interests: {', '.join(trip_data['interests']) if trip_data['interests'] else 'General sightseeing'}
- Food Preference: {trip_data['food_preference']}
- Travel Style: {trip_data['travel_style']}

INSTRUCTIONS:
1. Respect the student's budget strictly. If budget is very tight, say so clearly.
2. Prioritize FREE and low-cost attractions.
3. Group nearby attractions together each day to minimise travel time and cost.
4. Suggest affordable local food (street food, thalis, local restaurants).
5. Suggest budget-appropriate accommodation.
6. Include approximate costs in INR for every activity, meal, and transport.
7. Provide a reason for each recommendation (why it's budget-friendly / matches interests).
8. Suggest free alternatives wherever expensive activities are included.
9. Provide intercity transport cost from {trip_data['origin']} to {trip_data['destination']}.

RESPONSE FORMAT — respond ONLY with valid JSON, no markdown fences, no extra text:
{{
  "destination_overview": "Brief 1-2 sentence description of the destination",
  "ai_notes": "General travel advice, budget warnings, best tips for this trip",
  "intercity_transport_cost": <number — one way cost per person in INR>,
  "accommodation_cost_per_night": <number — per room/shared per night in INR>,
  "days": [
    {{
      "day_number": 1,
      "date": "YYYY-MM-DD",
      "theme": "Day theme or area focus",
      "morning": {{
        "activity": "Activity name",
        "description": "What to do and see",
        "category": "Category from: Nature/Adventure/Beaches/History/Museums/Food/Shopping/Photography/Culture/Spiritual places/Nightlife/Local experiences/Wildlife",
        "estimated_cost_per_person": <number in INR>,
        "duration_hrs": <number>,
        "is_free": <true/false>,
        "reason": "Why this is recommended"
      }},
      "afternoon": {{ <same structure as morning> }},
      "evening": {{ <same structure as morning> }},
      "food_recommendation": "Specific meal/restaurant/street food suggestion",
      "food_cost_per_person": <number in INR — for all meals in the day>,
      "local_transport_cost_per_person": <number in INR>,
      "day_notes": "Any special notes for this day"
    }}
  ],
  "budget_breakdown": {{
    "intercity_transport": <total INR for group, both ways>,
    "accommodation": <total INR for group for all nights>,
    "food": <total INR for group for all days>,
    "activities": <total INR for group for all activities>,
    "local_transport": <total INR for group for all days>,
    "miscellaneous": <total INR — 5-10% of total as contingency>
  }},
  "recommendations": [
    {{
      "name": "Place or experience name",
      "category": "Category",
      "estimated_cost": <number in INR per person>,
      "why_recommended": "Reason",
      "student_friendly": true,
      "is_free": <true/false>
    }}
  ],
  "cost_saving_tips": ["tip 1", "tip 2", "tip 3"]
}}"""


def build_optimization_prompt(itinerary_data: dict, trip_data: dict) -> str:
    """Build a prompt asking the AI to optimize the budget of an existing itinerary."""
    return f"""You are an expert budget travel advisor for students in India.
The student has an existing trip itinerary but wants to reduce costs.

TRIP CONTEXT:
- Destination: {trip_data['destination']}
- Duration: {trip_data['num_days']} days
- Travelers: {trip_data['num_travelers']}
- Total Budget: ₹{trip_data['total_budget']:,.0f}
- Current Estimated Cost: ₹{itinerary_data.get('total_cost', 0):,.0f}
- Transport Mode: {trip_data['transport_mode']}
- Accommodation: {trip_data['accommodation_type']}

CURRENT BUDGET BREAKDOWN:
{json.dumps(itinerary_data.get('budget_breakdown', {}), indent=2)}

OPTIMIZATION INSTRUCTIONS:
1. Identify the most expensive items and suggest cheaper alternatives.
2. Replace paid attractions with free/low-cost ones where possible.
3. Suggest public transport instead of taxis/private cars.
4. Recommend cheaper accommodation if applicable.
5. Suggest street food / thalis instead of restaurants.
6. Group nearby attractions to save on local transport.
7. Remove low-value expensive activities.
8. Suggest free student-friendly activities.

Respond ONLY with valid JSON:
{{
  "optimization_summary": "Brief summary of changes made",
  "original_cost": <number>,
  "optimized_cost": <number>,
  "estimated_savings": <number>,
  "changes_made": [
    {{
      "original": "What was changed",
      "optimized": "What it was changed to",
      "saving": <number in INR>
    }}
  ],
  "optimized_budget_breakdown": {{
    "intercity_transport": <number>,
    "accommodation": <number>,
    "food": <number>,
    "activities": <number>,
    "local_transport": <number>,
    "miscellaneous": <number>
  }},
  "additional_tips": ["tip 1", "tip 2", "tip 3"]
}}"""


# ─────────────────────────────────────────────────────────
# Real AI caller
# ─────────────────────────────────────────────────────────

def _call_google_ai(prompt: str) -> Optional[dict]:
    """Call Google Generative AI (Gemini). Returns parsed JSON dict or None."""
    try:
        import google.generativeai as genai  # type: ignore
        genai.configure(api_key=_get_api_key())
        model = genai.GenerativeModel(_get_model())
        response = model.generate_content(prompt)
        text = response.text.strip()
        # Strip markdown code fences if present
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        return json.loads(text)
    except Exception as exc:
        print(f"[AI Service] Google AI call failed: {exc}")
        return None


def _call_openai(prompt: str) -> Optional[dict]:
    """Call OpenAI API. Returns parsed JSON dict or None."""
    try:
        from openai import OpenAI  # type: ignore
        client = OpenAI(api_key=_get_api_key())
        response = client.chat.completions.create(
            model=_get_model(),
            messages=[
                {"role": "system", "content": "You are an expert travel planner. Always respond with valid JSON only."},
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
        )
        return json.loads(response.choices[0].message.content)
    except Exception as exc:
        print(f"[AI Service] OpenAI call failed: {exc}")
        return None


def _call_real_ai(prompt: str) -> Optional[dict]:
    provider = _get_provider()
    if provider == "openai":
        return _call_openai(prompt)
    return _call_google_ai(prompt)


# ─────────────────────────────────────────────────────────
# Demo / Fallback generator
# ─────────────────────────────────────────────────────────

def _demo_generate_itinerary(trip_data: dict) -> dict:
    """
    Generate a realistic itinerary without any API call.
    Uses the local destinations dataset as the source of truth.
    """
    from data.destinations import get_destination, get_attractions_by_interest, get_intercity_cost

    dest_name = trip_data["destination"]
    dest = get_destination(dest_name) or {}
    num_days = trip_data["num_days"]
    num_travelers = trip_data["num_travelers"]
    interests = trip_data.get("interests", [])
    transport_mode = trip_data.get("transport_mode", "Bus")
    accommodation_type = trip_data.get("accommodation_type", "Budget Hotel").lower().replace(" ", "_")
    food_pref = trip_data.get("food_preference", "No preference")
    total_budget = trip_data["total_budget"]

    # Attractions pool
    attractions = get_attractions_by_interest(dest_name, interests)
    if not attractions:
        attractions = dest.get("attractions", [])

    # Shuffle for variety but keep determinism-ish per destination
    random.seed(dest_name + str(num_days))
    shuffled = attractions[:]
    random.shuffle(shuffled)

    # Build days
    days = []
    attraction_idx = 0
    start_date = date.fromisoformat(trip_data["start_date"]) if isinstance(trip_data["start_date"], str) else trip_data["start_date"]

    food_list = dest.get("food", [])
    # Filter food by preference
    if food_pref.lower() not in ("no preference", ""):
        filtered = [f for f in food_list if food_pref.lower() in f.get("category", "").lower()]
        food_list = filtered if filtered else food_list

    acc_map = {"hostel": "hostel", "budget hotel": "budget_hotel", "homestay": "homestay",
               "hotel": "hotel", "any": "budget_hotel", "any/no preference": "budget_hotel"}
    acc_key = acc_map.get(accommodation_type.replace("_", " "), "budget_hotel")
    acc_data = dest.get("accommodation", {}).get(acc_key, {})
    acc_cost_per_night = acc_data.get("avg_cost_per_night", 800)

    transport_data = dest.get("transport", {})
    daily_local_transport = transport_data.get("bus_per_trip", 25) * 4  # ~4 trips a day

    for day_num in range(1, num_days + 1):
        day_date = start_date + timedelta(days=day_num - 1)

        slots = []
        for _ in range(3):  # morning, afternoon, evening
            if attraction_idx < len(shuffled):
                slots.append(shuffled[attraction_idx])
                attraction_idx += 1
            else:
                # Reuse attractions cyclically
                slots.append(shuffled[(attraction_idx % len(shuffled)) if shuffled else 0])
                attraction_idx += 1

        def make_slot(attr, slot_label):
            return {
                "activity": attr.get("name", "Sightseeing"),
                "description": attr.get("description", "Explore local area"),
                "category": attr.get("category", "Local experiences"),
                "estimated_cost_per_person": attr.get("cost", 0),
                "duration_hrs": attr.get("duration_hrs", 2),
                "is_free": attr.get("is_free", False),
                "reason": f"Popular {attr.get('category','').lower()} attraction. "
                          + ("Free entry – great for budget travelers!" if attr.get("is_free") else f"Costs ₹{attr.get('cost',0)}/person."),
                "lat": attr.get("lat"),
                "lon": attr.get("lon"),
            }

        food_today = food_list[day_num % len(food_list)] if food_list else {"name": "Local Thali", "avg_cost": 120}
        food_cost = food_today.get("avg_cost", 120) * 3  # 3 meals

        day = {
            "day_number": day_num,
            "date": day_date.isoformat(),
            "theme": f"Exploring {dest_name} – Day {day_num}",
            "morning": make_slot(slots[0], "Morning"),
            "afternoon": make_slot(slots[1], "Afternoon"),
            "evening": make_slot(slots[2], "Evening"),
            "food_recommendation": food_today.get("name", "Local Thali"),
            "food_cost_per_person": food_cost,
            "local_transport_cost_per_person": daily_local_transport,
            "day_notes": "Group attractions by area to save travel time and cost.",
        }
        days.append(day)

    # Budget calculations
    intercity_cost_one_way = get_intercity_cost(trip_data["origin"], dest_name, transport_mode)
    intercity_total = intercity_cost_one_way * 2 * num_travelers  # round trip, all travelers
    acc_total = acc_cost_per_night * (num_days - 1 if num_days > 1 else 1) * max(1, num_travelers // 2)
    food_total = sum(d["food_cost_per_person"] for d in days) * num_travelers
    activities_total = sum(
        (d["morning"]["estimated_cost_per_person"] +
         d["afternoon"]["estimated_cost_per_person"] +
         d["evening"]["estimated_cost_per_person"])
        for d in days
    ) * num_travelers
    local_transport_total = sum(d["local_transport_cost_per_person"] for d in days) * num_travelers
    subtotal = intercity_total + acc_total + food_total + activities_total + local_transport_total
    misc = round(subtotal * 0.07)

    budget_breakdown = {
        "intercity_transport": round(intercity_total),
        "accommodation": round(acc_total),
        "food": round(food_total),
        "activities": round(activities_total),
        "local_transport": round(local_transport_total),
        "miscellaneous": misc,
    }

    food_names = [f.get("name", "Local dish") for f in dest.get("food", [])[:4]]
    attractions_sample = dest.get("attractions", [])[:5]

    return {
        "destination_overview": dest.get("description", f"Explore beautiful {dest_name}."),
        "ai_notes": (
            f"This is a demo itinerary for {dest_name}. "
            f"Best season: {dest.get('best_season', 'Year-round')}. "
            f"Budget tip: Use local buses and street food to save significantly!"
        ),
        "intercity_transport_cost": intercity_cost_one_way,
        "accommodation_cost_per_night": acc_cost_per_night,
        "days": days,
        "budget_breakdown": budget_breakdown,
        "total_cost": subtotal + misc,
        "recommendations": [
            {
                "name": a.get("name"),
                "category": a.get("category"),
                "estimated_cost": a.get("cost", 0),
                "why_recommended": a.get("description", ""),
                "student_friendly": True,
                "is_free": a.get("is_free", False),
            }
            for a in attractions_sample
        ],
        "cost_saving_tips": [
            "Use shared autos or local buses instead of private taxis.",
            "Prefer street food and local dhabas over tourist restaurants.",
            "Visit free attractions (beaches, gardens, temples) in the morning.",
            "Book accommodation in advance for lower prices.",
            "Travel in a group – splitting accommodation costs saves significantly.",
        ],
    }


def _demo_optimize_budget(itinerary_data: dict, trip_data: dict) -> dict:
    """Generate a demo budget optimization response."""
    original_cost = itinerary_data.get("total_cost", 0)
    bb = itinerary_data.get("budget_breakdown", {})

    # Simulate 15-25% savings
    savings_pct = 0.20
    optimized_cost = round(original_cost * (1 - savings_pct))
    savings = original_cost - optimized_cost

    optimized_breakdown = {
        "intercity_transport": round(bb.get("intercity_transport", 0) * 0.85),
        "accommodation": round(bb.get("accommodation", 0) * 0.75),
        "food": round(bb.get("food", 0) * 0.80),
        "activities": round(bb.get("activities", 0) * 0.70),
        "local_transport": round(bb.get("local_transport", 0) * 0.80),
        "miscellaneous": round(bb.get("miscellaneous", 0) * 0.70),
    }

    return {
        "optimization_summary": (
            f"By switching to budget accommodation, using public transport, "
            f"eating at local dhabas, and replacing paid attractions with free ones, "
            f"you can save approximately ₹{savings:,.0f}."
        ),
        "original_cost": original_cost,
        "optimized_cost": optimized_cost,
        "estimated_savings": savings,
        "changes_made": [
            {"original": "Private taxi/cab", "optimized": "Local bus / shared auto", "saving": round(bb.get("local_transport", 0) * 0.20)},
            {"original": "Restaurant meals", "optimized": "Street food / local dhabas", "saving": round(bb.get("food", 0) * 0.20)},
            {"original": "Paid hotel room", "optimized": "Budget hostel / shared room", "saving": round(bb.get("accommodation", 0) * 0.25)},
            {"original": "Expensive paid attractions", "optimized": "Free / low-cost alternatives", "saving": round(bb.get("activities", 0) * 0.30)},
        ],
        "optimized_budget_breakdown": optimized_breakdown,
        "additional_tips": [
            "Book bus/train tickets 2-3 weeks in advance for 20-30% savings.",
            "Student ID cards often get discounts at museums and historical sites.",
            "Carry a reusable water bottle – buying bottled water adds up quickly.",
            "Walk between nearby attractions instead of taking transport.",
            "Check Google Maps for free walking tour options.",
        ],
    }


# ─────────────────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────────────────

def generate_itinerary(trip_data: dict) -> tuple[dict, bool]:
    """
    Generate a travel itinerary.

    Returns:
        (itinerary_dict, is_ai_generated)
        is_ai_generated is True when the real AI API was used.
    """
    if is_real_ai_available():
        prompt = build_itinerary_prompt(trip_data)
        result = _call_real_ai(prompt)
        if result:
            result["total_cost"] = sum(result.get("budget_breakdown", {}).values())
            return result, True
        # Fall through to demo on failure
        print("[AI Service] Real AI failed – falling back to demo mode.")

    return _demo_generate_itinerary(trip_data), False


def optimize_budget(itinerary_data: dict, trip_data: dict) -> tuple[dict, bool]:
    """
    Optimize the budget of an existing itinerary.

    Returns:
        (optimization_dict, is_ai_generated)
    """
    if is_real_ai_available():
        prompt = build_optimization_prompt(itinerary_data, trip_data)
        result = _call_real_ai(prompt)
        if result:
            return result, True
        print("[AI Service] Real AI optimization failed – falling back to demo.")

    return _demo_optimize_budget(itinerary_data, trip_data), False
