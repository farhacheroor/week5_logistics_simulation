import os
import pandas as pd

from simulation_setup import (
    SCENARIOS,
    NUMBER_OF_SIMULATIONS,
    RANDOM_SEED
)

from inventory_simulation import run_simulation


# Create output folder if it does not exist
os.makedirs("output", exist_ok=True)

all_results = []

print("\nWAREHOUSE SCENARIO ANALYSIS")
print("=" * 60)

# Run every scenario 100 times
for scenario_name in SCENARIOS:

    print(f"\nRunning scenario: {scenario_name}")

    for simulation_number in range(1, NUMBER_OF_SIMULATIONS + 1):

        # Use a different reproducible random seed for each run
        seed = RANDOM_SEED + simulation_number

        daily_data, summary = run_simulation(
            scenario_name,
            random_seed=seed
        )

        summary["simulation_number"] = simulation_number

        all_results.append(summary)

    print("Completed:", NUMBER_OF_SIMULATIONS, "simulations")


# Convert results into a DataFrame
results_df = pd.DataFrame(all_results)

# Save all individual simulation results
results_df.to_csv(
    "output/scenario_simulation_results.csv",
    index=False
)

print("\nAll simulation results saved successfully!")


# ----------------------------------
# SCENARIO PERFORMANCE SUMMARY
# ----------------------------------

metrics = [
    "total_demand",
    "fulfilled_demand",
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

scenario_summary = (
    results_df
    .groupby("scenario")[metrics]
    .mean()
    .round(2)
)

print("\nAVERAGE RESULTS ACROSS 100 SIMULATIONS")
print("=" * 60)

print(scenario_summary.to_string())

# Save scenario averages
scenario_summary.to_csv(
    "output/scenario_average_summary.csv"
)

print("\nScenario average summary saved successfully!")
print("\nTotal simulations completed:", len(results_df))

