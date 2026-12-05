# import streamlit as st
# import pandas as pd

# # 1. Page Configuration
# st.set_page_config(page_title="DONKI CME Catalogue", layout="wide")
# st.title("☀️ NASA DONKI Coronal Mass Ejection (CME) Catalogue")
# st.markdown("Interactive search and filtering tool for CME events (Days 5–6).")

# # 2. Loading the saved CSV from Days 3-4
# @st.cache_data
# def load_data():
#     df = pd.read_csv("donki_cme_catalogue.csv")
#     df["start time (UTC)"] = pd.to_datetime(df["start time (UTC)"], utc=True)
#     # Full angular width is 2 * half-angle
#     df["angular_width"] = df["half-angle"] * 2
    
#     # Explicit Halo Classification Rule (Module Requirement):
#     # - Full Halo: angular width >= 360 degrees
#     # - Partial Halo: 120 <= angular width < 360 degrees
#     # - Normal: angular width < 120 degrees
#     # - Unknown: missing (NaN) half-angle measurement
#     def classify_halo(width):
#         if pd.isna(width):
#             return "Unknown (NaN)"
#         elif width >= 360:
#             return "Full Halo (>=360°)"
#         elif width >= 120:
#             return "Partial Halo (120°–359°)"
#         else:
#             return "Normal (<120°)"
            
#     df["halo_status"] = df["angular_width"].apply(classify_halo)
#     return df

# df = load_data()

# # Displaying the stated classification rule clearly in the UI
# st.info(
#     "**Halo Classification Rule:** Full Halo = full angular width ≥ 360° (`half-angle ≥ 180°`), "
#     "Partial Halo = 120° to 359°, Normal = < 120°, Unknown = missing measurement (`NaN`)."
# )

# # 3. Sidebar Filters
# st.sidebar.header("🔍 Filter CME Events")

# # Search by Event ID
# id_query = st.sidebar.text_input("Search by Event ID (partial or exact):", placeholder="e.g. 2024-05-01T06:36:00-CME-001")

# # Date range filter
# min_date = df["start time (UTC)"].min().date()
# max_date = df["start time (UTC)"].max().date()
# date_range = st.sidebar.date_input("Date Range (UTC):", value=(min_date, max_date), min_value=min_date, max_value=max_date)

# # Fixed 0 to 3500 km/s speed slider
# min_speed_filter = st.sidebar.slider("Minimum Speed (km/s):", min_value=0, max_value=3500, value=0, step=50)
# include_missing_speed = st.sidebar.checkbox("Include events with missing (NaN) speed", value=True)

# # Angular width slider (starts at 0)
# min_width_filter = st.sidebar.slider("Minimum Angular Width (degrees):", min_value=0, max_value=360, value=0, step=10)
# include_missing_width = st.sidebar.checkbox("Include events with missing (NaN) width", value=True)

# # list of all 4 Halo Status options 
# ALL_HALO_OPTIONS = [
#     "Full Halo (>=360°)",
#     "Partial Halo (120°–359°)",
#     "Normal (<120°)",
#     "Unknown (NaN)"
# ]
# selected_halos = st.sidebar.multiselect("Halo Status:", options=ALL_HALO_OPTIONS, default=ALL_HALO_OPTIONS)

# # 4. Apply Filters Carefully (Handling NaNs Explicitly)
# filtered_df = df.copy()

# if id_query:
#     filtered_df = filtered_df[filtered_df["event ID"].str.contains(id_query.strip(), case=False, na=False)]

# if isinstance(date_range, tuple) and len(date_range) == 2:
#     start_d, end_d = date_range
#     filtered_df = filtered_df[
#         (filtered_df["start time (UTC)"].dt.date >= start_d) &
#         (filtered_df["start time (UTC)"].dt.date <= end_d)
#     ]

# if include_missing_speed:
#     filtered_df = filtered_df[(filtered_df["speed"] >= min_speed_filter) | (filtered_df["speed"].isna())]
# else:
#     filtered_df = filtered_df[filtered_df["speed"] >= min_speed_filter]

