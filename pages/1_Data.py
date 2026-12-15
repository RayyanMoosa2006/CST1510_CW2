
import streamlit as st

from app_model.db import get_connection
from app_model.records import search_records
from app_model.session import require_login, show_sidebar


st.set_page_config(
    page_title="Weather Data",
    page_icon="📋",
    layout="wide"
)


# Protect the page
require_login()
show_sidebar()


st.title("Weather Data")

st.write("Search and explore the weather records.")


# Search by city
city = st.text_input("Search by city")


# Get weather data from the database
conn = get_connection()

try:
    df = search_records(conn, city)
finally:
    conn.close()


# Check if records exist
if df.empty:

    st.warning("No weather records found.")

else:

    # Temperature filter
    minimum = float(df["temperature"].min())
    maximum = float(df["temperature"].max())

    if minimum < maximum:

        temperature_range = st.slider(
            "Temperature range (°C)",
            min_value=minimum,
            max_value=maximum,
            value=(minimum, maximum)
        )

        df = df[
            (df["temperature"] >= temperature_range[0]) &
            (df["temperature"] <= temperature_range[1])
        ]


    st.metric("Matching records", len(df))


    # Display the weather data
    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )


    # Download weather records
    csv = df.to_csv(index=False)

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="weather_data.csv",
        mime="text/csv"
    )
