
import sqlite3
import pytest
import pandas as pd

from unittest.mock import patch, Mock

from app_model.schema import create_tables
from app_model.users import (
    generate_hash, is_valid_hash, register, login
)
from app_model.records import (
    add_record, get_records, search_records,
    update_record, delete_record, count_records
)
from app_model.weather_analyzer import WeatherAnalyzer
from fetch_data import WeatherAPI


# Temporary database for testing
@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")
    create_tables(connection)

    yield connection

    connection.close()


# Sample weather record
@pytest.fixture
def weather_record(conn):
    return add_record(
        conn, "2026-12-15 10:00:00",
        25.0, 60.0, 12.0, "Dubai"
    )


# T01 - Password hashing
def test_password_hash():
    password = "Weather123"
    hashed = generate_hash(password)

    assert hashed != password
    assert hashed.startswith("$2")


# T02 - Correct password
def test_correct_password():
    hashed = generate_hash("Weather123")

    assert is_valid_hash("Weather123", hashed)


# T03 - Incorrect password
def test_wrong_password():
    hashed = generate_hash("Weather123")

    assert not is_valid_hash("WrongPassword", hashed)


# T04 - Registration and login
def test_register_and_login(conn):
    success, message = register(
        conn, "testuser", "Weather123"
    )

    assert success is True
    assert login(conn, "testuser", "Weather123")


# T05 - Duplicate username
def test_duplicate_username(conn):
    register(conn, "testuser", "Weather123")

    success, message = register(
        conn, "testuser", "Another123"
    )

    assert success is False


# T06 - Short password
def test_short_password(conn):
    success, message = register(
        conn, "testuser", "abc"
    )

    assert success is False


# T07 - Create weather record
def test_create_record(conn, weather_record):
    assert weather_record > 0
    assert count_records(conn) == 1


# T08 - Read weather records
def test_read_records(conn, weather_record):
    df = get_records(conn)

    assert len(df) == 1
    assert df.iloc[0]["temperature"] == 25.0


# T09 - Search weather records
def test_search_records(conn, weather_record):
    results = search_records(conn, "Dubai")

    assert len(results) == 1
    assert results.iloc[0]["city"] == "Dubai"
    assert search_records(conn, "London").empty


# T10 - Update weather record
def test_update_record(conn, weather_record):
    update_record(
        conn, weather_record, 30.0, 65.0, 15.0
    )

    df = get_records(conn)

    assert df.iloc[0]["temperature"] == 30.0
    assert df.iloc[0]["humidity"] == 65.0
    assert df.iloc[0]["wind_speed"] == 15.0


# T11 - Delete weather record
def test_delete_record(conn, weather_record):
    delete_record(conn, weather_record)

    assert count_records(conn) == 0


# T12 - Average temperature
def test_average_temperature():
    df = pd.DataFrame({
        "temperature": [20, 25, 30]
    })

    analyzer = WeatherAnalyzer(df)

    assert analyzer.average_temperature() == 25


# T13 - Highest and lowest temperature
def test_temperature_extremes():
    df = pd.DataFrame({
        "temperature": [20, 25, 30]
    })

    analyzer = WeatherAnalyzer(df)

    assert analyzer.highest_temperature() == 30
    assert analyzer.lowest_temperature() == 20


# T14 - Missing weather data
def test_missing_data():
    weather = WeatherAPI("Dubai", 25.2048, 55.2708)

    data = {
        "time": [
            "2026-12-15T10:00",
            "2026-12-15T11:00"
        ],
        "temperature_2m": [25, None],
        "relative_humidity_2m": [60, 65],
        "wind_speed_10m": [12, 15]
    }

    df = weather.clean_data(data)

    assert len(df) == 1


# T15 - Duplicate weather data
def test_duplicate_data():
    weather = WeatherAPI("Dubai", 25.2048, 55.2708)

    data = {
        "time": [
            "2026-12-15T10:00",
            "2026-12-15T10:00"
        ],
        "temperature_2m": [25, 25],
        "relative_humidity_2m": [60, 60],
        "wind_speed_10m": [12, 12]
    }

    df = weather.clean_data(data)

    assert len(df) == 1


# T16 - Mock API request
def test_mock_api():
    weather = WeatherAPI("Dubai", 25.2048, 55.2708)

    fake_data = {
        "time": ["2026-12-15T10:00"],
        "temperature_2m": [25],
        "relative_humidity_2m": [60],
        "wind_speed_10m": [12]
    }

    mock_response = Mock()
    mock_response.json.return_value = {
        "hourly": fake_data
    }

    with patch(
        "fetch_data.requests.get",
        return_value=mock_response
    ) as mock_get:

        result = weather.fetch_weather()

        assert result == fake_data
        mock_get.assert_called_once()
