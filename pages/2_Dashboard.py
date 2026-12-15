
import streamlit as st
import pandas as pd

from app_model.db import get_connection
from app_model.records import get_records
from app_model.session import require_login, show_sidebar


st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)


# Protect the page
require_login()
show_sidebar()


st.title("Dubai Weather Dashboard")

st.write("Weather statistics and visualisations.")


# Retrieve all weather records
conn = get_connection()

try:
    df = get_records(conn)
finally:
    conn.close()


if df.empty:

    st.warning("No weather data available.")
    st.stop()


# Convert time into datetime
df["time"] = pd.to_datetime(df["time"])

df = df.sort_values("time")


# Filter by city
cities = sorted(df["city"].unique().tolist())

selected_city = st.selectbox("Select city", cities)

df = df[df["city"] == selected_city]


# Calculate statistics
average_temp = df["temperature"].mean()
average_humidity = df["humidity"].mean()
average_wind = df["wind_speed"].mean()

maximum_temp = df["temperature"].max()
minimum_temp = df["temperature"].min()


# Display the statistics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Temperature",
    f"{average_temp:.1f} °C"
)

col2.metric(
    "Average Humidity",
    f"{average_humidity:.1f}%"
)

col3.metric(
    "Average Wind Speed",
    f"{average_wind:.1f} km/h"
)

col4.metric(
    "Total Records",
    len(df)
)


col5, col6 = st.columns(2)

col5.metric(
    "Highest Temperature",
    f"{maximum_temp:.1f} °C"
)

col6.metric(
    "Lowest Temperature",
    f"{minimum_temp:.1f} °C"
)


st.divider()


# Temperature chart
st.subheader("Temperature Over Time")

st.line_chart(
    df.set_index("time")["temperature"]
)


# Humidity chart
st.subheader("Humidity Over Time")

st.line_chart(
    df.set_index("time")["humidity"]
)


# Wind speed chart
st.subheader("Wind Speed Over Time")

st.line_chart(
    df.set_index("time")["wind_speed"]
)


# Daily average temperature
st.subheader("Average Daily Temperature")

df["date"] = df["time"].dt.strftime("%Y-%m-%d")

daily_temperature = df.groupby("date")["temperature"].mean()

st.bar_chart(daily_temperature)


st.caption(
    "Source: Open-Meteo forecast data stored in SQLite. "
    "Records may include manually edited values."
)
