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

- ## Week 9 — User Authentication

Implemented a registration and login system using Python and bcrypt.

Features:
- User registration
- Secure password hashing
- User login and password verification
- Duplicate username detection
- Password validation
- Local storage of user credentials

To run the authentication system:

`python auth.py`

User credentials are stored locally in DATA/users.txt and are excluded from the GitHub repository for security.

## Week 10 — SQLite Database

The application now uses an SQLite database to store user accounts and weather records.

### Features

- SQLite database connection
- Separate users and weather records tables
- Migration of existing CSV data into the database
- Migration of existing user accounts
- Secure password hashing using bcrypt
- User registration and login using SQLite
- Search, add, update and delete weather records
- Parameterised SQL queries
- Organised application model package

### Database Setup

Run the following command to create the database and import existing data:

`python load_data.py`

The database is stored locally in DATA/app.db and is excluded from GitHub for security.

The application uses the app_model package to separate database operations, authentication and weather data management.
