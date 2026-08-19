# ✈️ AI Travel Planner for Students

> **Plan smarter. Travel better. Stay within your student budget.**

An AI-powered travel planning application built with Python and Streamlit. Designed specifically for Indian students, it generates personalized, budget-conscious day-by-day itineraries using Generative AI, interactive maps, and smart budget optimization.

---

## 📸 Screenshots

> *Add screenshots here after running the application.*
>
> Suggested screenshots:
> - Home page hero section
> - Trip planning form
> - Generated AI itinerary (day-by-day cards)
> - Budget dashboard with Plotly charts
> - Interactive OpenStreetMap
> - Saved trips page

---

## 🎯 Problem Statement

Students planning trips face two major challenges:

1. **Limited budgets** — generic travel apps don't respect tight financial constraints.
2. **Generic recommendations** — suggestions rarely reflect personal interests or travel style.

This application solves both by combining **Generative AI** with a **structured student-focused travel system** to create itineraries that are genuinely personalized and financially practical.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 **Generative AI Itinerary** | Real AI (Google Gemini / OpenAI) generates a personalized day-by-day trip plan |
| 💰 **Budget Dashboard** | Tracks intercity transport, accommodation, food, activities, local transport and miscellaneous expenses |
| ⚡ **Budget Optimizer** | One-click AI analysis to reduce trip cost with specific cheaper alternatives |
| 🗺️ **Interactive Map** | OpenStreetMap + Folium map showing all recommended attractions colour-coded by day |
| 📅 **Day-by-Day Itinerary** | Morning / Afternoon / Evening activities with costs, durations, and AI reasoning |
| ⭐ **Smart Recommendations** | Filtered, student-friendly attraction and food recommendations |
| 💾 **Saved Trips** | SQLite database to save, view, reload and delete trips |
| 🔧 **Demo Mode** | Fully functional without any API key — ideal for development and presentation |
| 📊 **Plotly Charts** | Pie chart, bar chart, and comparison charts for budget visualization |

---

## 🧱 Technology Stack

