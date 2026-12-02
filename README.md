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

1. **Double down on Technology and Furniture leaders (Phones, Chairs).**
   Phones and Chairs each generate roughly $330K, well ahead of other sub-categories.
   Prioritize inventory depth, bundles, and promotions on these items, and make sure
   they never stock out.

2. **Concentrate regional growth on California and New York, and fix underperformers.**
   California (~$450K) and New York (~$305K) lead all states by a wide margin, while
   Texas (~$170K) trails New York despite high order volume. Replicate the New York
   playbook (higher average order value) in Texas through upsell and cross-sell offers.

3. **Plan for Q4 seasonality and trim the long tail.**
   Sales peak every November-December, with the highest peak in late 2018. Build
   inventory and marketing capacity ahead of Q4. Meanwhile, review low performers
   (Fasteners, Labels, Envelopes, Art; each under $30K) for bundling with top
   sellers or phasing out to free up shelf space and working capital.