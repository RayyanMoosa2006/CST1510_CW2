
# Dubai Weather Dashboard

## Project Overview

The Dubai Weather Dashboard is a Python-based web application developed for CST1510 Coursework 2.

The application collects hourly weather forecast data from the Open-Meteo API and allows users to explore temperature, humidity and wind speed through an interactive dashboard.


## Live Application

The Dubai Weather Dashboard has been successfully deployed using Streamlit Community Cloud.

**Application URL:** [Insert your deployed URL here](https://cst1510cw2-3ucns8k4bvl7gfvipjkfcs.streamlit.app/)

Users can register an account, log in, explore weather forecasts, manage weather records and interact with the AI assistant directly through their web browser without installing Python locally.


## Features

- User registration and secure login
- Weather data collection through an external API
- Data cleaning and processing using Pandas
- SQLite database storage
- Create, read, update and delete weather records
- Interactive weather charts and statistics
- Search and filter weather records
- CSV data export
- AI-powered weather assistant using Groq
- Automated testing using Pytest

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| Pandas | Data processing and analysis |
| SQLite | Database storage |
| Bcrypt | Password hashing |
| Requests | API communication |
| Open-Meteo | Weather forecast data |
| Groq | AI assistant |
| Pytest | Automated testing |
| GitHub | Version control |

## Installation

Clone the repository:

```bash
git clone https://github.com/RayyanMoosa2006/CST1510_CW2.git
cd CST1510_CW2
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Database Setup

The repository includes a weather dataset in DATA/raw.csv.

To download a new forecast, optionally run:

```bash
python fetch_data.py
```

Initialise the SQLite database and import the dataset:

```bash
python load_data.py
```

## AI Assistant Configuration

The AI assistant requires a Groq API key.

Create a key at:

https://console.groq.com/keys

Create a file named .streamlit/secrets.toml and add:

```toml
GROQ_API_KEY = "YOUR_API_KEY"
```

Never upload this file or your API key to GitHub.

## Running the Application

Run the following command:

```bash
python -m streamlit run main.py
```

Open the local URL displayed in the terminal.

Register a new account before accessing the protected pages.

## Application Pages

- Home: User registration and login.
- Data: View, search, filter and export weather records.
- Dashboard: Explore weather statistics and charts.
- Manage: Add, update and delete weather records.
- Ask AI: Ask questions about the weather dataset.

## Project Structure

```text
CST1510_CW2/
├── DATA/
│   └── raw.csv
├── app_model/
│   ├── __init__.py
│   ├── ai.py
│   ├── db.py
│   ├── records.py
│   ├── schema.py
│   ├── session.py
│   ├── users.py
│   └── weather_analyzer.py
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── tests/
│   └── test_project.py
├── fetch_data.py
├── load_data.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Object-Oriented Programming

The application includes two custom Python classes:

- WeatherAPI: Handles weather data collection, cleaning and CSV storage.
- WeatherAnalyzer: Calculates weather statistics and daily average temperatures.

## Testing

Run the automated tests using:

```bash
python -m pytest -v
```

Latest local test results:

- Total tests: 16
- Passed: 16
- Failed: 0
- Execution time: 2.81 seconds

The tests cover password hashing, authentication, database operations, weather calculations, missing data, duplicate data and mocked API requests.

## Security

The application implements:

- Bcrypt password hashing with salts
- Password length validation
- Parameterised SQL queries
- Protected application pages
- Session-based authentication
- Input validation
- Delete confirmation
- Private API key storage
- Gitignore rules for sensitive files

## Data Source

Weather forecast data is provided by Open-Meteo.

https://open-meteo.com/

The original dataset contains 168 hourly forecast records covering seven days in Dubai.

The dataset includes:

- Date and time
- Temperature in degrees Celsius
- Relative humidity as a percentage
- Wind speed in kilometres per hour
- City

## Limitations

- The application initially collects forecasts for Dubai.
- Forecasts are not automatically refreshed.
- The database is shared between registered users.
- The AI assistant requires an internet connection and API key.
- AI-generated responses may contain inaccuracies.
- The application is an educational project rather than a production weather service.

## Future Improvements

- Automatic weather forecast updates
- Support for multiple cities
- Improved database validation
- User roles and permissions
- Persistent cloud database storage
- Additional interface testing

## Generative AI Acknowledgement

ChatGPT was used during development for code suggestions,
implementation guidance, refactoring, debugging and automated
test development.

The project should be reviewed and understood by the student
in accordance with the university's generative AI policy.

## Author

Rayyan Moosa

CST1510 - Software Development Project

Academic Year 2026/27
