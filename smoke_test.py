"""Quick smoke test — run with: python smoke_test.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

import ai_service
import budget_service
import database
import map_service
import travel_service
import utils
from data.destinations import AVAILABLE_CITIES, get_destination

# Check destination data
dest = get_destination('Goa')
assert dest is not None, "Goa not found"
print(f"[OK] Destinations loaded: {len(AVAILABLE_CITIES)}")

# Check demo itinerary generation
itin, is_ai = ai_service.generate_itinerary({
    'origin': 'Nagpur', 'destination': 'Goa',
    'start_date': '2025-12-01', 'end_date': '2025-12-03',
    'num_days': 3, 'num_travelers': 2,
    'total_budget': 15000, 'daily_budget': 2000,
    'budget_per_person': 7500,
    'transport_mode': 'Bus', 'accommodation_type': 'Budget Hotel',
    'interests': ['Beaches', 'Nature'], 'food_preference': 'Vegetarian',
    'travel_style': 'Budget-friendly',
})
assert 'days' in itin and len(itin['days']) == 3, "Day count wrong"
assert 'budget_breakdown' in itin, "No budget breakdown"
assert is_ai == False, "Should be demo mode"
print(f"[OK] Demo itinerary generated ({len(itin['days'])} days)")

# Check budget summary
summary = budget_service.calculate_budget_summary(
    itin, {'total_budget': 15000, 'num_travelers': 2, 'num_days': 3}
)
assert summary['total_cost'] > 0
assert 'is_within_budget' in summary
print(f"[OK] Budget summary: total={summary['total_cost']:.0f} budget={summary['total_budget']:.0f}")

# Check budget optimization
opt, opt_is_ai = ai_service.optimize_budget(
    itin, {'destination': 'Goa', 'num_days': 3, 'num_travelers': 2, 'total_budget': 15000,
           'transport_mode': 'Bus', 'accommodation_type': 'Budget Hotel'}
)
assert opt['estimated_savings'] > 0
print(f"[OK] Budget optimization: saves {opt['estimated_savings']:.0f}")

# Check map markers
markers = travel_service.extract_map_markers(itin, 'Goa')
assert len(markers) > 0
print(f"[OK] Map markers extracted: {len(markers)}")

# Check database
database.init_db()
trip_id = database.save_trip(
    'Goa', 'Nagpur', '2025-12-01', '2025-12-03',
    2, 15000, ['Beaches'], {}, itin, summary['total_cost']
)
assert trip_id > 0
saved = database.get_trip_by_id(trip_id)
assert saved is not None
trips = database.get_all_trips()
assert len(trips) >= 1
database.delete_trip(trip_id)
print(f"[OK] Database: save/load/delete works")

# Check utils
assert "15,000" in utils.format_inr(15000)
assert utils.format_inr(0) == "\u20b90"
assert utils.num_days_from_dates("2025-12-01", "2025-12-03") == 3
print("[OK] Utils formatting works")

print()
print("=" * 45)
print("  ALL SMOKE TESTS PASSED — app is ready!")
print("  Run: streamlit run app.py")
print("=" * 45)
