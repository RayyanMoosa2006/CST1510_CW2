
import pandas as pd


# Get all weather records
def get_records(conn):

    df = pd.read_sql_query(
        "SELECT * FROM records ORDER BY time",
        conn
    )

    return df


# Search weather records by city
def search_records(conn, city):

    df = pd.read_sql_query(
        "SELECT * FROM records WHERE city LIKE ? ORDER BY time",
        conn,
        params=("%" + city + "%",)
    )

    return df


# Add a new weather record
def add_record(conn, time, temperature, humidity, wind_speed, city):

    cursor = conn.execute("""
        INSERT INTO records
        (time, temperature, humidity, wind_speed, city)
        VALUES (?, ?, ?, ?, ?)
    """, (time, temperature, humidity, wind_speed, city))

    conn.commit()

    return cursor.lastrowid


# Update an existing weather record
def update_record(conn, record_id, temperature, humidity, wind_speed):

    conn.execute("""
        UPDATE records
        SET temperature = ?, humidity = ?, wind_speed = ?
        WHERE id = ?
    """, (temperature, humidity, wind_speed, record_id))

    conn.commit()


# Delete a weather record
def delete_record(conn, record_id):

    conn.execute(
        "DELETE FROM records WHERE id = ?",
        (record_id,)
    )

    conn.commit()


# Count the number of weather records
def count_records(conn):

    cursor = conn.execute(
        "SELECT COUNT(*) FROM records"
    )

    return cursor.fetchone()[0]
