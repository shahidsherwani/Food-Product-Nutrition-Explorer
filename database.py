import sqlite3
import os
from datetime import datetime

DATABASE = 'food_explorer.db'

def init_db():
    """Initialize SQLite database with 3 tables"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Products table
    c.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            barcode TEXT UNIQUE,
            brand TEXT,
            api_response TEXT,
            date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Favorites table
    c.execute('''
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            date_saved TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
        )
    ''')
    
    # Search history table
    c.execute('''
        CREATE TABLE IF NOT EXISTS search_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✓ Database initialized successfully")

def save_product(name, barcode, brand, api_response):
    """Save product to database"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    try:
        c.execute('''
            INSERT INTO products (name, barcode, brand, api_response)
            VALUES (?, ?, ?, ?)
        ''', (name, barcode, brand, api_response))
        conn.commit()
        product_id = c.lastrowid
        return product_id
    except sqlite3.IntegrityError:
        return None
    finally:
        conn.close()

def get_products():
    """Retrieve all products from database"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT * FROM products')
    products = c.fetchall()
    conn.close()
    return products

def save_favorite(product_id):
    """Save product to favorites"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('INSERT INTO favorites (product_id) VALUES (?)', (product_id,))
    conn.commit()
    conn.close()

def get_favorites():
    """Get all favorite products"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        SELECT p.* FROM products p
        JOIN favorites f ON p.id = f.product_id
        ORDER BY f.date_saved DESC
    ''')
    favorites = c.fetchall()
    conn.close()
    return favorites

def add_search_history(query):
    """Log search query"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('INSERT INTO search_history (query) VALUES (?)', (query,))
    conn.commit()
    conn.close()

def get_search_history():
    """Get recent searches"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT DISTINCT query FROM search_history ORDER BY timestamp DESC LIMIT 10')
    history = c.fetchall()
    conn.close()
    return history

if __name__ == '__main__':
    init_db()