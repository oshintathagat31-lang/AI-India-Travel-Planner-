"""
Destination data for the AI Travel Planner.
Contains sample attractions, costs, coordinates, food, and transport info
for popular Indian travel destinations. Add more destinations freely.
"""

DESTINATIONS = {
    "Goa": {
        "state": "Goa",
        "country": "India",
        "coordinates": {"lat": 15.2993, "lon": 74.1240},
        "description": "India's beach paradise with sun, sand, Portuguese heritage and vibrant nightlife.",
        "best_season": "November – February",
        "tags": ["Beaches", "Nightlife", "Food", "Culture", "Nature"],
        "avg_daily_budget_inr": 1500,
        "currency": "INR",
        "attractions": [
            {"name": "Calangute Beach", "category": "Beaches", "cost": 0, "duration_hrs": 3,
             "lat": 15.5439, "lon": 73.7543, "description": "Most popular beach in Goa, great for sunbathing & water sports.", "is_free": True},
            {"name": "Baga Beach", "category": "Beaches", "cost": 0, "duration_hrs": 3,
             "lat": 15.5557, "lon": 73.7516, "description": "Lively beach famed for beach shacks and nightlife.", "is_free": True},
            {"name": "Anjuna Flea Market", "category": "Shopping", "cost": 0, "duration_hrs": 2,
             "lat": 15.5743, "lon": 73.7408, "description": "Wednesday flea market with clothes, jewellery, and handicrafts.", "is_free": True},
            {"name": "Dudhsagar Falls", "category": "Nature", "cost": 400, "duration_hrs": 6,
             "lat": 15.3143, "lon": 74.3144, "description": "Spectacular four-tiered waterfall on the Goa-Karnataka border.", "is_free": False},
            {"name": "Old Goa Churches", "category": "History", "cost": 0, "duration_hrs": 2,
             "lat": 15.5007, "lon": 73.9118, "description": "UNESCO-listed Baroque churches including Basilica of Bom Jesus.", "is_free": True},
            {"name": "Fort Aguada", "category": "History", "cost": 50, "duration_hrs": 2,
             "lat": 15.4941, "lon": 73.7736, "description": "17th-century Portuguese fort with panoramic sea views.", "is_free": False},
            {"name": "Palolem Beach", "category": "Beaches", "cost": 0, "duration_hrs": 3,
             "lat": 15.0100, "lon": 74.0232, "description": "Picturesque crescent-shaped beach in South Goa.", "is_free": True},
            {"name": "Spice Plantation Tour", "category": "Nature", "cost": 600, "duration_hrs": 3,
             "lat": 15.4109, "lon": 74.0117, "description": "Guided tour of organic spice farms with traditional Goan lunch.", "is_free": False},
        ],
        "food": [
            {"name": "Fish Curry Rice", "type": "Local", "avg_cost": 150, "category": "Non-vegetarian"},
            {"name": "Prawn Balchão", "type": "Local", "avg_cost": 250, "category": "Non-vegetarian"},
            {"name": "Bebinca (Dessert)", "type": "Local", "avg_cost": 80, "category": "Vegetarian"},
            {"name": "Veg Thali", "type": "Budget", "avg_cost": 120, "category": "Vegetarian"},
            {"name": "Café Coffee + Snacks", "type": "Café", "avg_cost": 100, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Party Hostel / Beach Hostel", "avg_cost_per_night": 500},
            "budget_hotel": {"name": "Budget Guest House", "avg_cost_per_night": 900},
            "homestay": {"name": "Local Homestay", "avg_cost_per_night": 800},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 2000},
        },
        "transport": {
            "auto_rickshaw_per_km": 15,
            "bus_per_trip": 30,
            "scooter_rental_per_day": 400,
            "taxi_per_km": 25,
        },
        "from_cities": {
            "Mumbai": {"bus": 800, "train": 600, "flight": 3500, "car": 1200, "duration_hrs": 12},
            "Pune": {"bus": 600, "train": 500, "flight": 3000, "car": 900, "duration_hrs": 10},
            "Nagpur": {"bus": 1200, "train": 900, "flight": 4500, "car": 2000, "duration_hrs": 20},
            "Bengaluru": {"bus": 700, "train": 600, "flight": 3000, "car": 1000, "duration_hrs": 11},
        },
    },
    "Manali": {
        "state": "Himachal Pradesh",
        "country": "India",
        "coordinates": {"lat": 32.2432, "lon": 77.1892},
        "description": "Himalayan hill station known for adventure sports, snow-capped peaks and serene valleys.",
        "best_season": "October – June",
        "tags": ["Adventure", "Nature", "Mountains", "Culture"],
        "avg_daily_budget_inr": 1800,
        "currency": "INR",
        "attractions": [
            {"name": "Rohtang Pass", "category": "Adventure", "cost": 550, "duration_hrs": 6,
             "lat": 32.3720, "lon": 77.2425, "description": "High mountain pass offering snow activities. Permit required.", "is_free": False},
            {"name": "Solang Valley", "category": "Adventure", "cost": 0, "duration_hrs": 4,
             "lat": 32.3175, "lon": 77.1534, "description": "Famous for skiing, paragliding, and zorbing. Scenic valley.", "is_free": True},
            {"name": "Hadimba Temple", "category": "Spiritual places", "cost": 0, "duration_hrs": 1,
             "lat": 32.2415, "lon": 77.1781, "description": "Ancient cave temple dedicated to goddess Hadimba amid cedar forest.", "is_free": True},
            {"name": "Old Manali", "category": "Culture", "cost": 0, "duration_hrs": 2,
             "lat": 32.2594, "lon": 77.1785, "description": "Charming old town with cafes, local shops and chill vibes.", "is_free": True},
            {"name": "Beas River Rafting", "category": "Adventure", "cost": 600, "duration_hrs": 3,
             "lat": 32.2316, "lon": 77.2018, "description": "White-water rafting on the Beas River.", "is_free": False},
            {"name": "Naggar Castle", "category": "History", "cost": 50, "duration_hrs": 2,
             "lat": 32.0987, "lon": 77.1683, "description": "Medieval castle-turned-hotel with mountain views and art gallery.", "is_free": False},
            {"name": "Manu Temple", "category": "Spiritual places", "cost": 0, "duration_hrs": 1,
             "lat": 32.2605, "lon": 77.1777, "description": "Only temple dedicated to sage Manu, perched on a hilltop.", "is_free": True},
        ],
        "food": [
            {"name": "Siddu (bread)", "type": "Local", "avg_cost": 80, "category": "Vegetarian"},
            {"name": "Trout Fish Curry", "type": "Local", "avg_cost": 300, "category": "Non-vegetarian"},
            {"name": "Thukpa (noodle soup)", "type": "Local", "avg_cost": 120, "category": "Vegetarian"},
            {"name": "Maggi + Tea", "type": "Budget", "avg_cost": 60, "category": "Vegetarian"},
            {"name": "Dal Makhani Thali", "type": "Budget", "avg_cost": 130, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Backpacker Hostel", "avg_cost_per_night": 400},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 800},
            "homestay": {"name": "Himachali Homestay", "avg_cost_per_night": 700},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 1800},
        },
        "transport": {
            "auto_rickshaw_per_km": 12,
            "bus_per_trip": 25,
            "scooter_rental_per_day": 500,
            "taxi_per_km": 20,
        },
        "from_cities": {
            "Delhi": {"bus": 700, "train": 600, "flight": 4000, "car": 1500, "duration_hrs": 14},
            "Chandigarh": {"bus": 400, "train": 0, "flight": 0, "car": 800, "duration_hrs": 7},
        },
    },
    "Rishikesh": {
        "state": "Uttarakhand",
        "country": "India",
        "coordinates": {"lat": 30.0869, "lon": 78.2676},
        "description": "Yoga capital of the world on the banks of the Ganges, famed for adventure and spirituality.",
        "best_season": "September – November, February – May",
        "tags": ["Spiritual places", "Adventure", "Nature", "Yoga", "Culture"],
        "avg_daily_budget_inr": 1200,
        "currency": "INR",
        "attractions": [
            {"name": "Laxman Jhula", "category": "Culture", "cost": 0, "duration_hrs": 1,
             "lat": 30.1200, "lon": 78.3221, "description": "Iconic suspension bridge over the Ganges with great views.", "is_free": True},
            {"name": "Ganga Aarti at Triveni Ghat", "category": "Spiritual places", "cost": 0, "duration_hrs": 1,
             "lat": 30.0869, "lon": 78.2997, "description": "Mesmerising evening fire ritual on the Ganges – a must-see.", "is_free": True},
            {"name": "Rafting on Ganges", "category": "Adventure", "cost": 700, "duration_hrs": 4,
             "lat": 30.1243, "lon": 78.3187, "description": "Thrilling white-water rafting on Grade 2–4 rapids.", "is_free": False},
            {"name": "Neer Garh Waterfall", "category": "Nature", "cost": 50, "duration_hrs": 2,
             "lat": 30.1162, "lon": 78.3062, "description": "Scenic waterfall reachable by an easy 1.5 km trek.", "is_free": False},
            {"name": "Beatles Ashram", "category": "History", "cost": 150, "duration_hrs": 2,
             "lat": 30.0992, "lon": 78.3108, "description": "Famous abandoned ashram where the Beatles meditated in 1968.", "is_free": False},
            {"name": "Bungee Jumping", "category": "Adventure", "cost": 3500, "duration_hrs": 2,
             "lat": 30.1095, "lon": 78.3050, "description": "India's highest bungee jump at 83 metres.", "is_free": False},
        ],
        "food": [
            {"name": "Aloo Puri", "type": "Local", "avg_cost": 70, "category": "Vegetarian"},
            {"name": "Satvik Thali", "type": "Ashram", "avg_cost": 80, "category": "Vegetarian"},
            {"name": "Fresh Fruit Juice", "type": "Café", "avg_cost": 50, "category": "Vegan"},
            {"name": "Café Meal (backpacker)", "type": "Budget", "avg_cost": 120, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Yoga Hostel", "avg_cost_per_night": 350},
            "budget_hotel": {"name": "Guesthouse near Ghats", "avg_cost_per_night": 600},
            "homestay": {"name": "Local Homestay", "avg_cost_per_night": 500},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 1400},
        },
        "transport": {
            "auto_rickshaw_per_km": 10,
            "bus_per_trip": 20,
            "scooter_rental_per_day": 350,
            "taxi_per_km": 18,
        },
        "from_cities": {
            "Delhi": {"bus": 400, "train": 350, "flight": 0, "car": 700, "duration_hrs": 6},
            "Dehradun": {"bus": 60, "train": 50, "flight": 0, "car": 150, "duration_hrs": 1},
        },
    },
    "Jaipur": {
        "state": "Rajasthan",
        "country": "India",
        "coordinates": {"lat": 26.9124, "lon": 75.7873},
        "description": "The Pink City – a royal blend of forts, palaces, colorful bazaars and Rajput heritage.",
        "best_season": "October – March",
        "tags": ["History", "Culture", "Shopping", "Photography", "Architecture"],
        "avg_daily_budget_inr": 1400,
        "currency": "INR",
        "attractions": [
            {"name": "Amber Fort", "category": "History", "cost": 100, "duration_hrs": 3,
             "lat": 26.9855, "lon": 75.8513, "description": "Majestic hilltop fort with grand palaces and stunning views.", "is_free": False},
            {"name": "Hawa Mahal", "category": "History", "cost": 50, "duration_hrs": 1,
             "lat": 26.9239, "lon": 75.8267, "description": "Iconic 'Palace of Winds' with 953 intricate windows.", "is_free": False},
            {"name": "City Palace", "category": "History", "cost": 150, "duration_hrs": 2,
             "lat": 26.9258, "lon": 75.8237, "description": "Royal palace complex with museums, courtyards and galleries.", "is_free": False},
            {"name": "Jantar Mantar", "category": "History", "cost": 50, "duration_hrs": 1,
             "lat": 26.9246, "lon": 75.8242, "description": "UNESCO-listed astronomical observatory built in 18th century.", "is_free": False},
            {"name": "Nahargarh Fort", "category": "History", "cost": 50, "duration_hrs": 2,
             "lat": 26.9437, "lon": 75.8143, "description": "Sunset views of Jaipur city from this hillside fort.", "is_free": False},
            {"name": "Johari Bazaar", "category": "Shopping", "cost": 0, "duration_hrs": 2,
             "lat": 26.9211, "lon": 75.8221, "description": "Famous street market for gems, jewellery and handicrafts.", "is_free": True},
        ],
        "food": [
            {"name": "Dal Baati Churma", "type": "Local", "avg_cost": 150, "category": "Vegetarian"},
            {"name": "Kachori (street)", "type": "Street Food", "avg_cost": 30, "category": "Vegetarian"},
            {"name": "Lassi", "type": "Street Food", "avg_cost": 40, "category": "Vegetarian"},
            {"name": "Thali (restaurant)", "type": "Budget", "avg_cost": 120, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Budget Hostel", "avg_cost_per_night": 400},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 700},
            "homestay": {"name": "Rajasthani Homestay", "avg_cost_per_night": 600},
            "hotel": {"name": "Heritage Hotel", "avg_cost_per_night": 2000},
        },
        "transport": {
            "auto_rickshaw_per_km": 12,
            "bus_per_trip": 25,
            "scooter_rental_per_day": 300,
            "taxi_per_km": 20,
        },
        "from_cities": {
            "Delhi": {"bus": 350, "train": 250, "flight": 2500, "car": 700, "duration_hrs": 5},
            "Agra": {"bus": 200, "train": 180, "flight": 0, "car": 400, "duration_hrs": 4},
        },
    },
    "Mumbai": {
        "state": "Maharashtra",
        "country": "India",
        "coordinates": {"lat": 19.0760, "lon": 72.8777},
        "description": "India's financial capital — a city of dreams, street food, sea faces and Bollywood.",
        "best_season": "November – February",
        "tags": ["Culture", "Food", "Nightlife", "Shopping", "Local experiences"],
        "avg_daily_budget_inr": 1800,
        "currency": "INR",
        "attractions": [
            {"name": "Gateway of India", "category": "History", "cost": 0, "duration_hrs": 1,
             "lat": 18.9220, "lon": 72.8347, "description": "Iconic 1924 archway overlooking the Arabian Sea.", "is_free": True},
            {"name": "Marine Drive", "category": "Nature", "cost": 0, "duration_hrs": 2,
             "lat": 18.9442, "lon": 72.8237, "description": "3.6 km promenade known as 'Queen's Necklace' at night.", "is_free": True},
            {"name": "Elephanta Caves", "category": "History", "cost": 40, "duration_hrs": 4,
             "lat": 18.9633, "lon": 72.9315, "description": "UNESCO-listed rock-cut caves with ancient Shiva sculptures.", "is_free": False},
            {"name": "Chhatrapati Shivaji Terminus", "category": "History", "cost": 0, "duration_hrs": 1,
             "lat": 18.9400, "lon": 72.8347, "description": "Stunning UNESCO-listed Victorian Gothic railway station.", "is_free": True},
            {"name": "Dharavi Slum Tour", "category": "Local experiences", "cost": 400, "duration_hrs": 2,
             "lat": 19.0418, "lon": 72.8548, "description": "Educational tour of Asia's largest slum and its cottage industries.", "is_free": False},
            {"name": "Bandra Bandstand", "category": "Culture", "cost": 0, "duration_hrs": 2,
             "lat": 19.0487, "lon": 72.8193, "description": "Promenade near sea-link with sea views, cafes and street art.", "is_free": True},
        ],
        "food": [
            {"name": "Vada Pav (street)", "type": "Street Food", "avg_cost": 20, "category": "Vegetarian"},
            {"name": "Pav Bhaji", "type": "Street Food", "avg_cost": 80, "category": "Vegetarian"},
            {"name": "Seafood Thali", "type": "Local", "avg_cost": 250, "category": "Non-vegetarian"},
            {"name": "South Indian (Udipi)", "type": "Budget", "avg_cost": 100, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Budget Hostel", "avg_cost_per_night": 600},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 1200},
            "homestay": {"name": "Mumbai Homestay", "avg_cost_per_night": 1000},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 2500},
        },
        "transport": {
            "auto_rickshaw_per_km": 15,
            "bus_per_trip": 15,
            "scooter_rental_per_day": 0,
            "taxi_per_km": 22,
        },
        "from_cities": {
            "Pune": {"bus": 300, "train": 250, "flight": 2500, "car": 500, "duration_hrs": 3},
            "Nagpur": {"bus": 900, "train": 700, "flight": 3500, "car": 1500, "duration_hrs": 14},
            "Goa": {"bus": 800, "train": 600, "flight": 3500, "car": 1200, "duration_hrs": 12},
        },
    },
    "Delhi": {
        "state": "Delhi",
        "country": "India",
        "coordinates": {"lat": 28.6139, "lon": 77.2090},
        "description": "India's capital with Mughal monuments, street food, vibrant markets and colonial heritage.",
        "best_season": "October – March",
        "tags": ["History", "Culture", "Food", "Shopping", "Museums"],
        "avg_daily_budget_inr": 1500,
        "currency": "INR",
        "attractions": [
            {"name": "Red Fort", "category": "History", "cost": 35, "duration_hrs": 2,
             "lat": 28.6562, "lon": 77.2410, "description": "Magnificent 17th-century Mughal fort on the banks of Yamuna.", "is_free": False},
            {"name": "India Gate", "category": "History", "cost": 0, "duration_hrs": 1,
             "lat": 28.6129, "lon": 77.2295, "description": "War memorial and iconic landmark at the heart of Delhi.", "is_free": True},
            {"name": "Qutub Minar", "category": "History", "cost": 30, "duration_hrs": 2,
             "lat": 28.5245, "lon": 77.1855, "description": "UNESCO-listed 73 m tall minaret built in 1193.", "is_free": False},
            {"name": "Humayun's Tomb", "category": "History", "cost": 35, "duration_hrs": 2,
             "lat": 28.5933, "lon": 77.2507, "description": "UNESCO-listed Mughal tomb that inspired the Taj Mahal.", "is_free": False},
            {"name": "Chandni Chowk", "category": "Shopping", "cost": 0, "duration_hrs": 3,
             "lat": 28.6505, "lon": 77.2303, "description": "One of India's oldest and busiest markets – great for street food.", "is_free": True},
            {"name": "Lotus Temple", "category": "Spiritual places", "cost": 0, "duration_hrs": 1,
             "lat": 28.5535, "lon": 77.2588, "description": "Beautiful Bahai house of worship open to all religions.", "is_free": True},
        ],
        "food": [
            {"name": "Chole Bhature (street)", "type": "Street Food", "avg_cost": 60, "category": "Vegetarian"},
            {"name": "Paranthe Wali Gali", "type": "Street Food", "avg_cost": 80, "category": "Vegetarian"},
            {"name": "Butter Chicken", "type": "Local", "avg_cost": 220, "category": "Non-vegetarian"},
            {"name": "Budget Thali", "type": "Budget", "avg_cost": 100, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Budget Hostel (Paharganj)", "avg_cost_per_night": 400},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 800},
            "homestay": {"name": "Delhi Homestay", "avg_cost_per_night": 700},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 2000},
        },
        "transport": {
            "auto_rickshaw_per_km": 12,
            "bus_per_trip": 20,
            "scooter_rental_per_day": 0,
            "taxi_per_km": 18,
        },
        "from_cities": {
            "Jaipur": {"bus": 350, "train": 250, "flight": 2500, "car": 700, "duration_hrs": 5},
            "Agra": {"bus": 250, "train": 200, "flight": 0, "car": 500, "duration_hrs": 3},
            "Manali": {"bus": 700, "train": 600, "flight": 4000, "car": 1500, "duration_hrs": 14},
        },
    },
    "Pune": {
        "state": "Maharashtra",
        "country": "India",
        "coordinates": {"lat": 18.5204, "lon": 73.8567},
        "description": "Oxford of the East – a young, vibrant city famous for education, culture and pleasant weather.",
        "best_season": "October – February",
        "tags": ["Culture", "History", "Food", "Local experiences"],
        "avg_daily_budget_inr": 1300,
        "currency": "INR",
        "attractions": [
            {"name": "Shaniwar Wada", "category": "History", "cost": 25, "duration_hrs": 2,
             "lat": 18.5195, "lon": 73.8553, "description": "18th-century fortification of the Peshwa Maratha rulers.", "is_free": False},
            {"name": "Aga Khan Palace", "category": "History", "cost": 25, "duration_hrs": 2,
             "lat": 18.5524, "lon": 73.9013, "description": "Historic palace where Gandhi was imprisoned; now a museum.", "is_free": False},
            {"name": "Sinhagad Fort", "category": "Adventure", "cost": 0, "duration_hrs": 4,
             "lat": 18.3663, "lon": 73.7550, "description": "Hilltop fort 30 km from Pune with trekking and city views.", "is_free": True},
            {"name": "Osho Ashram", "category": "Spiritual places", "cost": 200, "duration_hrs": 2,
             "lat": 18.5352, "lon": 73.8999, "description": "World-famous meditation and wellness centre.", "is_free": False},
            {"name": "FC Road / Koregaon Park", "category": "Local experiences", "cost": 0, "duration_hrs": 2,
             "lat": 18.5362, "lon": 73.8930, "description": "Cafes, bookshops and cultural hotspots popular with students.", "is_free": True},
        ],
        "food": [
            {"name": "Misal Pav", "type": "Local", "avg_cost": 60, "category": "Vegetarian"},
            {"name": "Vada Pav", "type": "Street Food", "avg_cost": 20, "category": "Vegetarian"},
            {"name": "Budget Thali", "type": "Budget", "avg_cost": 100, "category": "Vegetarian"},
            {"name": "Bun Maska + Chai (Irani Café)", "type": "Café", "avg_cost": 50, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Student Hostel", "avg_cost_per_night": 400},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 700},
            "homestay": {"name": "Local Homestay", "avg_cost_per_night": 600},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 1800},
        },
        "transport": {
            "auto_rickshaw_per_km": 14,
            "bus_per_trip": 20,
            "scooter_rental_per_day": 300,
            "taxi_per_km": 18,
        },
        "from_cities": {
            "Mumbai": {"bus": 300, "train": 250, "flight": 2500, "car": 500, "duration_hrs": 3},
            "Nagpur": {"bus": 700, "train": 600, "flight": 3000, "car": 1200, "duration_hrs": 12},
        },
    },
    "Bengaluru": {
        "state": "Karnataka",
        "country": "India",
        "coordinates": {"lat": 12.9716, "lon": 77.5946},
        "description": "India's Silicon Valley – a cosmopolitan city with gardens, microbreweries and a rich cultural scene.",
        "best_season": "October – February",
        "tags": ["Culture", "Food", "Local experiences", "Nature", "Nightlife"],
        "avg_daily_budget_inr": 1500,
        "currency": "INR",
        "attractions": [
            {"name": "Lalbagh Botanical Garden", "category": "Nature", "cost": 20, "duration_hrs": 2,
             "lat": 12.9496, "lon": 77.5843, "description": "240-acre garden with 1000+ plant species and a glass house.", "is_free": False},
            {"name": "Cubbon Park", "category": "Nature", "cost": 0, "duration_hrs": 2,
             "lat": 12.9763, "lon": 77.5929, "description": "Sprawling 300-acre green lung in the heart of the city.", "is_free": True},
            {"name": "Bangalore Palace", "category": "History", "cost": 230, "duration_hrs": 2,
             "lat": 13.0106, "lon": 77.5919, "description": "Tudor-style palace inspired by Windsor Castle.", "is_free": False},
            {"name": "ISKCON Temple Bengaluru", "category": "Spiritual places", "cost": 0, "duration_hrs": 2,
             "lat": 13.0099, "lon": 77.5510, "description": "Grand Hare Krishna temple – one of the largest ISKCON temples.", "is_free": True},
            {"name": "Commercial Street", "category": "Shopping", "cost": 0, "duration_hrs": 3,
             "lat": 12.9791, "lon": 77.6074, "description": "Bustling street with everything from silk saris to electronics.", "is_free": True},
        ],
        "food": [
            {"name": "Masala Dosa", "type": "Local", "avg_cost": 70, "category": "Vegetarian"},
            {"name": "Idli Vada Sambar", "type": "Local", "avg_cost": 50, "category": "Vegetarian"},
            {"name": "Biryani", "type": "Local", "avg_cost": 150, "category": "Non-vegetarian"},
            {"name": "Filter Coffee", "type": "Café", "avg_cost": 30, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Budget Hostel", "avg_cost_per_night": 500},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 900},
            "homestay": {"name": "Local Homestay", "avg_cost_per_night": 800},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 2200},
        },
        "transport": {
            "auto_rickshaw_per_km": 15,
            "bus_per_trip": 20,
            "scooter_rental_per_day": 0,
            "taxi_per_km": 20,
        },
        "from_cities": {
            "Mumbai": {"bus": 700, "train": 600, "flight": 3000, "car": 1200, "duration_hrs": 15},
            "Chennai": {"bus": 400, "train": 350, "flight": 2500, "car": 700, "duration_hrs": 6},
            "Hyderabad": {"bus": 500, "train": 400, "flight": 2500, "car": 800, "duration_hrs": 10},
        },
    },
    "Hyderabad": {
        "state": "Telangana",
        "country": "India",
        "coordinates": {"lat": 17.3850, "lon": 78.4867},
        "description": "City of Nizams – famous for biryani, pearls, grand mosques and a booming tech scene.",
        "best_season": "October – February",
        "tags": ["History", "Food", "Culture", "Shopping"],
        "avg_daily_budget_inr": 1300,
        "currency": "INR",
        "attractions": [
            {"name": "Charminar", "category": "History", "cost": 25, "duration_hrs": 1,
             "lat": 17.3616, "lon": 78.4747, "description": "Iconic 16th-century mosque and monument in the old city.", "is_free": False},
            {"name": "Golconda Fort", "category": "History", "cost": 15, "duration_hrs": 3,
             "lat": 17.3833, "lon": 78.4011, "description": "Magnificent ruined fort with impressive acoustics and architecture.", "is_free": False},
            {"name": "Hussain Sagar Lake", "category": "Nature", "cost": 0, "duration_hrs": 1,
             "lat": 17.4239, "lon": 78.4738, "description": "Heart-shaped lake with a large Buddha statue on an island.", "is_free": True},
            {"name": "Salar Jung Museum", "category": "Museums", "cost": 20, "duration_hrs": 3,
             "lat": 17.3711, "lon": 78.4804, "description": "One of India's largest museums with a vast art and antique collection.", "is_free": False},
            {"name": "Laad Bazaar", "category": "Shopping", "cost": 0, "duration_hrs": 2,
             "lat": 17.3613, "lon": 78.4727, "description": "Famous bangle market near Charminar.", "is_free": True},
        ],
        "food": [
            {"name": "Hyderabadi Biryani", "type": "Local", "avg_cost": 180, "category": "Non-vegetarian"},
            {"name": "Haleem", "type": "Local", "avg_cost": 150, "category": "Non-vegetarian"},
            {"name": "Irani Chai + Osmania Biscuits", "type": "Café", "avg_cost": 40, "category": "Vegetarian"},
            {"name": "Budget Thali", "type": "Budget", "avg_cost": 100, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Budget Hostel", "avg_cost_per_night": 400},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 700},
            "homestay": {"name": "Local Homestay", "avg_cost_per_night": 600},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 1800},
        },
        "transport": {
            "auto_rickshaw_per_km": 12,
            "bus_per_trip": 20,
            "scooter_rental_per_day": 0,
            "taxi_per_km": 18,
        },
        "from_cities": {
            "Mumbai": {"bus": 800, "train": 700, "flight": 3000, "car": 1300, "duration_hrs": 14},
            "Bengaluru": {"bus": 500, "train": 400, "flight": 2500, "car": 800, "duration_hrs": 10},
        },
    },
    "Udaipur": {
        "state": "Rajasthan",
        "country": "India",
        "coordinates": {"lat": 24.5854, "lon": 73.7125},
        "description": "City of Lakes – one of India's most romantic and picturesque cities with royal palaces.",
        "best_season": "September – March",
        "tags": ["History", "Culture", "Photography", "Nature", "Spiritual places"],
        "avg_daily_budget_inr": 1400,
        "currency": "INR",
        "attractions": [
            {"name": "City Palace", "category": "History", "cost": 300, "duration_hrs": 3,
             "lat": 24.5763, "lon": 73.6832, "description": "Sprawling palace complex overlooking Lake Pichola.", "is_free": False},
            {"name": "Lake Pichola Boat Ride", "category": "Nature", "cost": 400, "duration_hrs": 1,
             "lat": 24.5710, "lon": 73.6820, "description": "Scenic boat ride on the legendary lake with island palaces.", "is_free": False},
            {"name": "Saheliyon Ki Bari", "category": "Nature", "cost": 15, "duration_hrs": 1,
             "lat": 24.5914, "lon": 73.6829, "description": "Beautiful garden of 'Maidens' with fountains and kiosks.", "is_free": False},
            {"name": "Jagdish Temple", "category": "Spiritual places", "cost": 0, "duration_hrs": 1,
             "lat": 24.5785, "lon": 73.6830, "description": "16th-century temple with beautiful architecture and carvings.", "is_free": True},
            {"name": "Fateh Sagar Lake", "category": "Nature", "cost": 0, "duration_hrs": 2,
             "lat": 24.5975, "lon": 73.6768, "description": "Artificial lake with an island garden – ideal for sunsets.", "is_free": True},
        ],
        "food": [
            {"name": "Dal Baati Churma", "type": "Local", "avg_cost": 150, "category": "Vegetarian"},
            {"name": "Gatte ki Sabzi Thali", "type": "Local", "avg_cost": 130, "category": "Vegetarian"},
            {"name": "Lassi", "type": "Street Food", "avg_cost": 40, "category": "Vegetarian"},
            {"name": "Rooftop Café Meal", "type": "Café", "avg_cost": 200, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Backpacker Hostel", "avg_cost_per_night": 350},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 700},
            "homestay": {"name": "Rajasthani Homestay", "avg_cost_per_night": 600},
            "hotel": {"name": "Heritage Hotel", "avg_cost_per_night": 2500},
        },
        "transport": {
            "auto_rickshaw_per_km": 12,
            "bus_per_trip": 20,
            "scooter_rental_per_day": 300,
            "taxi_per_km": 18,
        },
        "from_cities": {
            "Jaipur": {"bus": 400, "train": 350, "flight": 0, "car": 700, "duration_hrs": 6},
            "Delhi": {"bus": 600, "train": 500, "flight": 3000, "car": 1000, "duration_hrs": 10},
        },
    },
    "Nagpur": {
        "state": "Maharashtra",
        "country": "India",
        "coordinates": {"lat": 21.1458, "lon": 79.0882},
        "description": "Orange City at the geographical centre of India – gateway to central Indian wildlife and history.",
        "best_season": "October – February",
        "tags": ["Wildlife", "Nature", "History", "Food"],
        "avg_daily_budget_inr": 1100,
        "currency": "INR",
        "attractions": [
            {"name": "Tadoba Tiger Reserve", "category": "Wildlife", "cost": 1500, "duration_hrs": 8,
             "lat": 20.2126, "lon": 79.4143, "description": "One of India's best tiger reserves with high tiger sighting probability.", "is_free": False},
            {"name": "Deekshabhoomi", "category": "Spiritual places", "cost": 0, "duration_hrs": 2,
             "lat": 21.1397, "lon": 79.0600, "description": "Sacred Buddhist monument where Dr Ambedkar embraced Buddhism.", "is_free": True},
            {"name": "Sitabuldi Fort", "category": "History", "cost": 10, "duration_hrs": 1,
             "lat": 21.1512, "lon": 79.0824, "description": "British-era fort in the heart of Nagpur city.", "is_free": False},
            {"name": "Ambazari Lake & Garden", "category": "Nature", "cost": 0, "duration_hrs": 2,
             "lat": 21.1274, "lon": 79.0389, "description": "Picturesque lake ideal for evening walks and picnics.", "is_free": True},
            {"name": "Zero Mile Stone", "category": "History", "cost": 0, "duration_hrs": 0.5,
             "lat": 21.1514, "lon": 79.0834, "description": "Geographic centre of India – a unique landmark.", "is_free": True},
        ],
        "food": [
            {"name": "Saoji Chicken Curry", "type": "Local", "avg_cost": 180, "category": "Non-vegetarian"},
            {"name": "Tarri Poha", "type": "Local", "avg_cost": 40, "category": "Vegetarian"},
            {"name": "Orange Barfi", "type": "Sweet", "avg_cost": 30, "category": "Vegetarian"},
            {"name": "Budget Thali", "type": "Budget", "avg_cost": 80, "category": "Vegetarian"},
        ],
        "accommodation": {
            "hostel": {"name": "Budget Hostel", "avg_cost_per_night": 300},
            "budget_hotel": {"name": "Budget Hotel", "avg_cost_per_night": 600},
            "homestay": {"name": "Local Homestay", "avg_cost_per_night": 500},
            "hotel": {"name": "Mid-range Hotel", "avg_cost_per_night": 1500},
        },
        "transport": {
            "auto_rickshaw_per_km": 12,
            "bus_per_trip": 20,
            "scooter_rental_per_day": 300,
            "taxi_per_km": 15,
        },
        "from_cities": {
            "Mumbai": {"bus": 900, "train": 700, "flight": 3500, "car": 1500, "duration_hrs": 14},
            "Pune": {"bus": 700, "train": 600, "flight": 3000, "car": 1200, "duration_hrs": 12},
            "Goa": {"bus": 1200, "train": 900, "flight": 4500, "car": 2000, "duration_hrs": 20},
            "Hyderabad": {"bus": 600, "train": 500, "flight": 3000, "car": 900, "duration_hrs": 10},
        },
    },
}

# List of all available cities for UI dropdowns
AVAILABLE_CITIES = sorted(DESTINATIONS.keys())

# All origin cities (includes destinations + other common departure points)
ALL_CITIES = sorted(set(AVAILABLE_CITIES + [
    "Agra", "Ahmedabad", "Amritsar", "Chandigarh", "Chennai",
    "Dehradun", "Indore", "Kochi", "Kolkata", "Lucknow",
    "Surat", "Vadodara", "Varanasi", "Visakhapatnam"
]))


def get_destination(name: str) -> dict | None:
    """Return destination data by name (case-insensitive). Returns None if not found."""
    for key, data in DESTINATIONS.items():
        if key.lower() == name.lower():
            return {**data, "name": key}
    return None


def get_attractions_by_interest(destination: str, interests: list[str]) -> list[dict]:
    """Filter and return attractions matching the given interests for a destination."""
    dest = get_destination(destination)
    if not dest:
        return []
    matched = []
    for attr in dest.get("attractions", []):
        if attr["category"] in interests or not interests:
            matched.append(attr)
    return matched if matched else dest.get("attractions", [])


def get_intercity_cost(origin: str, destination: str, transport_mode: str) -> int:
    """Return one-way cost for intercity travel. Returns a rough estimate if not found."""
    dest_data = get_destination(destination)
    if dest_data:
        from_cities = dest_data.get("from_cities", {})
        for city, costs in from_cities.items():
            if city.lower() == origin.lower():
                mode_key = transport_mode.lower().replace(" ", "_")
                # map common labels to data keys
                mapping = {"bus": "bus", "train": "train", "flight": "flight",
                           "car": "car", "cab": "car", "any": "bus", "public transport": "bus"}
                key = mapping.get(mode_key, "bus")
                return costs.get(key, costs.get("bus", 800))
    # Default fallback estimate
    return 800
