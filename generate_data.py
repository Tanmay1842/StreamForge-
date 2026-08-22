import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

trucks = ["TRUCK-001", "TRUCK-002", "TRUCK-003"]

start_time = datetime(2026, 8, 21, 10, 0, 0)

rows = []

for truck in trucks:
    base_temperature = random.uniform(25, 35)

    for i in range(30):
        timestamp = start_time + timedelta(seconds=i * 30)

        temperature = round(
            base_temperature + random.uniform(-2, 2),
            2
        )

        rows.append({
            "truck_id": truck,
            "timestamp": timestamp,
            "temperature": temperature
        })

df = pd.DataFrame(rows)

df = df.sort_values(["truck_id", "timestamp"])

df.to_csv("data/temperature_data.csv", index=False)

print("Temperature data generated successfully.")
print()
print(df.head(10))
print()
print(f"Total records: {len(df)}")