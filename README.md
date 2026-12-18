# Healthcare Operations & Patient Analytics

An end-to-end healthcare operations analytics portfolio project built with Python, SQL and interactive dashboards.

## Live dashboard

**[Open the interactive Healthcare Operations dashboard](https://syedmohammedsaad.github.io/Healthcare-Operations-Patient-Analytics/)**

Explore department volumes, waiting times, length of stay, simulated readmission flags and encounter outcomes. Use the dashboard filters to compare departments, admission types and age groups.

> **Data notice:** This project uses 1,200 entirely synthetic encounter records generated for demonstration and learning. It contains no real patient data, no personally identifiable information, and no clinical recommendations. Operational metrics are illustrative, not hospital benchmarks.

## Dashboard visualizations

### Operational KPI overview

![Healthcare operations KPI overview](visuals/kpi-overview.svg)

### Department performance

![Department performance visualization](visuals/department-performance-chart.svg)

These visuals are illustrative project graphics. Use the live dashboard for filtered views calculated from the synthetic encounter dataset.

## Business questions
- Which departments receive the most encounters?
- How do waiting times vary by department and admission type?
- What is the distribution of length of stay?
- How much bed utilisation is represented by encounters with stays of 1.5 days or longer?
- What proportion of encounters have a 30-day readmission flag?
- How do outcomes and insurance categories vary?

## Project contents
- `data/healthcare_encounters.csv` — synthetic encounter-level dataset.
- `app.py` — Streamlit dashboard with filters and operational KPIs.
- `index.html` — static GitHub Pages dashboard.
- `visuals/` — dashboard preview graphics embedded above.
- `src/analysis.py` — reproducible Python analysis and summary export.
- `sql/analysis.sql` — SQL examples for operational reporting.
- `tests/test_data_quality.py` — dataset quality checks.
- `docs/data_dictionary.md` — field definitions.

## Key metric definitions
- **Encounters:** number of rows after filters.
- **Average wait:** arithmetic mean of wait_time_minutes.
- **Average length of stay:** arithmetic mean of length_of_stay_days.
- **Bed-use proxy:** share of encounters with bed_occupied = 1. This is a simplified illustrative proxy, not actual bed occupancy or bed-days.
- **30-day readmission rate:** readmitted_30d flagged encounters divided by encounters.
- **Outcome mix:** counts by recorded synthetic outcome.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

For static preview, GitHub Pages is configured from **Settings → Pages → Deploy from a branch → main / root**. The live dashboard is available at:
[https://syedmohammedsaad.github.io/Healthcare-Operations-Patient-Analytics/](https://syedmohammedsaad.github.io/Healthcare-Operations-Patient-Analytics/)

## Suggested portfolio talking points
1. Designed an encounter-level data model with operational dimensions.
2. Built department and admission-type comparisons for wait times and length of stay.
3. Defined transparent operational KPIs and documented limitations.
4. Added data-quality tests and repeatable SQL/Python analysis.

## Limitations
This dataset is synthetic and deterministic. Readmission flags and outcomes are simulated, not derived from clinical records. The bed-use proxy does not represent real-time census, capacity, occupancy rate, or bed-days. This project is for analytics demonstration only and must not be used for clinical, staffing, financial, or patient-care decisions.
