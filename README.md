# Chasing Solar Storms: CME Tracking & Forecasting

A Python data pipeline and interactive Streamlit web catalogue for tracking, filtering, and comparing Coronal Mass Ejection (CME) events using NASA's **DONKI** API and the **CDAW SOHO/LASCO** catalogue.

---

## Adopted Storm (Test Case)
* **Event ID:** `2024-05-01T06:36:00-CME-001`
* **Date:** `2024-05-01`

---

## Repository Structure
* `pipeline.ipynb` — Fetches CME and analysis records from NASA's `/DONKI/CME` and `/DONKI/CMEAnalysis` endpoints, deduplicates multiple analyses using `isMostAccurate`, saves a cleaned dataset (`donki_cme_catalogue.csv`), and supports multi-month chunked fetching and local SQLite storage.
* `donki_cme_catalogue.csv` — Cleaned CME catalogue exported from `pipeline.ipynb`.
* `app.py` — Interactive Streamlit application for exploring the CME catalogue, featuring Event ID search, date-range and kinematic sliders, explicit `NaN` handling, halo classification, cross-catalogue matching with CDAW SOHO/LASCO (±2-hour window), visual storm cards with data-completeness scores, and a physical similarity finder.
* `.gitignore` — Excludes sensitive credentials (`.env`), notebook checkpoints, and local binary SQLite databases (`*.db`).

---

## Prerequisites & Setup

1. **Clone the repository:**
   Bash in terminal->
   git clone [https://github.com/rimzhimkudiwal06-alt/cme-tracker.git](https://github.com/rimzhimkudiwal06-alt/cme-tracker.git.
   cd cme-tracker
3. **Install required Python libraries:**
   Bash in terminal->
   pip install pandas requests numpy streamlit python-dotenv
4. **Set up your NASA API key:**
   Register for a free API key at api.nasa.gov.

   Create a .env file in the root cme-tracker directory and add your key:

   update the text
   NASA_API_KEY=your_api_key_here
**How to Run the Code**
1. Run the Data Pipeline (pipeline.ipynb)
Open pipeline.ipynb in VS Code or Jupyter Notebook.

Run all cells sequentially from top to bottom to query NASA DONKI, deduplicate records, and generate donki_cme_catalogue.csv (and optionally populate a local SQLite database).

2. Launch the Interactive CME Catalogue (app.py)
 1) Open a terminal in the cme-tracker folder and run:
    python -m streamlit run app.py
 2) Open the local URL shown in the terminal (typically http://localhost:8501) to filter events, inspect individual storm  cards, compare DONKI vs. CDAW measurements, and find physically similar CMEs. 
 **Classification & Matching Methodology**
   1. Deduplication: When a single CME has multiple /DONKI/CMEAnalysis entries, the record flagged with isMostAccurate == True is retained.
   2. Halo CME Rule: Full Halo = full angular width $\ge 360^\circ$ (half-angle >= 180°), Partial Halo = $120^\circ\text{–}359^\circ$, Normal = $< 120^\circ$, and Unknown = missing (NaN) angular width.
   3. Cross-Catalogue Matching: Each DONKI event is matched to the nearest CDAW SOHO/LASCO C2 first-appearance record within a $\pm 2\text{-hour}$ tolerance window.
