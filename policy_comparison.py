import pandas as pd
import numpy as np
import os

from simulation_setup import (
    SCENARIOS,
    NUMBER_OF_SIMULATIONS,
    RANDOM_SEED,
    INITIAL_INVENTORY,
    ORDER_UP_TO_LEVEL,
    HOLDING_COST,
    ORDERING_COST,
    STOCKOUT_COST,
    SIMULATION_DAYS
)


# --------------------------------------------------
# INVENTORY SIMULATION WITH SEPARATE RANDOM GENERATORS
# --------------------------------------------------

def simulate_policy(scenario_name, reorder_point, seed):

    settings = SCENARIOS[scenario_name]

    # Separate random generators:
    # Both policies receive the same demand sequence.
    # Lead-time randomness is generated independently.
    demand_rng = np.random.default_rng(
        np.random.SeedSequence([seed, 1])
    )

    lead_rng = np.random.default_rng(
        np.random.SeedSequence([seed, 2])
    )

    inventory = INITIAL_INVENTORY
    incoming_orders = {}

    total_demand = 0
    total_fulfilled = 0
    total_stockouts = 0
    stockout_days = 0
    total_orders = 0

    holding_cost = 0
    ordering_cost = 0
    stockout_cost = 0

    daily_inventory = []

    for day in range(1, SIMULATION_DAYS + 1):

        # 1. Receive orders arriving today
        received = incoming_orders.pop(day, 0)
        inventory += received

        # 2. Generate daily demand
        demand = demand_rng.poisson(
            settings["average_daily_demand"]
        )

        # 3. Fulfil demand
        fulfilled = min(inventory, demand)
        shortage = demand - fulfilled

        inventory -= fulfilled

        total_demand += demand
        total_fulfilled += fulfilled
        total_stockouts += shortage

        if shortage > 0:
            stockout_days += 1

        # 4. Calculate daily costs
        holding_cost += inventory * HOLDING_COST
        stockout_cost += shortage * STOCKOUT_COST

        daily_inventory.append(inventory)

        # 5. Calculate inventory position
        inventory_position = (
            inventory + sum(incoming_orders.values())
        )

        # 6. Place replenishment order when required
        if inventory_position <= reorder_point:

            order_quantity = (
                ORDER_UP_TO_LEVEL - inventory_position
            )

            lead_time = int(round(
                lead_rng.normal(
                    settings["average_lead_time"],
                    settings["lead_time_std"]
                )
            ))

            lead_time = max(1, lead_time)

            delivery_day = day + lead_time

            incoming_orders[delivery_day] = (
                incoming_orders.get(delivery_day, 0)
                + order_quantity
            )

            total_orders += 1
            ordering_cost += ORDERING_COST

    # 7. Calculate final performance measures
    total_cost = (
        holding_cost
        + ordering_cost
        + stockout_cost
    )

    service_level = (
        total_fulfilled / total_demand * 100
        if total_demand > 0 else 100
    )

    average_inventory = np.mean(daily_inventory)

    return {
        "total_demand": total_demand,
        "fulfilled_units": total_fulfilled,
        "stockout_units": total_stockouts,
        "stockout_days": stockout_days,
        "total_orders": total_orders,
        "average_inventory": average_inventory,
        "holding_cost": holding_cost,
        "ordering_cost": ordering_cost,
        "stockout_cost": stockout_cost,
        "total_cost": total_cost,
        "service_level": service_level
    }


# --------------------------------------------------
# RUN EXISTING AND IMPROVED POLICIES
# --------------------------------------------------

results = []

for scenario_name, settings in SCENARIOS.items():

    # Existing reorder point
    existing_reorder_point = 200

    # Improved reorder point:
    # Average demand during lead time + safety stock
    improved_reorder_point = (
        settings["average_daily_demand"]
        * settings["average_lead_time"]
        + 80
    )

    policy_settings = {
        "Existing Policy": existing_reorder_point,
        "Improved Policy": improved_reorder_point
    }

    print(f"\nRunning scenario: {scenario_name}")

    for policy_name, reorder_point in policy_settings.items():

        for simulation in range(
            1, NUMBER_OF_SIMULATIONS + 1
        ):

            seed = RANDOM_SEED + simulation

            result = simulate_policy(
                scenario_name,
                reorder_point,
                seed
            )

            result["scenario"] = scenario_name
            result["policy"] = policy_name
            result["reorder_point"] = reorder_point
            result["simulation_number"] = simulation

            results.append(result)


# --------------------------------------------------
# SAVE INDIVIDUAL SIMULATION RESULTS
# --------------------------------------------------

os.makedirs("output", exist_ok=True)

results_df = pd.DataFrame(results)

results_df.to_csv(
    "output/policy_comparison_results.csv",
    index=False
)


# --------------------------------------------------
# GENERATE POLICY COMPARISON SUMMARY
# --------------------------------------------------

summary = (
    results_df
    .groupby(["scenario", "policy"])
    .agg({
        "total_demand": "mean",
        "fulfilled_units": "mean",
        "stockout_units": "mean",
        "stockout_days": "mean",
        "total_orders": "mean",
        "average_inventory": "mean",
        "holding_cost": "mean",
        "ordering_cost": "mean",
        "stockout_cost": "mean",
        "total_cost": "mean",
        "service_level": "mean"
    })
    .round(2)
)

summary.to_csv(
    "output/policy_comparison_summary.csv"
)


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

print("\nINVENTORY POLICY COMPARISON")
print("=" * 75)

print(summary.to_string())

print("\nTotal simulations completed:", len(results_df))

print("\nFiles saved successfully:")
print("1. output/policy_comparison_results.csv")
print("2. output/policy_comparison_summary.csv")

print("\nPolicy comparison completed successfully!")
