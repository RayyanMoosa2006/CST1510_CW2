
import sqlite3
from pathlib import Path


# Location of the database
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "DATA" / "app.db"


# Connect to the database
def get_connection():

    DB_PATH.parent.mkdir(exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    return conn
