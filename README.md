# 📊 Executive Sales Dashboard

Interactive BI dashboard built with Streamlit and Plotly, analyzing Superstore sales data.

🔗 **Live App:** [bodanour-bi-dashboard.streamlit.app](https://bodanour-bi-dashboard.streamlit.app)

## Features
- 4 sidebar filters (date range, region, category, segment) with empty-state handling
- KPI cards with period-over-period deltas
- Interactive Plotly charts: sales trend, sub-category comparison, state relationship with trendline
- Automated insight callout
- Download filtered data as CSV

## Run Locally
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Screenshots
## Screenshots
![Overview](screenshots/overview.png)
![Charts](screenshots/charts.png)
![Relationship](screenshots/relationship.png)

## Business Recommendations
_(will be added)_