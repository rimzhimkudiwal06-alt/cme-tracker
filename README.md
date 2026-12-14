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
* `audit.ipynb` —Data Quality Audit analyzing the full **2024** calendar year of DONKI CMEs (`2024-01-01` to `2024-12-31`), including missingness percentages, multi-bin speed and angular-width histograms (`10`, `30`, and `50` bins), halo CME prevalence, a 1:1 DONKI vs. CDAW speed scatter comparison, a 1996–present monthly CDAW solar-cycle time series, and a structured 5-part findings report.
* `.gitignore` — Excludes sensitive credentials (`.env`), notebook checkpoints, and local binary SQLite databases (`*.db`).

---

## Prerequisites & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/rimzhimkudiwal06-alt/cme-tracker.git
   cd cme-tracker
2. **Install required Python libraries:**
   ```bash
   pip install pandas requests numpy streamlit python-dotenv
3. **Set up your NASA API key:**
   Register for a free API key at api.nasa.gov.

   Create a .env file in the root cme-tracker directory and add your key:

   Update the text
   NASA_API_KEY=your_api_key_here
   
->>**How to Run the Code**
1. Run the Data Pipeline (pipeline.ipynb)

Open pipeline.ipynb in VS Code or Jupyter Notebook.

Run all cells sequentially from top to bottom to query NASA DONKI, deduplicate records, and generate donki_cme_catalogue.csv (and optionally populate a local SQLite database).

2. Launch the Interactive CME Catalogue (app.py)

* Open a terminal in the cme-tracker folder and run:
   ```bash
   python -m streamlit run app.py
   ```
* Open the local URL shown in the terminal (typically http://localhost:8501) to filter events, inspect individual storm  cards, compare DONKI vs. CDAW measurements, and find physically similar CMEs.
* Run the Data Quality Audit (audit.ipynb)
Open audit.ipynb in VS Code or Jupyter Notebook.
 Run all cells from top to bottom to reproduce the 2024 missingness analysis, multi-bin speed and angular-width histograms, halo CME counts, DONKI–CDAW 1:1 speed scatter plot, 1996–present solar-cycle plot, and audit report.
## CME Tracking, Speed Measurement & Uncertainty Study

### Additional Dependencies
Install the extra packages required for Helioviewer API image retrieval, astronomical FITS/time handling, and interactive slider widgets:
 ```bash
 pip install requests astropy ipywidgets
 ```
### How to Run the Module 3 Notebooks:
1. **Watch the Eruption Timeline (module3_eruption.ipynb)**  
 Open the notebook in VS Code or Jupyter Notebook and run all cells from top to bottom to fetch SDO/AIA 193 Å and SOHO/LASCO C2 & C3 frames via the Helioviewer API and step through the May 2024 eruption sequence.
2. **Measure a Single CME (measure_cme.ipynb)**  
 Open measure_cme.ipynb and run all cells to load calibrated C2/C3 frames, mark the leading edge along a fixed radial direction using the interactive sliders, convert pixel radii to solar radii ($R_\odot$), and fit a linear height–time regression (np.polyfit) to obtain plane-of-sky speed in km/s.
3. **Multi-CME Measurement & Uncertainty Study (measurement_study.ipynb)**  
 Open measurement_study.ipynb and run all cells from top to bottom:
    * Loads pre-recorded blind trial measurements from measurement_study_results.json (or lets you record new trials via the interactive widget) across four May 2024 CMEs (2024-05-01, 2024-05-04, 2024-05-05, and 2024-05-14).
    * Generates the summary comparison table (measurement_study_table.csv) and 1:1 CDAW vs. measured speed & repeatability plots (measurement_study_comparison.png), establishing the adopted storm speed of 797.4 ± 7.8 km/s for 2024-05-01T06:36:00-CME-001.
    * Reproduces the SDO/AIA 193 Å source localization (NOAA 13654 at S06° W66°), single-fit vs. repeat uncertainty comparison (measurement_study_uncertainty.png), and Monte Carlo 1 AU arrival-time propagation (measurement_study_arrival_mc.png).