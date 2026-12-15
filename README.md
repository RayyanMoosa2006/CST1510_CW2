# Dubai Weather Dashboard

## Project Description
This project collects weather data for Dubai using the Open-Meteo API and Python.

## Weather Data
- Date and time
- Temperature (°C)
- Relative humidity (%)
- Wind speed (km/h)
- City

## Technologies Used
- Python
- Requests
- Pandas
- Open-Meteo API

## How to Run
Install the required libraries:

`pip install requests pandas`

Run the program:

`python fetch_data.py`

The program collects and cleans weather data and saves it in `DATA/raw.csv`.

## Week 8 Progress
- Connected to a weather API.
- Retrieved hourly weather forecast data.
- Converted JSON data into a pandas DataFrame.
- Cleaned the data.
- Saved the data into a CSV file.
