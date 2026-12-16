import pandas as pd
import os

# Load all 400 simulation results
df = pd.read_csv("output/scenario_simulation_results.csv")

# Metrics for statistical analysis
metrics = [
    "total_demand",
    "stockout_units",
    "stockout_days",
    "total_orders",
    "average_inventory",
    "holding_cost",
    "ordering_cost",
    "stockout_cost",
    "total_cost",
    "service_level"
]

# Calculate multiple statistical measures
statistics = df.groupby("scenario")[metrics].agg(
    ["mean", "median", "std", "min", "max"]
)

# Save statistical results
statistics.to_csv("output/statistical_summary.csv")

print("\nSTATISTICAL ANALYSIS")
print("=" * 70)

for scenario in df["scenario"].unique():

    scenario_data = df[df["scenario"] == scenario]

    print("\nScenario:", scenario)

    print("Average total cost:",
          round(scenario_data["total_cost"].mean(), 2))

    print("Standard deviation of total cost:",
          round(scenario_data["total_cost"].std(), 2))

    print("Median total cost:",
          round(scenario_data["total_cost"].median(), 2))

    print("Average service level:",
          round(scenario_data["service_level"].mean(), 2), "%")

    print("Minimum service level:",
          round(scenario_data["service_level"].min(), 2), "%")

    print("Maximum service level:",
          round(scenario_data["service_level"].max(), 2), "%")

print("\nStatistical summary saved successfully!")
