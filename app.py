import streamlit as st
import pandas as pd

# 1. Page Configuration
st.set_page_config(page_title="DONKI CME Catalogue", layout="wide")
st.title("☀️ NASA DONKI Coronal Mass Ejection (CME) Catalogue")
st.markdown("Interactive search and filtering tool for CME events (Days 5–6).")

# 2. Loading the saved CSV from Days 3-4
@st.cache_data
def load_data():
    df = pd.read_csv("donki_cme_catalogue.csv")
    df["start time (UTC)"] = pd.to_datetime(df["start time (UTC)"], utc=True)
    # Full angular width is 2 * half-angle
    df["angular_width"] = df["half-angle"] * 2
    
    # Explicit Halo Classification Rule (Module Requirement):
    # - Full Halo: angular width >= 360 degrees
    # - Partial Halo: 120 <= angular width < 360 degrees
    # - Normal: angular width < 120 degrees
    # - Unknown: missing (NaN) half-angle measurement
    def classify_halo(width):
        if pd.isna(width):
            return "Unknown (NaN)"
        elif width >= 360:
            return "Full Halo (>=360°)"
        elif width >= 120:
            return "Partial Halo (120°–359°)"
        else:
            return "Normal (<120°)"
            
    df["halo_status"] = df["angular_width"].apply(classify_halo)
    return df

df = load_data()

# Displaying the stated classification rule clearly in the UI
st.info(
    "**Halo Classification Rule:** Full Halo = full angular width ≥ 360° (`half-angle ≥ 180°`), "
    "Partial Halo = 120° to 359°, Normal = < 120°, Unknown = missing measurement (`NaN`)."
)

# 3. Sidebar Filters
st.sidebar.header("🔍 Filter CME Events")

# Search by Event ID
id_query = st.sidebar.text_input("Search by Event ID (partial or exact):", placeholder="e.g. 2024-05-01T06:36:00-CME-001")

# Date range filter
min_date = df["start time (UTC)"].min().date()
max_date = df["start time (UTC)"].max().date()
date_range = st.sidebar.date_input("Date Range (UTC):", value=(min_date, max_date), min_value=min_date, max_value=max_date)

# Fixed 0 to 3500 km/s speed slider
min_speed_filter = st.sidebar.slider("Minimum Speed (km/s):", min_value=0, max_value=3500, value=0, step=50)
include_missing_speed = st.sidebar.checkbox("Include events with missing (NaN) speed", value=True)

# Angular width slider (starts at 0)
min_width_filter = st.sidebar.slider("Minimum Angular Width (degrees):", min_value=0, max_value=360, value=0, step=10)
include_missing_width = st.sidebar.checkbox("Include events with missing (NaN) width", value=True)

# list of all 4 Halo Status options 
ALL_HALO_OPTIONS = [
    "Full Halo (>=360°)",
    "Partial Halo (120°–359°)",
    "Normal (<120°)",
    "Unknown (NaN)"
]
selected_halos = st.sidebar.multiselect("Halo Status:", options=ALL_HALO_OPTIONS, default=ALL_HALO_OPTIONS)

# 4. Apply Filters Carefully (Handling NaNs Explicitly)
filtered_df = df.copy()

if id_query:
    filtered_df = filtered_df[filtered_df["event ID"].str.contains(id_query.strip(), case=False, na=False)]

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_d, end_d = date_range
    filtered_df = filtered_df[
        (filtered_df["start time (UTC)"].dt.date >= start_d) &
        (filtered_df["start time (UTC)"].dt.date <= end_d)
    ]

if include_missing_speed:
    filtered_df = filtered_df[(filtered_df["speed"] >= min_speed_filter) | (filtered_df["speed"].isna())]
else:
    filtered_df = filtered_df[filtered_df["speed"] >= min_speed_filter]

if include_missing_width:
    filtered_df = filtered_df[(filtered_df["angular_width"] >= min_width_filter) | (filtered_df["angular_width"].isna())]
else:
    filtered_df = filtered_df[filtered_df["angular_width"] >= min_width_filter]

filtered_df = filtered_df[filtered_df["halo_status"].isin(selected_halos)]

# 5. Main Catalogue Table View
st.subheader(f"Matching CME Events ({len(filtered_df)} of {len(df)} total)")
st.dataframe(filtered_df, use_container_width=True)

st.divider()

# 6. Single-Event Detail View & Adopted Storm Check
st.subheader("🔎 Single-Event Inspector & Adopted Storm Check")

# Pre-select your adopted storm by default if it exists in the table
adopted_id = "2024-05-01T06:36:00-CME-001"
event_list = df["event ID"].tolist()
default_index = event_list.index(adopted_id) if adopted_id in event_list else 0

selected_event_id = st.selectbox("Select an Event ID to inspect all fields:", options=event_list, index=default_index)
event_row = df[df["event ID"] == selected_event_id].iloc[0]

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Recorded Values")
    st.write(f"**Event ID:** `{event_row['event ID']}`")
    st.write(f"**Start Time (UTC):** {event_row['start time (UTC)']}")
    st.write(f"**Speed:** {event_row['speed']} km/s" if pd.notna(event_row['speed']) else "**Speed:** `Missing (NaN)`")
    st.write(f"**Half-Angle:** {event_row['half-angle']}°" if pd.notna(event_row['half-angle']) else "**Half-Angle:** `Missing (NaN)`")
    st.write(f"**Full Angular Width:** {event_row['angular_width']}°" if pd.notna(event_row['angular_width']) else "**Full Angular Width:** `Missing (NaN)`")
    st.write(f"**Halo Classification:** {event_row['halo_status']}")
    st.write(f"**Latitude:** {event_row['latitude']}°" if pd.notna(event_row['latitude']) else "**Latitude:** `Missing (NaN)`")
    st.write(f"**Longitude:** {event_row['longitude']}°" if pd.notna(event_row['longitude']) else "**Longitude:** `Missing (NaN)`")
    st.write(f"**Data Source:** {event_row['data source']}")

with col2:
    st.markdown("### Data Completeness & Missing Fields")
    key_columns = ["event ID", "start time (UTC)", "speed", "half-angle", "latitude", "longitude", "data source"]
    missing_fields = [col for col in key_columns if pd.isna(event_row[col])]
    
    if missing_fields:
        st.warning(f"**Missing Fields ({len(missing_fields)}):** {', '.join(missing_fields)}")
    else:
        st.success("**Complete Record:** No missing fields (`NaN`) for this event!")