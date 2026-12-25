
import requests
import pandas as pd
import os


class WeatherAPI:

    # Initialise the object
    def __init__(self, city, latitude, longitude):
        self.city = city
        self.latitude = latitude
        self.longitude = longitude
        self.forecast_days = 7
        self.url = "https://api.open-meteo.com/v1/forecast"

    # Get weather data from the API
    def fetch_weather(self):

        params = {
            "latitude": self.latitude,
            "longitude": self.longitude,
            "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m",
            "timezone": "Asia/Dubai",
            "forecast_days": self.forecast_days
        }

        response = requests.get(
            self.url, params=params, timeout=30
        )

        response.raise_for_status()

        data = response.json()

        return data["hourly"]

    # Clean the weather data
    def clean_data(self, data):

        df = pd.DataFrame(data)

        df = df.rename(columns={
            "temperature_2m": "temperature",
            "relative_humidity_2m": "humidity",
            "wind_speed_10m": "wind_speed"
        })

        df["time"] = pd.to_datetime(
            df["time"], errors="coerce"
        )

        df = df.dropna()
        df = df.drop_duplicates()

        df["city"] = self.city

        return df

    # Save the data
    def save_data(self, df):

        os.makedirs("DATA", exist_ok=True)

        df.to_csv("DATA/raw.csv", index=False)

        print("Weather data saved successfully!")
        print("Total records:", len(df))


# Main program
if __name__ == "__main__":

    try:
        weather = WeatherAPI("Dubai", 25.2048, 55.2708)

        data = weather.fetch_weather()
        df = weather.clean_data(data)
        weather.save_data(df)

    except requests.exceptions.RequestException as error:
        print("API Error:", error)

    except (KeyError, ValueError) as error:
        print("Data Error:", error)