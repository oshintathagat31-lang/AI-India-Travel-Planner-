"""
SQLite database layer for the AI Travel Planner.
Handles all DB operations: initialization, CRUD for saved trips.
"""

import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from typing import Optional

DB_DIR = os.path.join(os.path.dirname(__file__), "database")
DB_PATH = os.path.join(DB_DIR, "travel_planner.db")


def _ensure_dir():
    os.makedirs(DB_DIR, exist_ok=True)


@contextmanager
def _get_conn():
    _ensure_dir()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    """Create tables if they don't already exist."""
    with _get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS saved_trips (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                destination     TEXT    NOT NULL,
                origin          TEXT    NOT NULL,
                start_date      TEXT    NOT NULL,
                end_date        TEXT    NOT NULL,
                num_travelers   INTEGER NOT NULL DEFAULT 1,
                total_budget    REAL    NOT NULL,
                interests       TEXT    NOT NULL DEFAULT '[]',
                preferences     TEXT    NOT NULL DEFAULT '{}',
                itinerary_json  TEXT    NOT NULL DEFAULT '{}',
                estimated_cost  REAL    NOT NULL DEFAULT 0,
                created_at      TEXT    NOT NULL
            )
        """)


def save_trip(
    destination: str,
    origin: str,
    start_date: str,
    end_date: str,
    num_travelers: int,
    total_budget: float,
    interests: list,
    preferences: dict,
    itinerary_data: dict,
    estimated_cost: float,
) -> int:
    """Insert a new saved trip. Returns the new row id."""
    init_db()
    with _get_conn() as conn:
        cursor = conn.execute(
            """
            INSERT INTO saved_trips
                (destination, origin, start_date, end_date, num_travelers,
                 total_budget, interests, preferences, itinerary_json,
                 estimated_cost, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                destination,
                origin,
                start_date,
                end_date,
                num_travelers,
                total_budget,
                json.dumps(interests),
                json.dumps(preferences),
                json.dumps(itinerary_data),
                estimated_cost,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        return cursor.lastrowid


def get_all_trips() -> list[dict]:
    """Return all saved trips as a list of dicts, newest first."""
    init_db()
    with _get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM saved_trips ORDER BY created_at DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def get_trip_by_id(trip_id: int) -> Optional[dict]:
    """Return a single saved trip dict, or None if not found."""
    init_db()
    with _get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM saved_trips WHERE id = ?", (trip_id,)
        ).fetchone()
    return dict(row) if row else None


def delete_trip(trip_id: int) -> bool:
    """Delete a saved trip. Returns True if a row was deleted."""
    init_db()
    with _get_conn() as conn:
        cursor = conn.execute(
            "DELETE FROM saved_trips WHERE id = ?", (trip_id,)
        )
        return cursor.rowcount > 0


def update_trip(trip_id: int, itinerary_data: dict, estimated_cost: float) -> bool:
    """Update the itinerary JSON and cost of an existing trip."""
    init_db()
    with _get_conn() as conn:
        cursor = conn.execute(
            """
            UPDATE saved_trips
               SET itinerary_json = ?, estimated_cost = ?
             WHERE id = ?
            """,
            (json.dumps(itinerary_data), estimated_cost, trip_id),
        )
        return cursor.rowcount > 0
