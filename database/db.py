import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "nutrition.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            barcode       TEXT UNIQUE,
            name          TEXT,
            brand         TEXT,
            nutriscore    TEXT,
            energy_kcal   REAL,
            fat           REAL,
            saturated_fat REAL,
            carbs         REAL,
            sugars        REAL,
            protein       REAL,
            salt          REAL,
            ingredients   TEXT,
            allergens     TEXT,
            origin_country TEXT,
            image_url     TEXT,
            saved_at      INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS search_cache (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            query      TEXT UNIQUE,
            results    TEXT,
            cached_at  INTEGER
        )
    """)

    conn.commit()
    conn.close()


init_db()
