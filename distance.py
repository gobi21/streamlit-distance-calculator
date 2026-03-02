import streamlit as st
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import pandas as pd
import time

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="World Distance Calculator", layout="centered")

st.title("🌍 World Distance Calculator")
st.write("Find distance (in KM) between two locations using ZIP code or Place Name.")

# -------------------------------
# Country List (expandable)
# -------------------------------
countries = [
    "Singapore",
    "India",
    "United States",
    "United Kingdom",
    "Australia",
    "Canada",
    "Germany",
    "France",
    "Japan",
    "Malaysia"
]

# -------------------------------
# User Inputs
# -------------------------------
country = st.selectbox("Select Country", countries)

start_location = st.text_input("Enter Start Location (Zip / Place Name)")
end_location = st.text_input("Enter End Location (Zip / Place Name)")

# -------------------------------
# Geocoder Setup
# -------------------------------
geolocator = Nominatim(user_agent="distance_calculator_app")

def get_coordinates(location, country):
    try:
        full_query = f"{location}, {country}"
        location_data = geolocator.geocode(full_query, timeout=10)
        if location_data:
            return (location_data.latitude, location_data.longitude)
        return None
    except Exception as e:
        return None

# -------------------------------
# Calculate Button
# -------------------------------
if st.button("Calculate Distance"):

    if not start_location or not end_location:
        st.error("Please enter both start and end locations.")
    else:
        with st.spinner("Fetching coordinates..."):
            time.sleep(1)

            start_coords = get_coordinates(start_location, country)
            end_coords = get_coordinates(end_location, country)

        if not start_coords:
            st.error("Start location not found.")
        elif not end_coords:
            st.error("End location not found.")
        else:
            # Calculate distance
            distance_km = geodesic(start_coords, end_coords).kilometers

            st.success(f"Distance: {distance_km:.2f} KM")

            # Show Coordinates
            st.write("### 📍 Coordinates")
            st.write(f"Start: {start_coords}")
            st.write(f"End: {end_coords}")

            # Show Map
            map_data = pd.DataFrame(
                {
                    "lat": [start_coords[0], end_coords[0]],
                    "lon": [start_coords[1], end_coords[1]],
                }
            )
            st.map(map_data)