# if include_missing_width:
#     filtered_df = filtered_df[(filtered_df["angular_width"] >= min_width_filter) | (filtered_df["angular_width"].isna())]
# else:
#     filtered_df = filtered_df[filtered_df["angular_width"] >= min_width_filter]

# filtered_df = filtered_df[filtered_df["halo_status"].isin(selected_halos)]

# # 5. Main Catalogue Table View
# st.subheader(f"Matching CME Events ({len(filtered_df)} of {len(df)} total)")
# st.dataframe(filtered_df, use_container_width=True)

# st.divider()

# # 6. Single-Event Detail View & Adopted Storm Check
# st.subheader("🔎 Single-Event Inspector & Adopted Storm Check")

# # Pre-select your adopted storm by default if it exists in the table
# adopted_id = "2024-05-01T06:36:00-CME-001"
# event_list = df["event ID"].tolist()
# default_index = event_list.index(adopted_id) if adopted_id in event_list else 0

# selected_event_id = st.selectbox("Select an Event ID to inspect all fields:", options=event_list, index=default_index)
# event_row = df[df["event ID"] == selected_event_id].iloc[0]

# col1, col2 = st.columns(2)

# with col1:
#     st.markdown("### Recorded Values")
#     st.write(f"**Event ID:** `{event_row['event ID']}`")
#     st.write(f"**Start Time (UTC):** {event_row['start time (UTC)']}")
#     st.write(f"**Speed:** {event_row['speed']} km/s" if pd.notna(event_row['speed']) else "**Speed:** `Missing (NaN)`")
#     st.write(f"**Half-Angle:** {event_row['half-angle']}°" if pd.notna(event_row['half-angle']) else "**Half-Angle:** `Missing (NaN)`")
#     st.write(f"**Full Angular Width:** {event_row['angular_width']}°" if pd.notna(event_row['angular_width']) else "**Full Angular Width:** `Missing (NaN)`")
#     st.write(f"**Halo Classification:** {event_row['halo_status']}")
#     st.write(f"**Latitude:** {event_row['latitude']}°" if pd.notna(event_row['latitude']) else "**Latitude:** `Missing (NaN)`")
#     st.write(f"**Longitude:** {event_row['longitude']}°" if pd.notna(event_row['longitude']) else "**Longitude:** `Missing (NaN)`")
#     st.write(f"**Data Source:** {event_row['data source']}")

# with col2:
#     st.markdown("### Data Completeness & Missing Fields")
#     key_columns = ["event ID", "start time (UTC)", "speed", "half-angle", "latitude", "longitude", "data source"]
#     missing_fields = [col for col in key_columns if pd.isna(event_row[col])]
    
#     if missing_fields:
#         st.warning(f"**Missing Fields ({len(missing_fields)}):** {', '.join(missing_fields)}")
#     else:
#         st.success("**Complete Record:** No missing fields (`NaN`) for this event!")
                                              #FOR ENHANCED PART
import streamlit as st
import pandas as pd
import numpy as np
import requests
import io

# 1. Page Configuration
st.set_page_config(page_title="DONKI + CDAW CME Catalogue", layout="wide")
st.title("☀️ NASA DONKI + CDAW CME Catalogue")
st.markdown("Interactive search, cross-catalogue matching (±2h window), and storm cards (Days 5–6 enhanced+advanced).")

# 2. Loading DONKI CSV and Compute Completeness Score
@st.cache_data
def load_donki_data():
    df = pd.read_csv("donki_cme_catalogue.csv")
    df["start time (UTC)"] = pd.to_datetime(df["start time (UTC)"], utc=True)
    df["angular_width"] = df["half-angle"] * 2

    # Explicit Halo Classification Rule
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

    # Data-Completeness Score across 5 core physical/metadata fields
    score_cols = ["start time (UTC)", "speed", "half-angle", "latitude", "longitude"]
    df["completeness_score"] = df[score_cols].notna().mean(axis=1) * 100
    return df

