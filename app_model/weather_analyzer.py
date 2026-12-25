
class WeatherAnalyzer:

    def __init__(self, df):
        self.df = df.copy()

    def average_temperature(self):
        return self.df["temperature"].mean()

    def average_humidity(self):
        return self.df["humidity"].mean()

    def average_wind_speed(self):
        return self.df["wind_speed"].mean()

    def highest_temperature(self):
        return self.df["temperature"].max()

    def lowest_temperature(self):
        return self.df["temperature"].min()

    def total_records(self):
        return len(self.df)

    def daily_average_temperature(self):
        dates = self.df["time"].dt.strftime("%Y-%m-%d")

        return self.df.groupby(dates)["temperature"].mean()
