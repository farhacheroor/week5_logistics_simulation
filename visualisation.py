import pandas as pd
import matplotlib.pyplot as plt
import os

# Create chart folder
os.makedirs("output/charts", exist_ok=True)

# Load simulation results
df = pd.read_csv("output/scenario_simulation_results.csv")

# Calculate average results
summary = df.groupby("scenario").mean(numeric_only=True)

# ----------------------------------
# CHART 1: TOTAL OPERATING COST
# ----------------------------------

plt.figure(figsize=(10, 6))

plt.bar(summary.index, summary["total_cost"])

plt.title("Average Total Operating Cost by Scenario")
plt.xlabel("Logistics Scenario")
plt.ylabel("Total Cost (Rs.)")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("output/charts/total_cost_comparison.png")
plt.show()


# ----------------------------------
# CHART 2: STOCKOUT UNITS
# ----------------------------------

plt.figure(figsize=(10, 6))

plt.bar(summary.index, summary["stockout_units"])

plt.title("Average Stockout Units by Scenario")
plt.xlabel("Logistics Scenario")
plt.ylabel("Unfulfilled Demand (Units)")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("output/charts/stockout_comparison.png")
plt.show()


# ----------------------------------
# CHART 3: SERVICE LEVEL
# ----------------------------------

plt.figure(figsize=(10, 6))

plt.bar(summary.index, summary["service_level"])

plt.title("Average Customer Service Level by Scenario")
plt.xlabel("Logistics Scenario")
plt.ylabel("Service Level (%)")
plt.ylim(0, 105)
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("output/charts/service_level_comparison.png")
plt.show()


# ----------------------------------
# CHART 4: COST DISTRIBUTION
# ----------------------------------

plt.figure(figsize=(10, 6))

scenario_names = df["scenario"].unique()

cost_data = [
    df[df["scenario"] == scenario]["total_cost"]
    for scenario in scenario_names
]

plt.boxplot(cost_data, tick_labels=scenario_names)

plt.title("Distribution of Total Operating Costs")
plt.xlabel("Logistics Scenario")
plt.ylabel("Total Cost (Rs.)")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("output/charts/cost_distribution.png")
plt.show()


print("\nAll four visualization charts created successfully!")

# ----------------------------------
# CHART 5: POLICY STOCKOUT COMPARISON
# ----------------------------------

policy_df = pd.read_csv(
    "output/policy_comparison_results.csv"
)

policy_summary = (
    policy_df.groupby(["scenario", "policy"])
    [["stockout_units", "total_cost", "service_level"]]
    .mean()
    .reset_index()
)

scenarios = list(policy_df["scenario"].unique())

existing_stockouts = []
improved_stockouts = []

for scenario in scenarios:

    data = policy_summary[
        policy_summary["scenario"] == scenario
    ]

    existing_stockouts.append(
        data[data["policy"] == "Existing Policy"]
        ["stockout_units"].iloc[0]
    )

    improved_stockouts.append(
        data[data["policy"] == "Improved Policy"]
        ["stockout_units"].iloc[0]
    )

x = range(len(scenarios))
width = 0.35

plt.figure(figsize=(11, 6))

plt.bar(
    [i - width / 2 for i in x],
    existing_stockouts,
    width,
    label="Existing Policy"
)

plt.bar(
    [i + width / 2 for i in x],
    improved_stockouts,
    width,
    label="Improved Policy"
)

plt.title("Existing vs Improved Policy: Stockout Comparison")
plt.xlabel("Scenario")
plt.ylabel("Average Stockout Units")
plt.xticks(list(x), scenarios, rotation=20)
plt.legend()
plt.tight_layout()

plt.savefig(
    "output/charts/policy_stockout_comparison.png"
)

plt.show()


# ----------------------------------
# CHART 6: POLICY SERVICE LEVEL
# ----------------------------------

existing_service = []
improved_service = []

for scenario in scenarios:

    data = policy_summary[
        policy_summary["scenario"] == scenario
    ]

    existing_service.append(
        data[data["policy"] == "Existing Policy"]
        ["service_level"].iloc[0]
    )

    improved_service.append(
        data[data["policy"] == "Improved Policy"]
        ["service_level"].iloc[0]
    )

plt.figure(figsize=(11, 6))

plt.bar(
    [i - width / 2 for i in x],
    existing_service,
    width,
    label="Existing Policy"
)

plt.bar(
    [i + width / 2 for i in x],
    improved_service,
    width,
    label="Improved Policy"
)

plt.title("Existing vs Improved Policy: Service Level")
plt.xlabel("Scenario")
plt.ylabel("Service Level (%)")
plt.xticks(list(x), scenarios, rotation=20)
plt.ylim(0, 105)
plt.legend()
plt.tight_layout()

plt.savefig(
    "output/charts/policy_service_comparison.png"
)

plt.show()


# ----------------------------------
# CHART 7: POLICY TOTAL COST
# ----------------------------------

existing_cost = []
improved_cost = []

for scenario in scenarios:

    data = policy_summary[
        policy_summary["scenario"] == scenario
    ]

    existing_cost.append(
        data[data["policy"] == "Existing Policy"]
        ["total_cost"].iloc[0]
    )

    improved_cost.append(
        data[data["policy"] == "Improved Policy"]
        ["total_cost"].iloc[0]
    )

plt.figure(figsize=(11, 6))

plt.bar(
    [i - width / 2 for i in x],
    existing_cost,
    width,
    label="Existing Policy"
)

plt.bar(
    [i + width / 2 for i in x],
    improved_cost,
    width,
    label="Improved Policy"
)

plt.title("Existing vs Improved Policy: Total Operating Cost")
plt.xlabel("Scenario")
plt.ylabel("Average Total Cost (Rs.)")
plt.xticks(list(x), scenarios, rotation=20)
plt.legend()
plt.tight_layout()

plt.savefig(
    "output/charts/policy_cost_comparison.png"
)

plt.show()

print("\nPolicy comparison charts created successfully!")