# 3. Fetching & Parsing CDAW SOHO/LASCO Text Catalogue (Cached locally for 24h)
@st.cache_data(ttl=86400)
def load_cdaw_data():
    """
    Downloads the official CDAW SOHO/LASCO universal catalogue text file
    and extracts Date, Time, CPA, Full Width, and Linear Speed.
    """
    url = "https://cdaw.gsfc.nasa.gov/CME_list/UNIVERSAL_ver2/text_ver/univ_all.txt"
    try:
        resp = requests.get(url, timeout=20)
        resp.raise_for_status()
    except Exception as e:
        return pd.DataFrame(), str(e)

    rows = []
    for line in resp.text.splitlines():
        parts = line.split()
        # Data rows start with YYYY/MM/DD and HH:MM:SS
        if len(parts) >= 5 and len(parts[0]) == 10 and parts[0][4] == "/":
            try:
                dt_str = f"{parts[0]} {parts[1]}"
                cpa = np.nan if parts[2] in ("Halo", "----", "NaN") else float(parts[2])
                width = float(parts[3]) if parts[3] not in ("----", "NaN") else np.nan
                speed = float(parts[4]) if parts[4] not in ("----", "NaN") else np.nan
                rows.append({
                    "cdaw_time": pd.to_datetime(dt_str, format="%Y/%m/%d %H:%M:%S", utc=True),
                    "cdaw_cpa": cpa,
                    "cdaw_width": width,
                    "cdaw_speed": speed,
                })
            except ValueError:
                continue

    cdaw_df = pd.DataFrame(rows).sort_values("cdaw_time").reset_index(drop=True)
    return cdaw_df, None

df_donki = load_donki_data()
df_cdaw, cdaw_error = load_cdaw_data()

# 4. Matching DONKI to Closest CDAW Event Within ±2 Hours(my chosen range for matching)
if not df_cdaw.empty:
    df_sorted = df_donki.sort_values("start time (UTC)").reset_index(drop=True)
    df = pd.merge_asof(
        df_sorted,
        df_cdaw,
        left_on="start time (UTC)",
        right_on="cdaw_time",
        direction="nearest",
        tolerance=pd.Timedelta(hours=2)
    )
    df["time_diff_min"] = (df["cdaw_time"] - df["start time (UTC)"]).dt.total_seconds() / 60.0
    df["cdaw_matched"] = df["cdaw_time"].notna()
else:
    df = df_donki.copy()
    df["cdaw_matched"] = False
    st.warning(f"Could not fetch live CDAW catalogue ({cdaw_error}). Showing DONKI records only.")

st.info(
    "**Halo Rule:** Full Halo ≥ 360° (`half-angle ≥ 180°`), Partial Halo = 120°–359°, Normal < 120°.  \n"
    "**Cross-Catalogue Matching Rule:** Nearest CDAW SOHO/LASCO C2 first-appearance within **±2 hours** of DONKI onset."
)

# 5. Sidebar Filters
st.sidebar.header("🔍 Filter CME Events")
id_query = st.sidebar.text_input("Search by Event ID:", placeholder="e.g. 2024-05-01T06:36:00-CME-001")

min_date = df["start time (UTC)"].min().date()
max_date = df["start time (UTC)"].max().date()
date_range = st.sidebar.date_input("Date Range (UTC):", value=(min_date, max_date), min_value=min_date, max_value=max_date)

min_speed_filter = st.sidebar.slider("Minimum Speed (km/s):", min_value=0, max_value=3500, value=0, step=50)
include_missing_speed = st.sidebar.checkbox("Include missing (NaN) speed", value=True)

min_width_filter = st.sidebar.slider("Minimum Angular Width (deg):", min_value=0, max_value=360, value=0, step=10)
include_missing_width = st.sidebar.checkbox("Include missing (NaN) width", value=True)

