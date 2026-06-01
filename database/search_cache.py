import time
import json
from database.db import get_connection

CACHE_TTL_SECONDS = 3600


def is_cache_valid(query):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT cached_at FROM search_cache WHERE query = ?", (query,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return False
    return (int(time.time()) - row["cached_at"]) < CACHE_TTL_SECONDS


def get_cached_results(query):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT results FROM search_cache WHERE query = ?", (query,))
    row = cur.fetchone()
    conn.close()
    if row:
        return json.loads(row["results"])
    return None


def save_search_cache(query, results):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT OR REPLACE INTO search_cache (query, results, cached_at)
        VALUES (?, ?, ?)
    """, (query, json.dumps(results), int(time.time())))
    conn.commit()
    conn.close()
