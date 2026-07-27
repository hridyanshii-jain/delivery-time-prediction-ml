import pandas as pd
import numpy as np

np.random.seed(42)

rows = 5000

weather_list = ["Clear", "Foggy", "Rainy", "Snowy", "Windy"]
traffic_list = ["Low", "Medium", "High"]
time_list = ["Morning", "Afternoon", "Evening", "Night"]
vehicle_list = ["Bike", "Scooter", "Car"]

data = []

for i in range(rows):

    distance = round(np.random.uniform(1, 25), 1)
    prep_time = np.random.randint(5, 31)

    weather = np.random.choice(
        weather_list,
        p=[0.45, 0.15, 0.20, 0.05, 0.15]
    )

    traffic = np.random.choice(
        traffic_list,
        p=[0.35, 0.40, 0.25]
    )

    vehicle = np.random.choice(vehicle_list)

    time = np.random.choice(time_list)

    # Vehicle speed (km/h)
    speed = {
        "Bike": 25,
        "Scooter": 35,
        "Car": 40
    }[vehicle]

    travel_time = (distance / speed) * 60

    traffic_delay = {
        "Low": 0,
        "Medium": 8,
        "High": 18
    }[traffic]

    weather_delay = {
        "Clear": 0,
        "Foggy": 5,
        "Rainy": 8,
        "Snowy": 12,
        "Windy": 4
    }[weather]

    time_delay = {
        "Morning": 2,
        "Afternoon": 0,
        "Evening": 6,
        "Night": 3
    }[time]

    noise = np.random.randint(-3, 4)

    delivery_time = (
        prep_time
        + travel_time
        + traffic_delay
        + weather_delay
        + time_delay
        + noise
    )

    delivery_time = max(8, round(delivery_time))

    data.append([
        distance,
        weather,
        traffic,
        time,
        vehicle,
        prep_time,
        delivery_time
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Distance_km",
        "Weather",
        "Traffic_Level",
        "Time_of_Day",
        "Vehicle_Type",
        "Preparation_Time_min",
        "Delivery_Time_min"
    ]
)

df.to_csv("delivery_dataset.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print()
print(df.describe())