ALL_HALO_OPTIONS = ["Full Halo (>=360°)", "Partial Halo (120°–359°)", "Normal (<120°)", "Unknown (NaN)"]
selected_halos = st.sidebar.multiselect("Halo Status:", options=ALL_HALO_OPTIONS, default=ALL_HALO_OPTIONS)
only_cdaw_matched = st.sidebar.checkbox("Only show events matched in CDAW (±2h)", value=False)

# Applying Filters
filtered_df = df.copy()
if id_query:
    filtered_df = filtered_df[filtered_df["event ID"].str.contains(id_query.strip(), case=False, na=False)]
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df["start time (UTC)"].dt.date >= date_range[0]) &
        (filtered_df["start time (UTC)"].dt.date <= date_range[1])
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
if only_cdaw_matched:
    filtered_df = filtered_df[filtered_df["cdaw_matched"]]

# 6. Catalogue Table
matched_count = int(filtered_df["cdaw_matched"].sum())
st.subheader(f"Matching CME Events ({len(filtered_df)} shown | {matched_count} matched with CDAW ±2h)")
st.dataframe(filtered_df, use_container_width=True)

st.divider()

# 7. Visual Storm Card & Cross-Catalogue Comparison
st.subheader("🪪 Storm Card & Cross-Catalogue Comparison")

adopted_id = "2024-05-01T06:36:00-CME-001"
event_list = df["event ID"].tolist()
default_idx = event_list.index(adopted_id) if adopted_id in event_list else 0

selected_id = st.selectbox("Select an Event ID to render its Storm Card:", options=event_list, index=default_idx)
row = df[df["event ID"] == selected_id].iloc[0]

with st.container(border=True):
    header_col, score_col = st.columns([3, 1])
    with header_col:
        st.markdown(f"### 🌪️ `{row['event ID']}`")
        st.caption(f"Onset Time (DONKI UTC): **{row['start time (UTC)']}** | Classification: **{row['halo_status']}**")
    with score_col:
        score = int(row["completeness_score"])
        st.metric("Completeness Score", f"{score}%")
        st.progress(score / 100.0)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("DONKI Speed", f"{row['speed']:.0f} km/s" if pd.notna(row["speed"]) else "NaN")
    c2.metric("Full Angular Width", f"{row['angular_width']:.0f}°" if pd.notna(row["angular_width"]) else "NaN")
    
    dir_str = f"Lat {row['latitude']:.0f}°, Lon {row['longitude']:.0f}°" if (pd.notna(row["latitude"]) and pd.notna(row["longitude"])) else "Missing (NaN)"
    c3.metric("Source Location", dir_str)
    
    if row["cdaw_matched"]:
        c4.metric("CDAW LASCO Match", f"{row['cdaw_speed']:.0f} km/s" if pd.notna(row["cdaw_speed"]) else "Matched", delta=f"{row['time_diff_min']:+.0f} min offset")
    else:
        c4.metric("CDAW LASCO Match", "No match (±2h)")

    # Explicit Missing Fields & Cross-Catalogue Notes
    key_fields = ["event ID", "start time (UTC)", "speed", "half-angle", "latitude", "longitude"]
    missing = [f for f in key_fields if pd.isna(row[f])]
    if missing:
        st.warning(f"**Missing DONKI Fields ({len(missing)}):** {', '.join(missing)}")
    else:
        st.success("**DONKI Record Complete:** All 6 core fields present.")

    if row["cdaw_matched"]:
        st.info(
            f"**CDAW SOHO/LASCO Comparison:** First C2 appearance at `{row['cdaw_time']}` "
            f"({row['time_diff_min']:+.0f} min from DONKI onset) | "
            f"CDAW Speed: **{row['cdaw_speed']} km/s** | CDAW Full Width: **{row['cdaw_width']}°** | CPA: **{row['cdaw_cpa']}°**"
        )
                                              # FOR ADVANCED PART
        st.divider()

