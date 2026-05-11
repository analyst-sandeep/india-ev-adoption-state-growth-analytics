-- India EV Adoption & State Growth Analytics
-- Table names depend on downloaded data.gov.in files.
-- Suggested prepared tables:
-- ev_state_year_clean
-- ev_yearly_registered_clean
-- ev_category_sales_clean

-- 1. State-wise EV ranking
SELECT
    state_ut,
    SUM(ev_registered) AS ev_registered,
    RANK() OVER (ORDER BY SUM(ev_registered) DESC) AS ev_rank
FROM ev_state_year_clean
GROUP BY state_ut
ORDER BY ev_registered DESC;

-- 2. Year-wise EV growth
SELECT
    year,
    SUM(ev_registered) AS ev_registered,
    SUM(ev_registered) - LAG(SUM(ev_registered)) OVER (ORDER BY year) AS yoy_absolute_growth,
    (
        SUM(ev_registered) - LAG(SUM(ev_registered)) OVER (ORDER BY year)
    ) / NULLIF(LAG(SUM(ev_registered)) OVER (ORDER BY year), 0) AS yoy_growth_rate
FROM ev_state_year_clean
GROUP BY year
ORDER BY year;

-- 3. Category mix
SELECT
    vehicle_category,
    SUM(ev_sold) AS ev_sold,
    SUM(ev_sold) / NULLIF(SUM(SUM(ev_sold)) OVER (), 0) AS category_share
FROM ev_category_sales_clean
GROUP BY vehicle_category
ORDER BY ev_sold DESC;

