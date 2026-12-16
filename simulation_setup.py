import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#general simulation settings

SIMULATION_DAYS = 90
NUMBER_OF_SIMULATIONS = 100
RANDOM_SEED = 42

#INVENTORY SETTINGS

INITIAL_INVENTORY = 500
REORDER_POINT = 200
ORDER_UP_TO_LEVEL = 600

#COST SETTINGS (IN RUPEES)

HOLDING_COST = 2
ORDERING_COST = 500
STOCKOUT_COST = 20

#SCENARIO SETTINGS

SCENARIOS = {
    "Normal Operations" : {
        "average_daily_demand" : 40,
        "average_lead_time" : 3,
        "lead_time_std" : 1
    },
    "High Demand" : {
        "average_daily_demand" : 50,
        "average_lead_time" : 3,
        "lead_time_std" : 1
    },
    "Supplier Delays" : {
            "average_daily_demand" : 40,
            "average_lead_time" : 6,
            "lead_time_std" : 2
    },
    "Combined Disruption" : {
            "average_daily_demand" : 50,
            "average_lead_time" : 6,
            "lead_time_std" : 2
    }
}

#DISPLAY CONFIGURATION

print("WAREHOUSE INVENTORY SIMULATION")
print("----------------------------------")
print("Simulation period:" , SIMULATION_DAYS , "days")
print("Number of simulations:" , NUMBER_OF_SIMULATIONS)
print("Initial inventory:" , INITIAL_INVENTORY)
print("Reorder point:" , REORDER_POINT)
print("Order-up-to-level:" , ORDER_UP_TO_LEVEL)

print("\n SCENARIOS")
for scenario, settings in SCENARIOS.items():
    print("\n" , scenario)
    print("Average daily demand:" , settings["average_daily_demand"])
    print("Average lead time:" , settings["average_lead_time"], "days")
    print("Lead time standard deviation:" , settings["lead_time_std"])

print("\n Configuration loaded successfully!")