# 8. Advanced Feature: Find Similar Storms (Speed, Angular Width & Source Location)
st.subheader("🧭 Find Similar Storms (Physical Analogues)")
st.markdown(
    "Ranks other CMEs in the catalogue by normalized physical similarity to the selected storm across "
    "**speed**, **full angular width**, and **heliographic source location** (great-circle separation)."
)

def angular_separation_deg(lat1, lon1, lat2, lon2):
    """Computes great-circle angular distance (in degrees) between two heliographic coordinates."""
    if pd.isna(lat1) or pd.isna(lon1) or pd.isna(lat2) or pd.isna(lon2):
        return np.nan
    phi1, phi2 = np.radians(lat1), np.radians(lat2)
    dphi = np.radians(lat2 - lat1)
    dlambda = np.radians(lon2 - lon1)
    a = np.sin(dphi / 2.0) ** 2 + np.cos(phi1) * np.cos(phi2) * np.sin(dlambda / 2.0) ** 2
    return np.degrees(2.0 * np.arcsin(np.minimum(1.0, np.sqrt(a))))

def find_similar_storms(target_row, catalogue_df, top_n=5):
    """Finds the top_n closest CMEs using normalized RMS distance across available physical features."""
    candidates = catalogue_df[catalogue_df["event ID"] != target_row["event ID"]].copy()
    results = []

    for _, cand in candidates.iterrows():
        sq_diffs = []
        used_features = []

        # 1. Normalized speed difference (scale = 500 km/s)
        if pd.notna(target_row["speed"]) and pd.notna(cand["speed"]):
            sq_diffs.append(((cand["speed"] - target_row["speed"]) / 500.0) ** 2)
            used_features.append("Speed")

        # 2. Normalized full angular width difference (scale = 90 deg)
        if pd.notna(target_row["angular_width"]) and pd.notna(cand["angular_width"]):
            sq_diffs.append(((cand["angular_width"] - target_row["angular_width"]) / 90.0) ** 2)
            used_features.append("Width")

        # 3. Normalized heliographic source separation (scale = 45 deg)
        sep_deg = angular_separation_deg(
            target_row["latitude"], target_row["longitude"],
            cand["latitude"], cand["longitude"]
        )
        if pd.notna(sep_deg):
            sq_diffs.append((sep_deg / 45.0) ** 2)
            used_features.append("Location")

        if not sq_diffs:
            continue

        rms_dist = np.sqrt(np.mean(sq_diffs))
        similarity_pct = 100.0 / (1.0 + rms_dist)

        results.append({
            "Similarity": round(similarity_pct, 1),
            "Event ID": cand["event ID"],
            "Start Time (UTC)": cand["start time (UTC)"],
            "Speed (km/s)": cand["speed"],
            "Full Width (deg)": cand["angular_width"],
            "Lat (deg)": cand["latitude"],
            "Lon (deg)": cand["longitude"],
            "Source Sep (deg)": round(sep_deg, 1) if pd.notna(sep_deg) else np.nan,
            "Matched Features": ", ".join(used_features),
        })

    if not results:
        return pd.DataFrame()

    return (
        pd.DataFrame(results)
        .sort_values(by=["Similarity", "Start Time (UTC)"], ascending=[False, False])
        .head(top_n)
        .reset_index(drop=True)
    )

top_k = st.slider("Number of similar storms to display:", min_value=3, max_value=15, value=5)
similar_df = find_similar_storms(row, df, top_n=top_k)

if similar_df.empty:
    st.warning("The selected storm has no numeric speed, width, or location fields to compare against other events.")
else:
    st.dataframe(
        similar_df.style.format({
            "Similarity": "{:.1f}%",
            "Speed (km/s)": "{:.0f}",
            "Full Width (deg)": "{:.0f}",
            "Lat (deg)": "{:.0f}",
            "Lon (deg)": "{:.0f}",
            "Source Sep (deg)": "{:.1f}",
        }, na_rep="NaN"),
        use_container_width=True
    )