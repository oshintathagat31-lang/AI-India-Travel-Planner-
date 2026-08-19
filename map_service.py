"""
Map Service — builds interactive Folium maps for the AI Travel Planner.
Falls back gracefully when Folium is unavailable.
"""

from typing import Optional

# Colour palette per category
CATEGORY_COLORS = {
    "Beaches": "blue",
    "Nature": "green",
    "History": "red",
    "Culture": "purple",
    "Adventure": "orange",
    "Spiritual places": "lightred",
    "Shopping": "pink",
    "Food": "cadetblue",
    "Museums": "darkblue",
    "Nightlife": "darkpurple",
    "Local experiences": "gray",
    "Wildlife": "darkgreen",
    "Photography": "lightblue",
    "Destination": "black",
}

CATEGORY_ICONS = {
    "Beaches": "tint",
    "Nature": "leaf",
    "History": "university",
    "Culture": "home",
    "Adventure": "flash",
    "Spiritual places": "star",
    "Shopping": "shopping-cart",
    "Food": "cutlery",
    "Museums": "book",
    "Nightlife": "music",
    "Local experiences": "map-marker",
    "Wildlife": "paw",
    "Photography": "camera",
    "Destination": "flag",
}

DAY_COLORS = ["red", "blue", "green", "purple", "orange", "darkred", "darkblue",
              "darkgreen", "cadetblue", "darkpurple", "white", "pink", "lightblue"]


def build_map(
    markers: list[dict],
    centre_lat: float,
    centre_lon: float,
    zoom: int = 12,
    colour_by: str = "category",   # "category" or "day"
) -> Optional[object]:
    """
    Build a Folium map with markers.

    Args:
        markers:    List of marker dicts (from travel_service.extract_map_markers)
        centre_lat: Initial map centre latitude
        centre_lon: Initial map centre longitude
        zoom:       Initial zoom level
        colour_by:  "category" colours markers by type; "day" colours by itinerary day

    Returns:
        folium.Map object or None if Folium is not installed.
    """
    try:
        import folium
    except ImportError:
        return None

    m = folium.Map(
        location=[centre_lat, centre_lon],
        zoom_start=zoom,
        tiles="OpenStreetMap",
    )

    for marker in markers:
        lat = marker.get("lat")
        lon = marker.get("lon")
        if not lat or not lon:
            continue

        category = marker.get("category", "")
        day_num = marker.get("day")
        name = marker.get("name", "Location")
        cost = marker.get("cost", 0)
        is_free = marker.get("is_free", False)
        popup_text = marker.get("popup", "")

        if colour_by == "day" and day_num is not None:
            color = DAY_COLORS[(day_num - 1) % len(DAY_COLORS)]
        else:
            color = CATEGORY_COLORS.get(category, "gray")

        icon_name = CATEGORY_ICONS.get(category, "info-sign")

        cost_str = "Free" if is_free else f"₹{cost}/person"
        day_str = f"<br><b>Day:</b> {day_num}" if day_num else ""
        popup_html = f"""
            <div style="min-width:160px; font-family:sans-serif; font-size:13px;">
                <b style="font-size:14px;">{name}</b><br>
                <span style="color:#666;">{category}</span>{day_str}<br>
                <b>Cost:</b> {cost_str}<br>
                {f'<i style="color:#555;">{popup_text[:120]}...</i>' if len(popup_text) > 120 else f'<i style="color:#555;">{popup_text}</i>'}
            </div>
        """

        folium.Marker(
            location=[lat, lon],
            popup=folium.Popup(popup_html, max_width=250),
            tooltip=name,
            icon=folium.Icon(color=color, icon=icon_name, prefix="fa"),
        ).add_to(m)

    return m


def get_map_html(folium_map) -> str:
    """Convert a Folium map to an HTML string for Streamlit rendering."""
    if folium_map is None:
        return "<p>Map not available. Install folium: <code>pip install folium</code></p>"
    import io
    data = io.BytesIO()
    folium_map.save(data, close_file=False)
    return data.getvalue().decode()


def build_itinerary_map(itinerary_data: dict, destination: str) -> Optional[object]:
    """
    Convenience wrapper: build a map from an itinerary dict.
    Returns the Folium map or None.
    """
    from travel_service import extract_map_markers
    from data.destinations import get_destination

    markers = extract_map_markers(itinerary_data, destination)
    dest = get_destination(destination)
    if dest:
        coords = dest.get("coordinates", {})
        lat = coords.get("lat", 20.5937)
        lon = coords.get("lon", 78.9629)
    else:
        lat, lon = 20.5937, 78.9629  # India centre

    return build_map(markers, lat, lon, zoom=12, colour_by="day")


def get_destination_centre(destination: str) -> tuple[float, float]:
    """Return (lat, lon) for a destination, defaulting to India centre."""
    from data.destinations import get_destination
    dest = get_destination(destination)
    if dest:
        coords = dest.get("coordinates", {})
        return coords.get("lat", 20.5937), coords.get("lon", 78.9629)
    return 20.5937, 78.9629