| Technology | Purpose |
|---|---|
| **Python 3.10+** | Primary programming language |
| **Streamlit** | Complete web interface — single command launch |
| **Google Generative AI (Gemini) / OpenAI** | Generative AI for personalized itinerary creation |
| **SQLite** | Local database for saved trips (via Python's built-in `sqlite3`) |
| **Folium + OpenStreetMap** | Interactive maps with attraction markers |
| **Plotly** | Budget pie charts, bar charts, and comparison visualizations |
| **pandas** | Budget table display |
| **python-dotenv** | Secure environment variable management |

---

## 📁 Project Architecture

```
AI-Travel-Planner/
│
├── app.py                  ← Main Streamlit application (all pages & UI)
├── ai_service.py           ← Generative AI integration + demo fallback
├── budget_service.py       ← Budget calculations, validation, chart data
├── travel_service.py       ← Trip validation, location helpers, map markers
├── map_service.py          ← Folium map builder
├── database.py             ← SQLite CRUD operations
├── models.py               ← Python dataclasses for type safety
├── utils.py                ← Formatting, serialisation, UI helpers
│
├── data/
│   └── destinations.py     ← Local dataset: 11 Indian cities with attractions,
│                             food, accommodation, transport, coordinates
│
├── database/
│   └── travel_planner.db   ← Auto-created SQLite database (git-ignored)
│
├── tests/
│   ├── test_budget.py      ← 40+ unit tests for budget_service
│   └── test_travel.py      ← 35+ unit tests for travel_service & destinations
│
├── requirements.txt        ← Python dependencies
├── .env.example            ← Environment variable template
├── .gitignore              ← Excludes .env, database, __pycache__, etc.
└── README.md               ← This file
```

### Module Responsibilities

**`app.py`** — The Streamlit application entry point. Contains all page renderers (Home, Plan, Itinerary, Budget, Map, Recommendations, Saved Trips) and the navigation router.

**`ai_service.py`** — The core AI module. Contains the prompt builder (`build_itinerary_prompt`), real AI callers for Google Gemini and OpenAI, and the local fallback generator (`_demo_generate_itinerary`). Also handles budget optimization requests.

**`budget_service.py`** — Pure calculation functions. Builds budget summaries, validates inputs, formats INR amounts, generates chart data, and compares original vs optimized budgets.

**`travel_service.py`** — Business logic for trip validation, coordinate distance calculations (Haversine formula), geographic grouping of attractions, map marker extraction, and recommendation assembly.

**`map_service.py`** — Builds Folium maps with colour-coded markers. Falls back gracefully if Folium is not installed.

**`database.py`** — All SQLite operations. Auto-initializes the database on first run. Provides `save_trip`, `get_all_trips`, `get_trip_by_id`, `delete_trip`, and `update_trip`.

**`models.py`** — Python dataclasses: `TripRequest`, `DayActivity`, `DayPlan`, `BudgetBreakdown`, `Itinerary`, `SavedTrip`. Used for documentation and type safety.

**`data/destinations.py`** — Static dataset for 11 Indian cities. Each city includes: description, coordinates, attractions (with lat/lon, cost, category), food recommendations, accommodation costs, local transport rates, and intercity travel costs.

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Travel-Planner.git
cd AI-Travel-Planner
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create your `.env` file

```bash
cp .env.example .env
```

### 6. Configure the AI API key (optional — the app works without one)

Open `.env` and fill in your API key:

```env
AI_PROVIDER=google
AI_API_KEY=your_actual_api_key_here
AI_MODEL=gemini-1.5-flash
AI_MODE=auto
```

> **Where to get an API key:**
> - Google Gemini (free tier available): https://aistudio.google.com/app/apikey
> - OpenAI: https://platform.openai.com/api-keys

### 7. Run the application

```bash
streamlit run app.py
```

The application will open at `http://localhost:8501` in your browser.

---

## 🔧 Demo Mode (No API Key Required)

When no API key is configured (or `AI_MODE=demo` is set in `.env`), the application automatically runs in **Demo Mode**.

Demo Mode uses a rich local dataset of Indian destinations to generate realistic, personalized itineraries without any external API calls.

**Demo Mode demonstrates all the same features:**
- ✅ Personalized day-by-day itinerary
- ✅ Budget calculation and breakdown
- ✅ Budget optimization
- ✅ Destination recommendations
- ✅ Interactive map
- ✅ Save/load trips

The application clearly displays which mode is active in the sidebar and on the itinerary page. Demo Mode is never falsely labeled as AI.

---

## 🤖 Generative AI Mode

When a valid API key is configured, the application sends a carefully engineered prompt to the AI model containing:
- Student's destination, dates, budget, and preferences
- Instructions to respect the budget strictly
- Instructions to group nearby attractions geographically
- Instructions to suggest free/low-cost alternatives
- Instructions to return structured JSON for display

The AI returns a structured JSON response that the application parses to display:
- Day-by-day activities (morning / afternoon / evening)
- Per-activity costs with reasoning
- Food recommendations and costs
- Budget breakdown across all categories
- Cost-saving tips

### Prompt Engineering

The prompts in `ai_service.py` follow these engineering principles:

1. **Structured output** — AI is instructed to return valid JSON, not prose.
2. **Budget awareness** — AI is explicitly told to respect the student's budget and warn when it is insufficient.
3. **Geographic grouping** — AI is asked to group nearby attractions together.
4. **Student-first** — All prompts emphasize free attractions, street food, and budget accommodation.
5. **Reasoning** — AI provides a reason for each recommendation.
6. **Fallback safety** — If the AI fails or returns malformed JSON, the app falls back to Demo Mode automatically.

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

The test suite covers:
- Budget calculations and edge cases (40+ tests)
- Trip validation logic
- Distance calculations (Haversine formula)
- Destination data integrity
- Recommendation filtering
- Map marker extraction

---

## 🌍 Supported Destinations

| City | State | Highlights |
|---|---|---|
| Goa | Goa | Beaches, Nightlife, Portuguese Heritage |
| Manali | Himachal Pradesh | Mountains, Snow, Adventure Sports |
| Rishikesh | Uttarakhand | Yoga, Rafting, Spiritual |
| Jaipur | Rajasthan | Forts, Palaces, Culture |
| Mumbai | Maharashtra | Marine Drive, Street Food, Bollywood |
| Delhi | Delhi | Mughal Heritage, Markets, History |
| Pune | Maharashtra | Forts, Cafes, Student Culture |
| Bengaluru | Karnataka | Gardens, Tech City, Food |
| Hyderabad | Telangana | Biryani, Charminar, Nizami Culture |
| Udaipur | Rajasthan | Lakes, City Palace, Romance |
| Nagpur | Maharashtra | Wildlife, Buddhist Heritage, Oranges |

New destinations can easily be added to `data/destinations.py`.

---

## 🔐 Security

- API keys are stored in `.env` (never in source code)
- `.env` is listed in `.gitignore` (never committed)
- `.env.example` contains only placeholder values
- No secrets are stored in the SQLite database
- All user inputs are validated and sanitised before use

---

## 📚 Academic Concepts Demonstrated

| Concept | Where |
|---|---|
| **Generative AI** | `ai_service.py` — real AI API calls |
| **Prompt Engineering** | `ai_service.py` — `build_itinerary_prompt()` |
| **API Integration** | Google Gemini / OpenAI REST API |
| **Database Management** | `database.py` — SQLite CRUD |
| **Location-Based Services** | `travel_service.py` — Haversine, grouping |
| **Budget Optimization** | `budget_service.py` + AI optimization |
| **Data Processing** | Structured JSON parsing, aggregation |
| **User Input Handling** | Streamlit forms with validation |
| **Visualization** | Plotly charts + Folium maps |
| **Error Handling** | API fallback, input validation, DB errors |
| **Modular Architecture** | 8 focused Python modules |
| **Python Programming** | Dataclasses, type hints, context managers |

---

## 🛠️ Troubleshooting

**`ModuleNotFoundError`** — Run `pip install -r requirements.txt` in your virtual environment.

**Map not showing** — Install `folium` and `streamlit-folium`: `pip install folium streamlit-folium`. The app shows a location table as fallback.

**Charts not showing** — Install `plotly`: `pip install plotly`.

**AI not working** — Check that your `.env` file exists with a valid `AI_API_KEY`. The app automatically falls back to Demo Mode.

**`streamlit: command not found`** — Make sure your virtual environment is activated.

---

## 📄 License

MIT License — free to use, modify, and distribute for educational purposes.

---

*Built as an academic project demonstrating Generative AI, Python, and full-stack application development.*
