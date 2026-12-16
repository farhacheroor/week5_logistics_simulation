import numpy as np
import pandas as pd

from simulation_setup import (
    SIMULATION_DAYS,
    INITIAL_INVENTORY,
    REORDER_POINT,
    ORDER_UP_TO_LEVEL,
    HOLDING_COST,
    ORDERING_COST,
    STOCKOUT_COST,
    SCENARIOS
)


def run_simulation(scenario_name, random_seed=42):

    # Load scenario settings
    settings = SCENARIOS[scenario_name]

    average_demand = settings["average_daily_demand"]
    average_lead_time = settings["average_lead_time"]
    lead_time_std = settings["lead_time_std"]

    # Random number generator
    rng = np.random.default_rng(random_seed)

    # Initial inventory
    inventory = INITIAL_INVENTORY

    # Scheduled incoming orders: delivery day -> quantity
    incoming_orders = {}

    # Daily records
    daily_records = []

    # Cost and performance counters
    total_ordering_cost = 0
    total_stockout_units = 0
    total_demand = 0
    stockout_days = 0
    total_orders = 0

    # ----------------------------------
    # DAILY SIMULATION
    # ----------------------------------

    for day in range(1, SIMULATION_DAYS + 1):

        # 1. Receive scheduled orders
        received_quantity = incoming_orders.pop(day, 0)
        inventory += received_quantity

        # 2. Generate random customer demand
        demand = rng.poisson(average_demand)

        # 3. Fulfil customer demand
        fulfilled = min(inventory, demand)
        stockout_units = demand - fulfilled

        inventory -= fulfilled

        # 4. Calculate stockout information
        total_stockout_units += stockout_units
        total_demand += demand

        if stockout_units > 0:
            stockout_days += 1

        # 5. Calculate daily costs
        daily_holding_cost = inventory * HOLDING_COST
        daily_stockout_cost = stockout_units * STOCKOUT_COST

        # 6. Calculate inventory position
        inventory_position = (
            inventory + sum(incoming_orders.values())
        )

        # 7. Place replenishment order if necessary
        order_quantity = 0
        lead_time = 0

        if inventory_position <= REORDER_POINT:

            order_quantity = ORDER_UP_TO_LEVEL - inventory_position

            # Generate a random supplier lead time
            lead_time = int(round(
                rng.normal(average_lead_time, lead_time_std)
            ))

            # Ensure lead time is at least one day
            lead_time = max(1, lead_time)

            delivery_day = day + lead_time

            # Schedule delivery
            incoming_orders[delivery_day] = (
                incoming_orders.get(delivery_day, 0)
                + order_quantity
            )

            total_ordering_cost += ORDERING_COST
            total_orders += 1

        # 8. Store daily results
        daily_records.append({
            "day": day,
            "demand": demand,
            "fulfilled_demand": fulfilled,
            "stockout_units": stockout_units,
            "inventory": inventory,
            "received_quantity": received_quantity,
            "order_quantity": order_quantity,
            "lead_time": lead_time,
            "inventory_position": inventory_position,
            "holding_cost": daily_holding_cost,
            "stockout_cost": daily_stockout_cost
        })

    # ----------------------------------
    # CREATE DAILY DATAFRAME
    # ----------------------------------

    daily_df = pd.DataFrame(daily_records)

    # ----------------------------------
    # CALCULATE SUMMARY
    # ----------------------------------

    total_holding_cost = daily_df["holding_cost"].sum()
    total_stockout_cost = daily_df["stockout_cost"].sum()

    total_cost = (
        total_holding_cost
        + total_ordering_cost
        + total_stockout_cost
    )

    service_level = (
        (total_demand - total_stockout_units) / total_demand * 100
        if total_demand > 0 else 100
    )

    summary = {
        "scenario": scenario_name,
        "total_demand": total_demand,
        "fulfilled_demand": total_demand - total_stockout_units,
        "stockout_units": total_stockout_units,
        "stockout_days": stockout_days,
        "total_orders": total_orders,
        "average_inventory": daily_df["inventory"].mean(),
        "holding_cost": total_holding_cost,
        "ordering_cost": total_ordering_cost,
        "stockout_cost": total_stockout_cost,
        "total_cost": total_cost,
        "service_level": service_level
    }

    return daily_df, summary


# ----------------------------------
# TEST ONE SIMULATION
# ----------------------------------

if __name__ == "__main__":

    daily_data, results = run_simulation(
        "Normal Operations",
        random_seed=42
    )

    print("\nDAILY INVENTORY SIMULATION")
    print(daily_data.head(10).to_string(index=False))

    print("\nSIMULATION SUMMARY")
    for key, value in results.items():
        print(f"{key}: {value}")

    print("\nSimulation completed successfully!")

