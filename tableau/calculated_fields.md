# Tableau Calculated Fields

Use the cleaned CSV files from `data/processed`.

## EV Share

```text
SUM([electric_vehicle_count]) / SUM([total_vehicle_count])
```

## YoY Growth

```text
(SUM([ev_registered]) - LOOKUP(SUM([ev_registered]), -1)) / LOOKUP(SUM([ev_registered]), -1)
```

## State Adoption Band

```text
IF [EV Share] >= 0.05 THEN "High Adoption"
ELSEIF [EV Share] >= 0.02 THEN "Medium Adoption"
ELSE "Low Adoption"
END
```

## EV Rank

```text
RANK_DENSE(SUM([ev_registered]))
```

