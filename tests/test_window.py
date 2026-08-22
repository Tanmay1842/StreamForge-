import pandas as pd
from window import calculate_rolling_average


def test_data_has_90_records():
    df = pd.read_csv("data/temperature_data.csv")

    assert len(df) == 90


def test_three_trucks_exist():
    df = pd.read_csv("data/temperature_data.csv")

    assert df["truck_id"].nunique() == 3


def test_rolling_average_column_exists():
    df = pd.read_csv("data/temperature_data.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    result = calculate_rolling_average(df)

    assert "rolling_average_5min" in result.columns


def test_rolling_average_is_calculated():
    df = pd.read_csv("data/temperature_data.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    result = calculate_rolling_average(df)

    first_row = result.iloc[0]

    assert first_row["rolling_average_5min"] == first_row["temperature"]