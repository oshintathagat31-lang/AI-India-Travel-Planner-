"""
Data models (Python dataclasses) for the AI Travel Planner.
These are plain data containers — no ORM, no external dependencies.
"""

from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class TripRequest:
    """Everything the student fills in on the planning form."""
    origin: str
    destination: str
    start_date: date
    end_date: date
    num_travelers: int
    total_budget: float           # INR, total for the group
    daily_budget: float           # INR, preferred max per day (group)
    transport_mode: str           # Bus / Train / Flight / Car / Any
    accommodation_type: str       # Hostel / Budget Hotel / Homestay / Hotel / Any
    interests: list[str] = field(default_factory=list)
    food_preference: str = "No preference"
    travel_style: str = "Budget-friendly"

    @property
    def num_days(self) -> int:
        delta = self.end_date - self.start_date
        return max(1, delta.days + 1)

    @property
    def budget_per_person(self) -> float:
        return self.total_budget / max(1, self.num_travelers)


@dataclass
class DayActivity:
    """A single activity slot within a day."""
    slot: str               # Morning / Afternoon / Evening
    name: str
    description: str
    category: str
    cost: float             # per person
    duration_hrs: float
    lat: Optional[float] = None
    lon: Optional[float] = None
    travel_time_mins: int = 0
    distance_km: float = 0.0
    reason: str = ""
    is_free: bool = False


@dataclass
class DayPlan:
    """A single day in the itinerary."""
    day_number: int
    date: date
    morning: Optional[DayActivity] = None
    afternoon: Optional[DayActivity] = None
    evening: Optional[DayActivity] = None
    food_recommendation: str = ""
    food_cost: float = 0.0          # per person, for the day
    local_transport_cost: float = 0.0   # per person, for the day
    notes: str = ""

    @property
    def activity_cost(self) -> float:
        total = 0.0
        for slot in [self.morning, self.afternoon, self.evening]:
            if slot:
                total += slot.cost
        return total

    @property
    def total_day_cost(self) -> float:
        return self.activity_cost + self.food_cost + self.local_transport_cost


@dataclass
class BudgetBreakdown:
    """Budget summary for the whole trip."""
    intercity_transport: float = 0.0
    accommodation: float = 0.0
    food: float = 0.0
    activities: float = 0.0
    local_transport: float = 0.0
    miscellaneous: float = 0.0

    @property
    def total(self) -> float:
        return (self.intercity_transport + self.accommodation + self.food +
                self.activities + self.local_transport + self.miscellaneous)

    def as_dict(self) -> dict:
        return {
            "Intercity Transport": self.intercity_transport,
            "Accommodation": self.accommodation,
            "Food": self.food,
            "Activities": self.activities,
            "Local Transport": self.local_transport,
            "Miscellaneous": self.miscellaneous,
        }


@dataclass
class Itinerary:
    """Complete trip itinerary returned by the AI or fallback service."""
    trip_request: TripRequest
    days: list[DayPlan] = field(default_factory=list)
    budget: BudgetBreakdown = field(default_factory=BudgetBreakdown)
    recommendations: list[dict] = field(default_factory=list)
    ai_notes: str = ""
    is_ai_generated: bool = False
    optimized: bool = False

    @property
    def total_cost(self) -> float:
        return self.budget.total

    @property
    def cost_per_person(self) -> float:
        return self.total_cost / max(1, self.trip_request.num_travelers)

    @property
    def remaining_budget(self) -> float:
        return self.trip_request.total_budget - self.total_cost

    @property
    def is_within_budget(self) -> bool:
        return self.remaining_budget >= 0


@dataclass
class SavedTrip:
    """Row stored in SQLite."""
    id: Optional[int]
    destination: str
    origin: str
    start_date: str
    end_date: str
    num_travelers: int
    total_budget: float
    interests: str          # JSON-encoded list
    preferences: str        # JSON-encoded dict
    itinerary_json: str     # Full Itinerary serialised as JSON
    estimated_cost: float
    created_at: str
