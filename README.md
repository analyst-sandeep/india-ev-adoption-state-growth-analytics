# India EV Adoption & State Growth Analytics

## Project Overview

This project analyzes electric vehicle adoption in India using public data.gov.in references and a Tableau-ready summary dataset. The dashboard compares state-wise EV volume, YoY growth, EV penetration, vehicle category mix, and adoption gaps so business users can identify high-opportunity states and segment-level priorities.

The project is designed as a data analyst portfolio case study: Python prepares the data, SQL defines KPI and ranking logic, and Tableau-style dashboards convert the analysis into an executive story.

## Business Problem

EV adoption is growing quickly, but volume alone does not show where the next opportunity is. A state may have high EV registrations because it has a large vehicle base, while another state may have stronger EV penetration. The analysis combines volume, adoption share, growth, and category mix to answer:

- Which states have the highest EV registration volume?
- Which states have stronger EV penetration?
- Which states have a large vehicle base but low EV share?
- Which vehicle categories are driving EV adoption?
- Where should a mobility business or policy team prioritize action?

## Dashboard Preview

### Page 1: Executive Overview
![Executive overview](tableau/screenshots_tableau_style/01_india_ev_executive_overview_tableau_style.png)

### Page 2: State Growth & Adoption Gap
![State growth and adoption gap](tableau/screenshots_tableau_style/02_state_growth_adoption_gap_tableau_style.png)

### Page 3: Vehicle Category & Market Mix
![Vehicle category and market mix](tableau/screenshots_tableau_style/03_vehicle_category_market_mix_tableau_style.png)

### Page 4: Executive Recommendations
![Executive recommendations](tableau/screenshots_tableau_style/04_ev_executive_recommendations_tableau_style.png)

## Data Source

Primary source: Open Government Data Platform India  
Website: https://www.data.gov.in/

Reference datasets:

- State/UT-wise electric vehicles registered in Vahan4 from 2020 to 2023
- Year-wise registered electric vehicles as per e-Vahan Portal from 2019-20 to 2023-24
- Category-wise electric vehicles sold as per e-Vahan Portal from 2018 to 2023

The included processed files are dashboard-ready summary tables created for portfolio demonstration and Tableau build practice. Before using this analysis for formal publication, refresh the raw CSVs directly from data.gov.in and rerun the preparation workflow.

## Tools Used

- Python: data cleaning, column standardization, summary table preparation, dashboard image generation
- Pandas: data transformation and aggregation
- SQL: KPI logic, state ranking, growth calculations, category share logic
- Tableau: dashboard design, filters, KPI cards, trend views, heatmaps, scatter analysis, and management recommendations

## Repository Structure

```text
.
|-- README.md
|-- requirements.txt
|-- data/
|   `-- processed/
|       |-- ev_state_summary.csv
|       |-- ev_yearly_trend.csv
|       `-- ev_category_mix.csv
|-- analysis/
|   |-- executive_summary.md
|   `-- PROJECT_INSIGHTS.md
|-- scripts/
|   |-- prepare_ev_data.py
|   `-- generate_polished_dashboard_images.py
|-- sql/
|   `-- ev_adoption_kpi_queries.sql
`-- tableau/
    |-- calculated_fields.md
    |-- dashboard_blueprint.md
    `-- screenshots_tableau_style/
```

## Key Metrics Shown

- 32.1L EV registrations in the dashboard summary
- 7.24L EV registrations for the top-volume state
- 64.2% YoY growth in the executive trend view
- 56.8% two-wheeler category share
- 7.8% highest EV share among compared states

## Analytical Approach

1. Clean and standardize public EV registration data.
2. Build state-level EV volume and EV share summaries.
3. Calculate YoY growth and category share.
4. Create state opportunity flags by comparing EV share and vehicle base.
5. Design Tableau dashboards for executive review and market prioritization.

## SQL Logic Covered

- State-wise EV ranking
- Year-wise EV growth
- Category share analysis
- High-opportunity state segmentation
- EV penetration comparison by state

## Key Insights

- EV adoption should not be measured only by registration volume.
- High vehicle-base states with lower EV penetration can offer the largest incremental growth opportunity.
- Two-wheelers drive the largest EV share, but three-wheelers remain important for commercial and last-mile mobility.
- A good EV dashboard should separate volume markets, penetration leaders, and category-specific growth plays.

## Interview-Safe Explanation

I used public EV adoption references from data.gov.in and built a dashboard-ready analytics workflow. Python was used for data preparation, SQL for KPI and ranking logic, and Tableau for state-level adoption storytelling. The goal was to show how a data analyst can convert public government data into market prioritization insights.

## CV Bullet

Built an India EV Adoption & State Growth Analytics project using public data.gov.in datasets, Python data preparation, SQL ranking and growth logic, and Tableau dashboards comparing 32.1L EV registrations, state-wise penetration, YoY growth, vehicle category mix, and high-opportunity markets.
