
import pandas as pd
from pathlib import Path

from app_model.db import get_connection
from app_model.schema import create_tables
from app_model.records import count_records


BASE_DIR = Path(__file__).resolve().parent


# Load weather data into the database
def load_weather(conn):

    csv_file = BASE_DIR / "DATA" / "raw.csv"

    df = pd.read_csv(csv_file)

    df = df.drop_duplicates(subset=["city", "time"])

    if count_records(conn) == 0:

        df.to_sql(
            "records",
            conn,
            if_exists="append",
            index=False
        )

        print("Weather records imported:", len(df))

    else:
        print("Weather records already exist. Import skipped.")


# Move existing users into the database
def load_users(conn):

    user_file = BASE_DIR / "DATA" / "users.txt"

    if not user_file.exists():
        print("No existing users found.")
        return

    count = 0

    with open(user_file, "r") as file:

        for line in file:

            if not line.strip():
                continue

            username, hashed = line.strip().split(",", 1)

            cursor = conn.execute(
                "INSERT OR IGNORE INTO users (username, password_hash) VALUES (?, ?)",
                (username, hashed)
            )

            count = count + cursor.rowcount

    conn.commit()

    print("New users imported:", count)


# Main program
def main():

    conn = get_connection()

    try:

        create_tables(conn)

        print("Database tables created successfully!")

        load_weather(conn)

        load_users(conn)

        print("Total weather records:", count_records(conn))

        print("Database setup completed!")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
