
import requests
import pandas as pd
import os


# Get weather data from the API
def fetch_weather():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 25.2048,
        "longitude": 55.2708,
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "Asia/Dubai",
        "forecast_days": 7
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    return data["hourly"]


# Clean the weather data
def clean_data(data):

    df = pd.DataFrame(data)

    df = df.rename(columns={
        "temperature_2m": "temperature",
        "relative_humidity_2m": "humidity",
        "wind_speed_10m": "wind_speed"
    })

    df["time"] = pd.to_datetime(df["time"])

    df = df.dropna()
    df = df.drop_duplicates()

    df["city"] = "Dubai"

    return df


# Save the data
def save_data(df):

    os.makedirs("DATA", exist_ok=True)

    df.to_csv("DATA/raw.csv", index=False)

    print("Weather data saved successfully!")
    print("Total records:", len(df))


# Main program
if __name__ == "__main__":

    try:
        data = fetch_weather()
        df = clean_data(data)
        save_data(df)

    except requests.exceptions.RequestException as error:
        print("Error:", error)
