import time
from database.db import get_connection


def save_product(product):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT OR REPLACE INTO products
        (barcode, name, brand, nutriscore, energy_kcal, fat, saturated_fat,
         carbs, sugars, protein, salt, ingredients, allergens,
         origin_country, image_url, saved_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        product.get("barcode"),
        product.get("name"),
        product.get("brand"),
        product.get("nutriscore"),
        product.get("energy_kcal"),
        product.get("fat"),
        product.get("saturated_fat"),
        product.get("carbs"),
        product.get("sugars"),
        product.get("protein"),
        product.get("salt"),
        product.get("ingredients"),
        product.get("allergens"),
        product.get("origin_country"),
        product.get("image_url"),
        int(time.time())
    ))
    conn.commit()
    conn.close()


def get_all_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products ORDER BY saved_at DESC")
    rows = [dict(row) for row in cur.fetchall()]
    conn.close()
    return rows


def get_product_by_barcode(barcode):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE barcode = ?", (barcode,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def delete_product(product_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
