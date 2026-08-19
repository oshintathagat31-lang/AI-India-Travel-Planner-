"""
AI Travel Planner for Students
Main Streamlit application.

Launch with:
    streamlit run app.py
"""

import json
import sys
import os

# Ensure the project root is in sys.path so all modules resolve correctly
sys.path.insert(0, os.path.dirname(__file__))

from datetime import date, timedelta

import streamlit as st

# ─────────────────────────────────────────────────────────
# Page config — MUST be the first Streamlit call
# ─────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────
# Project modules
# ─────────────────────────────────────────────────────────
import ai_service
import budget_service
import database
import map_service
import travel_service
import utils
from data.destinations import AVAILABLE_CITIES, ALL_CITIES, get_destination

# Initialise database on startup
database.init_db()

# ─────────────────────────────────────────────────────────
# Custom CSS — professional travel-planner look
# ─────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ══════════════════════════════════════════════════════════
   GLOBAL TYPOGRAPHY & BACKGROUND
   ══════════════════════════════════════════════════════════ */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* App background */
.stApp { background: #f8fafc; }

/* ── Global text colour guarantee ──────────────────────────
   Streamlit's default theme sometimes renders body text as
   near-white. Force a readable dark colour on the main area.  */
.main .block-container {
    color: #1e293b;
}

/* All plain paragraph and span text in the main content */
.stMarkdown p,
.stMarkdown span,
.stMarkdown li,
.stMarkdown ul,
.stMarkdown ol,
.stMarkdown blockquote,
.stText,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] li {
    color: #1e293b;
}

/* Headings rendered by st.markdown (### ## #) */
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
.stMarkdown h4, .stMarkdown h5, .stMarkdown h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #0f172a;
}

/* ══════════════════════════════════════════════════════════
   NATIVE STREAMLIT WIDGET LABELS & HELP TEXT
   Streamlit renders widget labels as .st-emotion-cache-* with
   very light colours in some themes. Force readable colours.
   ══════════════════════════════════════════════════════════ */

/* Widget labels (selectbox, number_input, date_input, etc.) */
label, .stSelectbox label, .stNumberInput label,
.stDateInput label, .stRadio label,
.stCheckbox label, .stSlider label,
.stTextInput label, .stTextArea label,
.stMultiSelect label, .stFileUploader label,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #1e293b !important;
    font-weight: 500;
}

