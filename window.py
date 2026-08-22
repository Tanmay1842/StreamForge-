import pandas as pd
from rocksdict import Rdict


DATA_FILE = "data/temperature_data.csv"
DB_PATH = "db/window_state"


def load_data():
    df = pd.read_csv(DATA_FILE)

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    df = df.sort_values(["truck_id", "timestamp"])

    return df


def calculate_rolling_average(df):
    results = []

    for truck_id, truck_data in df.groupby("truck_id"):

        truck_data = truck_data.copy()
        truck_data = truck_data.set_index("timestamp")

        truck_data["rolling_average_5min"] = (
            truck_data["temperature"].rolling("5min").mean()
        )

        truck_data = truck_data.reset_index()

        results.append(truck_data)

    return pd.concat(results, ignore_index=True)


def save_state(result):
    db = Rdict(DB_PATH)

    for _, row in result.iterrows():

        key = (
            f"{row['truck_id']}_"
            f"{row['timestamp'].isoformat()}"
        )

        value = {
            "truck_id": row["truck_id"],
            "timestamp": row["timestamp"].isoformat(),
            "temperature": float(row["temperature"]),
            "rolling_average_5min": float(
                row["rolling_average_5min"]
            ),
        }

        db[key] = value

    db.close()


def show_state():
    db = Rdict(DB_PATH)

    print("\nRocksDB Window State")
    print("=" * 60)

    count = 0

    for key, value in db.items():

        if count >= 10:
            break

        print(key)
        print(value)
        print("-" * 60)

        count += 1

    db.close()


def main():

    print("StreamForge M4")
    print("=" * 60)

    print("\n1. Loading data...")

    df = load_data()

    print(f"Records loaded: {len(df)}")

    print("\n2. Calculating 5-minute rolling averages...")

    result = calculate_rolling_average(df)

    print("Rolling averages calculated successfully.")

    print("\n3. Saving state to RocksDB...")

    save_state(result)

    print("RocksDB state saved successfully.")

    print("\n4. Reading RocksDB state...")

    show_state()

    result.to_csv(
        "data/window_results.csv",
        index=False
    )

    print("\nResults saved to:")
    print("data/window_results.csv")

    print("\nM4 processing completed successfully.")


if __name__ == "__main__":
    main()