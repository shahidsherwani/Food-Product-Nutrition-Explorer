import sqlite3
from datetime import datetime

DB = "food_explorer.db"

def get_conn():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row   # lets you access columns by name
    return conn

def create_table():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                barcode         TEXT UNIQUE,
                name            TEXT,
                brand           TEXT,
                nutriscore      TEXT,
                energy_kcal     REAL,
                fat             REAL,
                saturated_fat   REAL,
                carbs           REAL,
                sugars          REAL,
                protein         REAL,
                salt            REAL,
                ingredients     TEXT,
                allergens       TEXT,
                origin_country  TEXT,
                image_url       TEXT,
                saved_at        INTEGER
            )
        """)

def save_product(data: dict):
    """Insert or ignore a product. data keys match column names."""
    sql = """
        INSERT OR IGNORE INTO products
        (barcode, name, brand, nutriscore, energy_kcal, fat,
         saturated_fat, carbs, sugars, protein, salt,
         ingredients, allergens, origin_country, image_url, saved_at)
        VALUES
        (:barcode, :name, :brand, :nutriscore, :energy_kcal, :fat,
         :saturated_fat, :carbs, :sugars, :protein, :salt,
         :ingredients, :allergens, :origin_country, :image_url, :saved_at)
    """
    data.setdefault("saved_at", int(datetime.utcnow().timestamp()))
    with get_conn() as conn:
        conn.execute(sql, data)

def get_all():
    with get_conn() as conn:
        return conn.execute("SELECT * FROM products ORDER BY saved_at DESC").fetchall()

def get_by_barcode(barcode: str):
    with get_conn() as conn:
        return conn.execute(
            "SELECT * FROM products WHERE barcode = ?", (barcode,)
        ).fetchone()

def delete(product_id: int):
    with get_conn() as conn:
        conn.execute("DELETE FROM products WHERE id = ?", (product_id,))

def get_origin_countries():
    """Return a list of distinct non-null origin countries."""
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT DISTINCT origin_country FROM products WHERE origin_country IS NOT NULL"
        ).fetchall()
    return [r["origin_country"] for r in rows]