/* Help / caption text under widgets */
.stHelp, .stCaptionContainer,
[data-testid="stCaptionContainer"] p,
.stTooltipIcon { color: #64748b !important; }

/* Radio button option text */
.stRadio > div > label > div > p { color: #1e293b !important; }

/* Checkbox label text */
.stCheckbox > label > div > p { color: #1e293b !important; }

/* Select box selected value text */
.stSelectbox > div > div { color: #1e293b; }

/* Number input value text */
.stNumberInput input { color: #1e293b; }

/* Text input */
.stTextInput input { color: #1e293b; }

/* Multiselect tags and placeholder */
.stMultiSelect span, .stMultiSelect input { color: #1e293b; }

/* Date input */
.stDateInput input { color: #1e293b; }

/* ── Expander ───────────────────────────────────────────── */
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span {
    color: #1e293b !important;
    font-weight: 600;
}
[data-testid="stExpander"] > div { color: #1e293b; }

/* ── st.metric ──────────────────────────────────────────── */
[data-testid="stMetric"] {
    background: white;
    border-radius: 10px;
    padding: 0.75rem 1rem;
    border: 1px solid #e5e7eb;
}
[data-testid="stMetricLabel"] p,
[data-testid="stMetricLabel"] {
    color: #475569 !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
    text-transform: uppercase;
    letter-spacing: 0.4px;
}
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] > div {
    color: #1e293b !important;
    font-weight: 700 !important;
}
[data-testid="stMetricDelta"] { color: #475569 !important; }

/* ── st.dataframe / table text ──────────────────────────── */
[data-testid="stDataFrame"] * { color: #1e293b; }

/* ── st.info / st.success / st.warning / st.error ──────── */
[data-testid="stNotification"],
.stAlert, .stInfo, .stSuccess, .stWarning, .stError,
div[data-baseweb="notification"] {
    color: #1e293b !important;
}
div[data-baseweb="notification"] p,
div[data-baseweb="notification"] span,
div[data-baseweb="notification"] a,
.stAlert p, .stAlert span { color: #1e293b !important; }

/* Specifically for the blue info box */
[data-testid="stAlert"][data-type="info"],
.element-container [data-baseweb="notification"][kind="info"] {
    background-color: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af !important;
}
[data-testid="stAlert"][data-type="info"] p { color: #1e40af !important; }

/* Success box */
[data-testid="stAlert"][data-type="success"] { background-color: #f0fdf4; border: 1px solid #86efac; }
[data-testid="stAlert"][data-type="success"] p { color: #15803d !important; }

/* Warning box */
[data-testid="stAlert"][data-type="warning"] { background-color: #fffbeb; border: 1px solid #fde68a; }
[data-testid="stAlert"][data-type="warning"] p { color: #92400e !important; }

/* Error box */
[data-testid="stAlert"][data-type="error"] { background-color: #fef2f2; border: 1px solid #fca5a5; }
[data-testid="stAlert"][data-type="error"] p { color: #991b1b !important; }

/* ── Spinner text ────────────────────────────────────────── */
[data-testid="stSpinner"] p { color: #1e293b !important; }

/* ── st.write / st.caption ──────────────────────────────── */
[data-testid="stCaptionContainer"] { color: #64748b !important; }

/* ══════════════════════════════════════════════════════════
   SIDEBAR
   Dark navy background — all text must be light.
   ══════════════════════════════════════════════════════════ */
[data-testid="stSidebar"] {
    background: linear-gradient(160deg, #1e3a5f 0%, #0f2444 100%);
}

/* Every text node in the sidebar gets the light colour.
   We do NOT use !important on buttons/inputs — instead we
   target specific elements so native widget contrast is kept. */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #e2e8f0;
}

/* Sidebar nav buttons — keep readable white text on their
   dark navy background, but ensure the button bg is visible */
[data-testid="stSidebar"] .stButton > button {
    color: #e2e8f0!important;
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(255,255,255,0.16);
    border-color: rgba(255,255,255,0.3);
    color: #ffffff !important;
}

/* Sidebar links */
[data-testid="stSidebar"] a { color: #93c5fd; }

/* Sidebar divider */
[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,0.15); }

/* ══════════════════════════════════════════════════════════
   HERO SECTION (dark gradient bg → white text)
   ══════════════════════════════════════════════════════════ */
.hero-section {
    background: linear-gradient(135deg, #1e3a5f 0%, #2563eb 50%, #0891b2 100%);
    border-radius: 16px;
    padding: 3rem 2.5rem;
    text-align: center;
    margin-bottom: 2rem;
    color: white;
}
.hero-title   { font-size: 3rem; font-weight: 700; margin: 0 0 0.5rem 0; letter-spacing: -0.5px; color: #ffffff; }
.hero-subtitle { font-size: 1.25rem; color: rgba(255,255,255,0.92); margin-bottom: 0.5rem; }
.hero-tagline  { font-size: 1rem;  color: rgba(255,255,255,0.78); margin-bottom: 1.5rem; }

/* ══════════════════════════════════════════════════════════
   CARDS  (white bg → dark text)
   ══════════════════════════════════════════════════════════ */
.card {
    background: white;
    border-radius: 12px;
    padding: 1.25rem 1.5rem;
    box-shadow: 0 1px 3px rgba(0,0,0,.08), 0 1px 2px rgba(0,0,0,.05);
    margin-bottom: 1rem;
    border: 1px solid #e5e7eb;
    color: #1e293b;          /* ← base text colour for card content */
}
.card p, .card span, .card div { color: inherit; }
.card b, .card strong { color: #0f172a; }

.card-title { font-size: 1rem; font-weight: 600; color: #1e293b; margin-bottom: 0.25rem; }

.feature-card {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
    box-shadow: 0 1px 3px rgba(0,0,0,.07);
    border: 1px solid #e5e7eb;
    height: 100%;
    color: #1e293b;
}
.feature-icon  { font-size: 2rem; margin-bottom: 0.75rem; }
.feature-title { font-size: 1rem; font-weight: 600; color: #1e3a5f; margin-bottom: 0.5rem; }
.feature-desc  { font-size: 0.875rem; color: #475569; line-height: 1.5; }

/* ══════════════════════════════════════════════════════════
   DAY / SLOT CARDS
   ══════════════════════════════════════════════════════════ */
.day-header {
    background: linear-gradient(90deg, #1e3a5f, #2563eb);
    color: white;
    padding: 0.75rem 1.25rem;
    border-radius: 10px 10px 0 0;
    font-weight: 700;
    font-size: 1rem;
}
.day-body {
    background: white;
    border: 1px solid #e5e7eb;
    border-top: none;
    border-radius: 0 0 10px 10px;
    padding: 1rem 1.25rem;
    margin-bottom: 1.25rem;
    color: #1e293b;
}
.slot-label {
    font-size: 0.8rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #64748b;
    margin-bottom: 0.2rem;
}
.slot-name { font-size: 1rem; font-weight: 600; color: #1e293b; }
.slot-desc { font-size: 0.875rem; color: #374151; margin: 0.2rem 0; }
.slot-cost { font-size: 0.85rem; font-weight: 600; color: #16a34a; margin-top: 0.2rem; }
.slot-free { color: #15803d; }
.slot-paid { color: #92400e; }

/* Slot reason text (was #94a3b8 — too faint on white) */
.slot-reason { font-size: 0.78rem; color: #64748b; font-style: italic; margin-top: 0.3rem; }

/* Food & notes info boxes */
.food-box {
    background: #f0fdf4;
    border-radius: 8px;
    padding: 0.75rem 1rem;
    margin-top: 0.5rem;
    border: 1px solid #86efac;
    color: #14532d;           /* dark green — always readable on light green bg */
}
.food-box b { color: #14532d; }

.notes-box {
    background: #eff6ff;
    border-radius: 8px;
    padding: 0.6rem 1rem;
    margin-top: 0.5rem;
    border: 1px solid #bfdbfe;
    color: #1e3a8a;           /* dark blue — always readable on light blue bg */
}

/* Cost-saving tip boxes (was transparent → text invisible) */
.tip-box {
    background: #eff6ff;
    border-radius: 8px;
    padding: 0.6rem 1rem;
    margin-bottom: 0.5rem;
    border-left: 3px solid #2563eb;
    font-size: 0.9rem;
    color: #1e3a8a;           /* dark blue — readable on light blue bg */
}

/* ══════════════════════════════════════════════════════════
   METRIC CARDS  (custom HTML cards, not st.metric)
   ══════════════════════════════════════════════════════════ */
.metric-card {
    background: white;
    border-radius: 10px;
    padding: 1rem 1.25rem;
    border: 1px solid #e5e7eb;
    text-align: center;
}
.metric-label {
    font-size: 0.8rem;
    color: #475569;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    margin-bottom: 0.25rem;
}
.metric-value { font-size: 1.5rem; font-weight: 700; color: #1e293b; }
.metric-sub   { font-size: 0.8rem; color: #64748b; }

/* ══════════════════════════════════════════════════════════
   BUDGET STATUS BANNERS
   ══════════════════════════════════════════════════════════ */
.status-within { background: #f0fdf4; border: 1px solid #86efac; border-radius: 8px; padding: 0.75rem 1rem; color: #15803d; font-weight: 600; }
.status-over   { background: #fef2f2; border: 1px solid #fca5a5; border-radius: 8px; padding: 0.75rem 1rem; color: #b91c1c; font-weight: 600; }
.status-tight  { background: #fffbeb; border: 1px solid #fde68a; border-radius: 8px; padding: 0.75rem 1rem; color: #92400e; font-weight: 600; }

/* ══════════════════════════════════════════════════════════
   RECOMMENDATION & LOCATION CARDS
   ══════════════════════════════════════════════════════════ */
.rec-card {
    background: white;
    border-radius: 10px;
    padding: 1rem 1.25rem;
    border: 1px solid #e5e7eb;
    margin-bottom: 0.75rem;
    color: #1e293b;
}
.rec-name    { font-size: 1rem; font-weight: 600; color: #1e293b; }
.rec-cat     { font-size: 0.8rem; color: #2563eb; font-weight: 500; }
.rec-why     { font-size: 0.85rem; color: #374151; margin-top: 0.25rem; }
.badge-free    { background: #dcfce7; color: #15803d; border-radius: 20px; padding: 2px 8px; font-size: 0.75rem; font-weight: 600; }
.badge-student { background: #dbeafe; color: #1d4ed8; border-radius: 20px; padding: 2px 8px; font-size: 0.75rem; font-weight: 600; }

/* ══════════════════════════════════════════════════════════
   SAVED TRIP CARDS
   ══════════════════════════════════════════════════════════ */
.trip-card {
    background: white;
    border-radius: 12px;
    padding: 1.25rem;
    border: 1px solid #e5e7eb;
    margin-bottom: 1rem;
    box-shadow: 0 1px 2px rgba(0,0,0,.05);
    color: #1e293b;
}
.trip-dest { font-size: 1.1rem; font-weight: 700; color: #1e3a5f; }
.trip-meta { font-size: 0.85rem; color: #475569; margin: 0.25rem 0; }

/* ══════════════════════════════════════════════════════════
   SECTION HEADINGS
   ══════════════════════════════════════════════════════════ */
.section-heading {
    font-size: 1.4rem;
    font-weight: 700;
    color: #0f172a;
    margin: 1.5rem 0 0.75rem 0;
    padding-bottom: 0.5rem;
    border-bottom: 2px solid #e5e7eb;
}
.section-subheading { font-size: 1rem; font-weight: 600; color: #374151; margin-bottom: 0.75rem; }

/* ══════════════════════════════════════════════════════════
   AI MODE BADGES
   ══════════════════════════════════════════════════════════ */
.ai-badge {
    display: inline-block;
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    color: #ffffff;
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.3px;
}
.demo-badge {
    display: inline-block;
    background: #d97706;
    color: #ffffff;
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.8rem;
    font-weight: 600;
}

/* ══════════════════════════════════════════════════════════
   FORM SECTION TITLES
   ══════════════════════════════════════════════════════════ */
.form-section { background: white; border-radius: 12px; padding: 1.25rem 1.5rem; border: 1px solid #e5e7eb; margin-bottom: 1rem; }
.form-section-title {
    font-size: 1rem;
    font-weight: 700;
    color: #1e3a5f;
    margin-bottom: 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #e2e8f0;
}

/* ══════════════════════════════════════════════════════════
   DIVIDERS
   ══════════════════════════════════════════════════════════ */
hr { border: none; border-top: 1px solid #e5e7eb; margin: 1.25rem 0; }

/* ══════════════════════════════════════════════════════════
   STREAMLIT BUTTON OVERRIDES
   ══════════════════════════════════════════════════════════ */
.stButton > button {
    border-radius: 8px;
    font-weight: 600;
    transition: all 0.15s ease;
    color: inherit;
}
.stButton > button:hover { transform: translateY(-1px); }

/* Primary button — white text on blue bg */
.stButton > button[kind="primary"] { color: #ffffff !important; }

/* Secondary button — dark text on light bg */
.stButton > button[kind="secondary"] { color: #1e293b !important; }

/* Form submit button */
[data-testid="stForm"] .stButton > button[kind="primaryFormSubmit"] {
    color: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────
# Session state defaults
# ─────────────────────────────────────────────────────────
def _init_session():
    defaults = {
        "page": "home",
        "current_itinerary": None,
        "current_trip_data": None,
        "current_budget_summary": None,
        "current_is_ai": False,
        "optimized_data": None,
        "show_optimization": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

_init_session()


# ─────────────────────────────────────────────────────────
# Sidebar navigation
# ─────────────────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="text-align:center; padding: 1rem 0 0.5rem 0;">
            <div style="font-size:2.5rem;">✈️</div>
            <div style="font-size:1.1rem; font-weight:700; letter-spacing:-0.3px; margin-top:0.25rem;">AI Travel Planner</div>
            <div style="font-size:0.75rem; opacity:0.7; margin-top:0.1rem;">For Students</div>
        </div>
        """, unsafe_allow_html=True)
        st.divider()

        pages = {
            "🏠  Home": "home",
            "🗺️  Plan Your Trip": "plan",
            "📅  AI Itinerary": "itinerary",
            "💰  Budget": "budget",
            "🗺️  Map": "map",
            "⭐  Recommendations": "recommendations",
            "💾  Saved Trips": "saved_trips",
        }
        for label, key in pages.items():
            if st.button(label, use_container_width=True, key=f"nav_{key}"):
                st.session_state.page = key
                st.rerun()

        st.divider()
        # AI mode indicator
        if ai_service.is_real_ai_available():
            st.markdown('<div style="text-align:center;"><span class="ai-badge">🤖 Generative AI Active</span></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="text-align:center;"><span class="demo-badge">🔧 Demo Mode</span></div>', unsafe_allow_html=True)

        st.markdown("""
        <div style="margin-top:1.5rem; font-size:0.72rem; opacity:0.6; text-align:center;">
            Add your AI API key to .env<br>to activate Generative AI mode.
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────
# HOME PAGE
# ─────────────────────────────────────────────────────────
def render_home():
    st.markdown("""
    <div class="hero-section">
        <div class="hero-title">✈️ AI Travel Planner</div>
        <div class="hero-subtitle">Plan smarter. Travel better. Stay within your student budget.</div>
        <div class="hero-tagline">Powered by Generative AI · Built for Indian Students · 100% Free to Use</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Plan My Trip Now", type="primary", use_container_width=False):
        st.session_state.page = "plan"
        st.rerun()

    st.markdown('<div class="section-heading">Why AI Travel Planner?</div>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    features = [
        ("🤖", "AI-Powered Planning", "Generative AI creates a fully personalized day-by-day itinerary tailored to your interests, dates, and budget."),
        ("💰", "Student Budget Optimization", "Smart budget tracking and one-click optimization to cut costs while keeping all the fun."),
        ("🗓️", "Smart Itineraries", "Nearby attractions grouped together each day to minimize travel time and transport costs."),
        ("🗺️", "Interactive Maps", "OpenStreetMap-powered maps showing all recommended locations with distance and travel time."),
    ]
    for col, (icon, title, desc) in zip([col1, col2, col3, col4], features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-heading">Popular Destinations</div>', unsafe_allow_html=True)

    dest_cols = st.columns(4)
    highlights = [
        ("Goa", "🏖️", "Beaches & Nightlife", "₹1,500/day"),
        ("Manali", "🏔️", "Adventure & Mountains", "₹1,800/day"),
        ("Jaipur", "🏯", "History & Culture", "₹1,400/day"),
        ("Rishikesh", "🕉️", "Spiritual & Adventure", "₹1,200/day"),
    ]
    for col, (dest, icon, tags, price) in zip(dest_cols, highlights):
        with col:
            dest_info = get_destination(dest)
            desc = dest_info.get("description", "")[:80] + "…" if dest_info else ""
            st.markdown(f"""
            <div class="card" style="text-align:center; cursor:pointer;">
                <div style="font-size:2.2rem;">{icon}</div>
                <div style="font-weight:700; font-size:1rem; color:#1e3a5f; margin:0.4rem 0 0.2rem;">{dest}</div>
                <div style="font-size:0.8rem; color:#2563eb; font-weight:500;">{tags}</div>
                <div style="font-size:0.75rem; color:#64748b; margin:0.3rem 0;">{desc}</div>
                <div style="font-size:0.85rem; font-weight:600; color:#16a34a; margin-top:0.5rem;">~{price}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-heading">How It Works</div>', unsafe_allow_html=True)
    s1, s2, s3, s4 = st.columns(4)
    steps = [
        ("1️⃣", "Fill the Form", "Enter your destination, dates, budget, and travel preferences."),
        ("2️⃣", "AI Generates", "Our AI creates a personalized day-by-day itinerary just for you."),
        ("3️⃣", "Optimize", "Use Budget Optimizer to reduce costs and discover free alternatives."),
        ("4️⃣", "Save & Go", "Save your trip and explore the interactive map before you travel."),
    ]
    for col, (num, title, desc) in zip([s1, s2, s3, s4], steps):
        with col:
            st.markdown(f"""
            <div class="card" style="text-align:center;">
                <div style="font-size:1.8rem;">{num}</div>
                <div style="font-weight:700; color:#1e3a5f; margin:0.4rem 0 0.25rem;">{title}</div>
                <div style="font-size:0.85rem; color:#64748b;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    # Mode explanation
    st.markdown('<div class="section-heading">Current Mode</div>', unsafe_allow_html=True)
    if ai_service.is_real_ai_available():
        st.success("🤖 **Generative AI Mode Active** — Your itineraries are powered by real AI. Every result is dynamically generated based on your inputs.")
    else:
        st.info(
            "🔧 **Demo Mode Active** — No API key detected. The app uses a smart local dataset to generate realistic, personalized itineraries. "
            "To enable real AI: add your API key to `.env` (see README)."
        )


# ─────────────────────────────────────────────────────────
# PLAN YOUR TRIP PAGE
# ─────────────────────────────────────────────────────────
def render_plan():
    st.markdown('<div class="section-heading">🗺️ Plan Your Trip</div>', unsafe_allow_html=True)
    st.markdown("Fill in the details below and let AI create your personalized itinerary.")

    with st.form("trip_form", clear_on_submit=False):

        # ── Section 1: Trip Details ──────────────────────
        st.markdown('<div class="form-section-title">📍 Trip Details</div>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            origin = st.selectbox("Starting Location *", ALL_CITIES, index=ALL_CITIES.index("Nagpur") if "Nagpur" in ALL_CITIES else 0)
            start_date = st.date_input("Start Date *", value=date.today() + timedelta(days=7), min_value=date.today())
            num_travelers = st.number_input("Number of Travelers *", min_value=1, max_value=20, value=2, step=1)
        with col2:
            destination = st.selectbox("Destination *", AVAILABLE_CITIES, index=AVAILABLE_CITIES.index("Goa") if "Goa" in AVAILABLE_CITIES else 0)
            end_date = st.date_input("End Date *", value=date.today() + timedelta(days=10), min_value=date.today())

        st.markdown("---")
        # ── Section 2: Budget ────────────────────────────
        st.markdown('<div class="form-section-title">💰 Budget</div>', unsafe_allow_html=True)
        col3, col4 = st.columns(2)
        with col3:
            total_budget = st.number_input(
                "Total Trip Budget (₹) *",
                min_value=500.0, max_value=500000.0,
                value=15000.0, step=500.0,
                help="Total budget for the entire group for the whole trip."
            )
        with col4:
            daily_budget = st.number_input(
                "Max Daily Spending (₹) — optional",
                min_value=0.0, max_value=50000.0,
                value=2000.0, step=200.0,
                help="Preferred maximum spend per day (for the group). Enter 0 to skip."
            )

        st.markdown("---")
        # ── Section 3: Preferences ───────────────────────
        st.markdown('<div class="form-section-title">⚙️ Preferences</div>', unsafe_allow_html=True)
        col5, col6, col7 = st.columns(3)
        with col5:
            transport_mode = st.selectbox(
                "Transportation",
                ["Bus", "Train", "Flight", "Car", "Public transport", "Any"],
                index=0,
            )
        with col6:
            accommodation_type = st.selectbox(
                "Accommodation",
                ["Hostel", "Budget Hotel", "Homestay", "Hotel", "Any"],
                index=1,
            )
        with col7:
            travel_style = st.selectbox(
                "Travel Style",
                ["Cheapest possible", "Budget-friendly", "Balanced", "Experience-focused"],
                index=1,
            )

        food_preference = st.radio(
            "Food Preference",
            ["Vegetarian", "Non-vegetarian", "Vegan", "No preference"],
            horizontal=True,
            index=3,
        )

        st.markdown("---")
        # ── Section 4: Interests ─────────────────────────
        st.markdown('<div class="form-section-title">🎯 Interests (select all that apply)</div>', unsafe_allow_html=True)
        all_interests = [
            "Nature", "Adventure", "Beaches", "History", "Museums",
            "Food", "Shopping", "Photography", "Culture",
            "Spiritual places", "Nightlife", "Local experiences", "Wildlife",
        ]
        interest_cols = st.columns(4)
        selected_interests = []
        for i, interest in enumerate(all_interests):
            with interest_cols[i % 4]:
                emoji = utils.INTEREST_EMOJI.get(interest, "•")
                if st.checkbox(f"{emoji} {interest}", key=f"interest_{interest}"):
                    selected_interests.append(interest)

        st.markdown("---")
        submitted = st.form_submit_button(
            "🚀 Generate My AI Itinerary",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        # Validate
        form_data = {
            "origin": origin,
            "destination": destination,
            "start_date": start_date,
            "end_date": end_date,
            "num_travelers": num_travelers,
            "total_budget": total_budget,
            "daily_budget": daily_budget,
            "num_days": max(1, (end_date - start_date).days + 1),
        }
        errors = travel_service.validate_trip_request(form_data)
        budget_errors = budget_service.validate_budget_inputs(total_budget, daily_budget, num_travelers, form_data["num_days"])
        all_errors = errors + budget_errors

        if all_errors:
            for err in all_errors:
                st.error(f"⚠️ {err}")
        else:
            trip_data = travel_service.build_trip_data_dict(
                origin=origin,
                destination=destination,
                start_date=start_date,
                end_date=end_date,
                num_travelers=num_travelers,
                total_budget=total_budget,
                daily_budget=daily_budget,
                transport_mode=transport_mode,
                accommodation_type=accommodation_type,
                interests=selected_interests,
                food_preference=food_preference,
                travel_style=travel_style,
            )

            with st.spinner("🤖 Generating your personalized itinerary…"):
                try:
                    itinerary_data, is_ai = ai_service.generate_itinerary(trip_data)
                    budget_summary = budget_service.calculate_budget_summary(itinerary_data, trip_data)

                    st.session_state.current_itinerary = itinerary_data
                    st.session_state.current_trip_data = trip_data
                    st.session_state.current_budget_summary = budget_summary
                    st.session_state.current_is_ai = is_ai
                    st.session_state.optimized_data = None
                    st.session_state.show_optimization = False

                    st.success("✅ Itinerary generated! Navigate to **AI Itinerary** or **Budget** in the sidebar.")
                    st.session_state.page = "itinerary"
                    st.rerun()
                except Exception as exc:
                    st.error(f"❌ Error generating itinerary: {exc}")


# ─────────────────────────────────────────────────────────
# AI ITINERARY PAGE
# ─────────────────────────────────────────────────────────
def render_itinerary():
    st.markdown('<div class="section-heading">📅 AI Itinerary</div>', unsafe_allow_html=True)

    if not st.session_state.current_itinerary:
        st.info("👋 No itinerary yet. Head to **Plan Your Trip** to generate one!")
        if st.button("🗺️ Plan My Trip"):
            st.session_state.page = "plan"
            st.rerun()
        return

    itin = st.session_state.current_itinerary
    trip = st.session_state.current_trip_data
    is_ai = st.session_state.current_is_ai

    # Header bar
    col_a, col_b, col_c = st.columns([3, 2, 2])
    with col_a:
        mode_html = '<span class="ai-badge">🤖 Generative AI</span>' if is_ai else '<span class="demo-badge">🔧 Demo Mode</span>'
        st.markdown(f"**{trip['destination']}** — {trip['num_days']} days · {trip['num_travelers']} traveler(s) &nbsp; {mode_html}", unsafe_allow_html=True)
    with col_b:
        budget_status = budget_service.get_budget_status(trip["total_budget"], itin.get("total_cost", 0))
        status_class = "status-within" if budget_status["delta"] >= 0 else "status-over"
        st.markdown(f'<div class="{status_class}">{budget_status["status"]}</div>', unsafe_allow_html=True)
    with col_c:
        if st.button("💾 Save This Trip", type="secondary"):
            _save_current_trip()

    st.divider()

    # Overview box
    if itin.get("destination_overview") or itin.get("ai_notes"):
        st.markdown(f"""
        <div class="card">
            <div class="card-title">📌 Trip Overview</div>
            <p style="color:#374151; margin:0.3rem 0;">{itin.get('destination_overview','')}</p>
            <p style="color:#475569; font-size:0.875rem; margin:0.5rem 0 0 0;">💡 {itin.get('ai_notes','')}</p>
        </div>
        """, unsafe_allow_html=True)

    # Day-by-day
    st.markdown('<div class="section-heading">Day-by-Day Itinerary</div>', unsafe_allow_html=True)

    slot_config = [
        ("morning",   "🌅 Morning"),
        ("afternoon", "☀️ Afternoon"),
        ("evening",   "🌆 Evening"),
    ]

    for day in itin.get("days", []):
        day_num = day.get("day_number", "?")
        day_date = utils.format_date(day.get("date", ""))
        theme = day.get("theme", "")

        with st.expander(f"📅 Day {day_num} — {day_date}   |   {theme}", expanded=(day_num == 1)):
            day_costs = budget_service.calculate_day_costs(day)
            # Summary row
            cols = st.columns(4)
            cols[0].metric("Activities", utils.format_inr(day_costs["activity_cost"]))
            cols[1].metric("Food", utils.format_inr(day_costs["food_cost"]))
            cols[2].metric("Local Transport", utils.format_inr(day_costs["transport_cost"]))
            cols[3].metric("Day Total", utils.format_inr(day_costs["total"]))

            st.markdown("---")

            # Activity slots
            act_cols = st.columns(3)
            for col, (slot_key, slot_label) in zip(act_cols, slot_config):
                slot = day.get(slot_key, {})
                if not slot:
                    continue
                cost = slot.get("estimated_cost_per_person", 0)
                is_free = slot.get("is_free", False)
                cost_label = "🆓 Free" if is_free else f"₹{cost}/person"
                cost_color = "#15803d" if is_free else "#b45309"
                duration = utils.format_duration(slot.get("duration_hrs", 0))
                with col:
                    st.markdown(f"""
                    <div class="card" style="border-left:4px solid #2563eb; height:100%;">
                        <div class="slot-label">{slot_label}</div>
                        <div class="slot-name">{slot.get('activity','')}</div>
                        <div class="slot-desc">{slot.get('description','')}</div>
                        <div style="font-size:0.8rem; color:#475569; margin:0.3rem 0;">
                            🏷️ {slot.get('category','')} &nbsp;·&nbsp; ⏱ {duration}
                        </div>
                        <div style="font-size:0.85rem; font-weight:600; color:{cost_color};">{cost_label}</div>
                        <div class="slot-reason">{slot.get('reason','')}</div>
                    </div>
                    """, unsafe_allow_html=True)

            # Food + notes
            if day.get("food_recommendation"):
                st.markdown(f"""
                <div class="food-box">
                    🍽️ <b>Food Recommendation:</b> {day['food_recommendation']} &nbsp;
                    <span style="color:#15803d; font-weight:600;">(~₹{day.get('food_cost_per_person',0):.0f}/person for all meals)</span>
                </div>
                """, unsafe_allow_html=True)
            if day.get("day_notes"):
                st.markdown(f"""
                <div class="notes-box">
                    📝 {day['day_notes']}
                </div>
                """, unsafe_allow_html=True)

    # Cost-saving tips
    tips = itin.get("cost_saving_tips", [])
    if tips:
        st.markdown('<div class="section-heading">💡 Cost-Saving Tips</div>', unsafe_allow_html=True)
        for tip in tips:
            st.markdown(f'<div class="tip-box">💡 {tip}</div>', unsafe_allow_html=True)

    # Optimize button
    st.divider()
    st.markdown("### 🔧 Budget Optimization")
    st.markdown("Click below to let AI analyze your itinerary and suggest cheaper alternatives.")
    if st.button("⚡ Optimize My Budget", type="primary"):
        with st.spinner("Analyzing itinerary for savings…"):
            try:
                opt_data, opt_is_ai = ai_service.optimize_budget(itin, trip)
                st.session_state.optimized_data = opt_data
                st.session_state.show_optimization = True
                st.success(f"✅ Optimization complete! Potential savings: {utils.format_inr(opt_data.get('estimated_savings', 0))}")
                st.session_state.page = "budget"
                st.rerun()
            except Exception as exc:
                st.error(f"Optimization failed: {exc}")


# ─────────────────────────────────────────────────────────
# BUDGET PAGE
# ─────────────────────────────────────────────────────────
def render_budget():
    st.markdown('<div class="section-heading">💰 Budget Dashboard</div>', unsafe_allow_html=True)

    if not st.session_state.current_itinerary:
        st.info("No itinerary loaded. Go to **Plan Your Trip** first.")
        return

    try:
        import plotly.graph_objects as go
        import plotly.express as px
        HAS_PLOTLY = True
    except ImportError:
        HAS_PLOTLY = False

    summary = st.session_state.current_budget_summary
    trip = st.session_state.current_trip_data
    itin = st.session_state.current_itinerary

    total_budget = summary["total_budget"]
    total_cost = summary["total_cost"]
    remaining = summary["remaining_budget"]
    per_person = summary["cost_per_person"]
    daily_avg = summary["daily_average"]

    # Status
    budget_status = budget_service.get_budget_status(total_budget, total_cost)
    status_class = "status-within" if remaining >= 0 else "status-over"
    st.markdown(f'<div class="{status_class}" style="margin-bottom:1rem;">{budget_status["status"]} &nbsp;|&nbsp; {budget_status["utilisation_pct"]:.1f}% of budget used</div>', unsafe_allow_html=True)

    # Metric row
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Budget</div>
            <div class="metric-value">{utils.format_inr(total_budget)}</div>
        </div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Estimated Cost</div>
            <div class="metric-value">{utils.format_inr(total_cost)}</div>
        </div>""", unsafe_allow_html=True)
    with m3:
        rem_color = "#16a34a" if remaining >= 0 else "#dc2626"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Remaining</div>
            <div class="metric-value" style="color:{rem_color};">{utils.format_inr(remaining)}</div>
        </div>""", unsafe_allow_html=True)
    with m4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Per Person</div>
            <div class="metric-value">{utils.format_inr(per_person)}</div>
        </div>""", unsafe_allow_html=True)
    with m5:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Daily Average</div>
            <div class="metric-value">{utils.format_inr(daily_avg)}</div>
        </div>""", unsafe_allow_html=True)

    st.divider()

    # Charts
    labels, values = budget_service.get_cost_breakdown_for_chart(summary)

    if HAS_PLOTLY and labels and values:
        col_chart1, col_chart2 = st.columns(2)

        with col_chart1:
            st.markdown("**Spending Breakdown**")
            colors = ["#2563eb", "#0891b2", "#16a34a", "#d97706", "#7c3aed", "#64748b"]
            fig_pie = go.Figure(data=[
                go.Pie(
                    labels=labels, values=values,
                    hole=0.45,
                    marker=dict(colors=colors[:len(labels)]),
                    textinfo="percent+label",
                    hovertemplate="%{label}<br>₹%{value:,.0f}<extra></extra>",
                )
            ])
            fig_pie.update_layout(
                showlegend=True,
                height=350,
                margin=dict(t=10, b=10, l=10, r=10),
                paper_bgcolor="white",
                font=dict(family="Inter, sans-serif"),
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col_chart2:
            st.markdown("**Budget vs Cost**")
            fig_bar = go.Figure()
            fig_bar.add_trace(go.Bar(
                name="Budget", x=["Trip Budget"],
                y=[total_budget], marker_color="#2563eb",
                text=[utils.format_inr(total_budget)], textposition="outside",
            ))
            fig_bar.add_trace(go.Bar(
                name="Estimated Cost", x=["Trip Budget"],
                y=[total_cost], marker_color="#f59e0b",
                text=[utils.format_inr(total_cost)], textposition="outside",
            ))
            fig_bar.update_layout(
                barmode="group", height=350,
                margin=dict(t=10, b=10, l=10, r=10),
                paper_bgcolor="white",
                plot_bgcolor="white",
                yaxis_title="Amount (₹)",
                legend=dict(orientation="h", yanchor="bottom", y=1.02),
                font=dict(family="Inter, sans-serif"),
            )
            fig_bar.update_yaxes(gridcolor="#f1f5f9")
            st.plotly_chart(fig_bar, use_container_width=True)
    else:
        if not HAS_PLOTLY:
            st.warning("Install plotly for charts: `pip install plotly`")

    # Breakdown table
    st.markdown("**Cost Breakdown Table**")
    categories = summary.get("categories", {})
    label_map = {
        "intercity_transport": "🚌 Intercity Transport",
        "accommodation": "🏨 Accommodation",
        "food": "🍽️ Food",
        "activities": "🎯 Activities",
        "local_transport": "🛺 Local Transport",
        "miscellaneous": "🔧 Miscellaneous",
    }
    table_rows = []
    for key, label in label_map.items():
        val = categories.get(key, 0)
        if val > 0:
            pct = val / total_cost * 100 if total_cost > 0 else 0
            table_rows.append({"Category": label, "Amount": utils.format_inr(val), "% of Total": f"{pct:.1f}%"})
    table_rows.append({"Category": "**Total**", "Amount": f"**{utils.format_inr(total_cost)}**", "% of Total": "100%"})
    table_rows.append({"Category": "Remaining Budget", "Amount": utils.format_inr(remaining), "% of Total": "—"})

    import pandas as pd
    df = pd.DataFrame(table_rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    # Optimization result
    if st.session_state.show_optimization and st.session_state.optimized_data:
        st.divider()
        st.markdown('<div class="section-heading">⚡ Budget Optimization Results</div>', unsafe_allow_html=True)
        opt = st.session_state.optimized_data

        oc1, oc2, oc3 = st.columns(3)
        with oc1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Original Cost</div>
                <div class="metric-value">{utils.format_inr(opt.get('original_cost',0))}</div>
            </div>""", unsafe_allow_html=True)
        with oc2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Optimized Cost</div>
                <div class="metric-value" style="color:#16a34a;">{utils.format_inr(opt.get('optimized_cost',0))}</div>
            </div>""", unsafe_allow_html=True)
        with oc3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Estimated Savings</div>
                <div class="metric-value" style="color:#2563eb;">{utils.format_inr(opt.get('estimated_savings',0))}</div>
            </div>""", unsafe_allow_html=True)

        st.markdown(f"**Summary:** {opt.get('optimization_summary','')}")

        changes = opt.get("changes_made", [])
        if changes:
            st.markdown("**Changes Made:**")
            for change in changes:
                saving = change.get("saving", 0)
                st.markdown(f"""
                <div class="card" style="border-left:4px solid #16a34a;">
                    <span style="color:#dc2626;">~~{change.get('original','')}~~</span>
                    &nbsp;→&nbsp;
                    <span style="color:#16a34a; font-weight:600;">{change.get('optimized','')}</span>
                    &nbsp;&nbsp;<span style="background:#dcfce7; color:#15803d; border-radius:12px; padding:2px 8px; font-size:0.8rem;">Save {utils.format_inr(saving)}</span>
                </div>
                """, unsafe_allow_html=True)

        tips = opt.get("additional_tips", [])
        if tips:
            st.markdown("**Additional Tips:**")
            for tip in tips:
                st.markdown(f"💡 {tip}")

        # Optimized breakdown chart
        if HAS_PLOTLY:
            opt_bb = opt.get("optimized_budget_breakdown", {})
            orig_bb = itin.get("budget_breakdown", {})
            comparison = budget_service.compare_budgets(orig_bb, opt_bb)
            line_items = comparison.get("line_items", {})

            if line_items:
                cat_labels = [label_map.get(k, k) for k in line_items]
                orig_vals = [line_items[k]["original"] for k in line_items]
                opt_vals  = [line_items[k]["optimized"] for k in line_items]

                fig_compare = go.Figure()
                fig_compare.add_trace(go.Bar(name="Original", x=cat_labels, y=orig_vals, marker_color="#f59e0b"))
                fig_compare.add_trace(go.Bar(name="Optimized", x=cat_labels, y=opt_vals, marker_color="#16a34a"))
                fig_compare.update_layout(
                    barmode="group", title="Original vs Optimized Costs",
                    height=350, paper_bgcolor="white", plot_bgcolor="white",
                    yaxis_title="Amount (₹)", font=dict(family="Inter, sans-serif"),
                    legend=dict(orientation="h", yanchor="bottom", y=1.02),
                    margin=dict(t=30, b=10, l=10, r=10),
                )
                fig_compare.update_yaxes(gridcolor="#f1f5f9")
                st.plotly_chart(fig_compare, use_container_width=True)

    # Re-optimize button
    st.divider()
    if st.button("⚡ Optimize My Budget", type="primary"):
        with st.spinner("Analyzing for savings…"):
            try:
                opt_data, _ = ai_service.optimize_budget(itin, trip)
                st.session_state.optimized_data = opt_data
                st.session_state.show_optimization = True
                st.rerun()
            except Exception as exc:
                st.error(f"Optimization failed: {exc}")


# ─────────────────────────────────────────────────────────
# MAP PAGE
# ─────────────────────────────────────────────────────────
def render_map():
    st.markdown('<div class="section-heading">🗺️ Interactive Map</div>', unsafe_allow_html=True)

    if not st.session_state.current_itinerary:
        st.info("No itinerary loaded. Go to **Plan Your Trip** first.")
        return

    itin = st.session_state.current_itinerary
    trip = st.session_state.current_trip_data
    destination = trip.get("destination", "")

    st.markdown(f"""
    <div class="card">
        <b>📍 {destination}</b> — Your itinerary groups nearby attractions together to 
        reduce travel time and transportation costs.
        <br><span style="font-size:0.85rem; color:#64748b;">
        Each colour represents a different day. Click any marker for details.
        </span>
    </div>
    """, unsafe_allow_html=True)

    markers = travel_service.extract_map_markers(itin, destination)

    try:
        import folium
        from streamlit_folium import st_folium

        folium_map = map_service.build_itinerary_map(itin, destination)
        if folium_map:
            st_folium(folium_map, use_container_width=True, height=520)
        else:
            st.warning("Map could not be generated.")
    except ImportError:
        # Fallback: show coordinate table
        st.warning("📦 Install `folium` and `streamlit-folium` for interactive maps: `pip install folium streamlit-folium`")
        if markers:
            st.markdown("**Locations list (coordinates):**")
            import pandas as pd
            df = pd.DataFrame([{
                "Name": m["name"],
                "Category": m["category"],
                "Day": m.get("day", "—"),
                "Cost": utils.format_inr(m["cost"]) if not m["is_free"] else "Free",
                "Latitude": m["lat"],
                "Longitude": m["lon"],
            } for m in markers if m.get("lat") and m.get("lon")])
            st.dataframe(df, use_container_width=True, hide_index=True)

    # Location list
    if markers:
        st.divider()
        st.markdown("**All Recommended Locations**")
        loc_cols = st.columns(3)
        for i, marker in enumerate(markers[:12]):
            with loc_cols[i % 3]:
                is_free = marker.get("is_free", False)
                badge = '<span class="badge-free">Free</span>' if is_free else f'<span style="color:#92400e; font-weight:600;">₹{marker["cost"]}/person</span>'
                day_info = f"Day {marker['day']}" if marker.get("day") else "All days"
                st.markdown(f"""
                <div class="rec-card">
                    <div class="rec-name">{marker['name']}</div>
                    <div class="rec-cat">📌 {marker['category']} · {day_info}</div>
                    <div style="margin-top:0.25rem;">{badge}</div>
                    <div class="rec-why">{utils.truncate(marker.get('popup',''), 80)}</div>
                </div>
                """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────
# RECOMMENDATIONS PAGE
# ─────────────────────────────────────────────────────────
def render_recommendations():
    st.markdown('<div class="section-heading">⭐ Recommendations</div>', unsafe_allow_html=True)

    if not st.session_state.current_itinerary:
        st.info("Generate a trip plan first to see personalized recommendations.")
        return

    itin = st.session_state.current_itinerary
    trip = st.session_state.current_trip_data

    destination = trip.get("destination", "")
    interests = trip.get("interests", [])

    recs = travel_service.get_recommendations(itin, destination, interests)

    # Filter controls
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        filter_free = st.checkbox("Show Free Only", value=False)
    with col_f2:
        all_cats = sorted({r.get("category", "") for r in recs if r.get("category")})
        cat_filter = st.multiselect("Filter by Category", all_cats, default=[])

    if filter_free:
        recs = [r for r in recs if r.get("is_free")]
    if cat_filter:
        recs = [r for r in recs if r.get("category") in cat_filter]

    if not recs:
        st.info("No recommendations match the current filters.")
        return

    st.markdown(f"Showing **{len(recs)}** recommendations for **{destination}**")
    st.divider()

    rec_cols = st.columns(2)
    for i, rec in enumerate(recs):
        with rec_cols[i % 2]:
            is_free = rec.get("is_free", False)
            student_friendly = rec.get("student_friendly", False)
            cost = rec.get("estimated_cost", 0)
            cost_html = '<span class="badge-free">🆓 Free</span>' if is_free else f'<span style="color:#b45309; font-weight:600;">₹{cost}/person</span>'
            student_html = '<span class="badge-student">🎓 Student-friendly</span>' if student_friendly else ""
            category = rec.get("category", "")
            emoji = utils.INTEREST_EMOJI.get(category, "📍")
            st.markdown(f"""
            <div class="rec-card">
                <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                    <div class="rec-name">{emoji} {rec.get('name','')}</div>
                    <div>{cost_html}</div>
                </div>
                <div class="rec-cat">{category}</div>
                <div class="rec-why">{rec.get('why_recommended','')}</div>
                <div style="margin-top:0.5rem;">{student_html}</div>
            </div>
            """, unsafe_allow_html=True)

    # Destination food recommendations
    dest_data = get_destination(destination)
    if dest_data and dest_data.get("food"):
        st.divider()
        st.markdown("### 🍽️ Food Recommendations")
        food_items = dest_data["food"]
        food_cols = st.columns(3)
        for i, food in enumerate(food_items):
            with food_cols[i % 3]:
                st.markdown(f"""
                <div class="card">
                    <div style="font-weight:600; color:#1e293b;">{food['name']}</div>
                    <div style="font-size:0.8rem; color:#2563eb; margin:0.2rem 0;">{food['type']} · {food['category']}</div>
                    <div style="font-weight:600; color:#16a34a;">~₹{food['avg_cost']}/serving</div>
                </div>
                """, unsafe_allow_html=True)

    # Cost-saving tips
    tips = itin.get("cost_saving_tips", [])
    if tips:
        st.divider()
        st.markdown("### 💡 Cost-Saving Tips")
        for tip in tips:
            st.markdown(f'<div class="tip-box">💡 {tip}</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────
# SAVED TRIPS PAGE
# ─────────────────────────────────────────────────────────
def render_saved_trips():
    st.markdown('<div class="section-heading">💾 Saved Trips</div>', unsafe_allow_html=True)

    trips = database.get_all_trips()

    if not trips:
        st.info("No saved trips yet. Generate and save an itinerary to see it here.")
        if st.button("🗺️ Plan a Trip"):
            st.session_state.page = "plan"
            st.rerun()
        return

    st.markdown(f"You have **{len(trips)}** saved trip(s).")
    st.divider()

    for trip_row in trips:
        card = utils.get_trip_card_data(trip_row)
        col_main, col_actions = st.columns([5, 2])

        with col_main:
            interests_str = ", ".join(card["interests"][:4]) if card["interests"] else "General"
            budget_info = utils.format_inr(card["total_budget"])
            cost_info = utils.format_inr(card["estimated_cost"])
            st.markdown(f"""
            <div class="trip-card">
                <div class="trip-dest">✈️ {card['origin']} → {card['destination']}</div>
                <div class="trip-meta">📅 {card['start_date']} – {card['end_date']} &nbsp;·&nbsp; {card['num_days']} days &nbsp;·&nbsp; 👥 {card['num_travelers']} traveler(s)</div>
                <div class="trip-meta">💰 Budget: {budget_info} &nbsp;·&nbsp; 📊 Estimated: {cost_info}</div>
                <div class="trip-meta">🎯 {interests_str}</div>
                <div style="font-size:0.75rem; color:#64748b; margin-top:0.4rem;">Saved on {card['created_at']}</div>
            </div>
            """, unsafe_allow_html=True)

        with col_actions:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("📂 Open", key=f"open_{card['id']}"):
                _load_saved_trip(card["id"])
            if st.button("🗑️ Delete", key=f"del_{card['id']}"):
                if database.delete_trip(card["id"]):
                    st.success(f"Trip to {card['destination']} deleted.")
                    st.rerun()

        st.divider()


# ─────────────────────────────────────────────────────────
# Helper: save current trip
# ─────────────────────────────────────────────────────────
def _save_current_trip():
    itin = st.session_state.current_itinerary
    trip = st.session_state.current_trip_data
    if not itin or not trip:
        st.error("Nothing to save.")
        return
    try:
        prefs = {
            "transport_mode": trip.get("transport_mode"),
            "accommodation_type": trip.get("accommodation_type"),
            "food_preference": trip.get("food_preference"),
            "travel_style": trip.get("travel_style"),
        }
        trip_id = database.save_trip(
            destination=trip["destination"],
            origin=trip["origin"],
            start_date=trip["start_date"],
            end_date=trip["end_date"],
            num_travelers=trip["num_travelers"],
            total_budget=trip["total_budget"],
            interests=trip.get("interests", []),
            preferences=prefs,
            itinerary_data=travel_service.serialize_itinerary(itin),
            estimated_cost=itin.get("total_cost", 0),
        )
        st.success(f"✅ Trip saved! (ID #{trip_id})")
    except Exception as exc:
        st.error(f"Failed to save trip: {exc}")


def _load_saved_trip(trip_id: int):
    row = database.get_trip_by_id(trip_id)
    if not row:
        st.error("Trip not found.")
        return
    try:
        itin = utils.safe_json_loads(row.get("itinerary_json", "{}"), {})
        prefs_raw = row.get("preferences", "{}")
        prefs = utils.safe_json_loads(prefs_raw, {}) if isinstance(prefs_raw, str) else prefs_raw
        interests_raw = row.get("interests", "[]")
        interests = utils.safe_json_loads(interests_raw, []) if isinstance(interests_raw, str) else interests_raw

        sd = row["start_date"]
        ed = row["end_date"]
        num_days = utils.num_days_from_dates(sd, ed)

        trip_data = travel_service.build_trip_data_dict(
            origin=row["origin"],
            destination=row["destination"],
            start_date=sd,
            end_date=ed,
            num_travelers=row["num_travelers"],
            total_budget=row["total_budget"],
            daily_budget=row["total_budget"] / max(1, num_days),
            transport_mode=prefs.get("transport_mode", "Bus"),
            accommodation_type=prefs.get("accommodation_type", "Budget Hotel"),
            interests=interests,
            food_preference=prefs.get("food_preference", "No preference"),
            travel_style=prefs.get("travel_style", "Budget-friendly"),
        )
        budget_summary = budget_service.calculate_budget_summary(itin, trip_data)

        st.session_state.current_itinerary = itin
        st.session_state.current_trip_data = trip_data
        st.session_state.current_budget_summary = budget_summary
        st.session_state.current_is_ai = False
        st.session_state.optimized_data = None
        st.session_state.show_optimization = False
        st.session_state.page = "itinerary"
        st.success(f"✅ Trip to {row['destination']} loaded!")
        st.rerun()
    except Exception as exc:
        st.error(f"Failed to load trip: {exc}")


# ─────────────────────────────────────────────────────────
# Main router
# ─────────────────────────────────────────────────────────
def main():
    render_sidebar()
    page = st.session_state.get("page", "home")

    if page == "home":
        render_home()
    elif page == "plan":
        render_plan()
    elif page == "itinerary":
        render_itinerary()
    elif page == "budget":
        render_budget()
    elif page == "map":
        render_map()
    elif page == "recommendations":
        render_recommendations()
    elif page == "saved_trips":
        render_saved_trips()
    else:
        render_home()


if __name__ == "__main__":
    main()
