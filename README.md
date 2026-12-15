# Dubai Weather Dashboard

## Project Overview

The Dubai Weather Dashboard is a Python-based web application developed for CST1510 Coursework 2.

The application collects hourly weather forecasts from the Open-Meteo API, stores weather data and user accounts in an SQLite database, and provides an interactive web interface using Streamlit.

## Features

- Weather data collection using a REST API.
- Data cleaning and preparation using pandas.
- User registration and login.
- Secure password hashing using bcrypt.
- SQLite database integration.
- Weather data searching and filtering.
- Interactive weather charts and statistics.
- Adding, updating and deleting weather records.
- CSV data downloads.
- AI-powered weather assistant using Groq.
- Conversation history and session management.

## Technologies Used

- Python
- Requests
- Pandas
- bcrypt
- SQLite
- SQL
- Streamlit
- Groq API

## Installation

Install the required Python libraries:

`pip install -r requirements.txt`

## API Configuration

Create a folder named `.streamlit` in the main project directory.

Inside the folder, create a file named `secrets.toml` containing:

`GROQ_API_KEY = "your_api_key_here"`

The API key must remain private and must not be uploaded to GitHub.

## Running the Application

Collect weather data:

`python fetch_data.py`

Create the database and import data:

`python load_data.py`

Start the web application:

`streamlit run main.py`

Open http://localhost:8501 in a web browser.

## Application Pages

### Home
Allows users to register and log in securely.

### Data
Displays weather records and provides searching, filtering and CSV downloading.

### Dashboard
Displays temperature, humidity and wind speed statistics and charts.

### Manage
Allows authenticated users to add, update and delete weather records.

### Ask AI
Uses the Groq API to answer questions about the weather dataset and supports conversation history.

## Security

Passwords are hashed using bcrypt. Parameterised SQL queries are used to reduce the risk of SQL injection.

Private files, including the SQLite database, user credentials and API keys, are excluded from GitHub using `.gitignore`.

## Data Source

Weather forecast data is obtained from the Open-Meteo API.

https://open-meteo.com/

## Limitations

- The initial dataset contains seven days of hourly weather forecasts.
- Forecasts may differ from actual weather observations.
- Weather data is not automatically refreshed in the database.
- AI-generated answers may contain inaccuracies.
- The AI receives summary statistics and up to 500 weather records per request.
- AI functionality requires an internet connection and a valid Groq API key.
- Authenticated users can modify shared weather records.
- The application is designed for educational purposes and local use.

## Future Improvements

- Automatic weather data updates.
- Support for additional cities.
- Advanced weather visualisations.
- User roles and permissions.
- Online deployment.

## Coursework

Module: CST1510

Assessment: Coursework 2

Project: Dubai Weather Dashboard
