import requests
from database.search_cache import is_cache_valid, get_cached_results, save_search_cache

SEARCH_URL  = "https://world.openfoodfacts.org/cgi/search.pl"
PRODUCT_URL = "https://world.openfoodfacts.org/api/v0/product/{}.json"

HEADERS = {
    "User-Agent": "FoodNutritionExplorer/1.0 (student project; github.com/Sameer-kulkarni-s)"
}


def search_products(query, page=1, page_size=20):
    cache_key = f"{query.lower().strip()}_{page}"

    if is_cache_valid(cache_key):
        print(f"{'='*10} Cache HIT: search '{query}' {'='*10}")
        return get_cached_results(cache_key)

    params = {
        "search_terms": query,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page": page,
        "page_size": page_size,
        "fields": "code,product_name,brands,nutriscore_grade,image_small_url,countries_tags"
    }
    try:
        r = requests.get(SEARCH_URL, params=params, headers=HEADERS, timeout=10)
        r.raise_for_status()
        data = r.json()
        products = []
        for p in data.get("products", []):
            if not p.get("product_name"):
                continue
            products.append({
                "barcode":   p.get("code", ""),
                "name":      p.get("product_name", "Unknown"),
                "brand":     p.get("brands", ""),
                "nutriscore": p.get("nutriscore_grade", "").upper(),
                "image":     p.get("image_small_url", ""),
                "countries": p.get("countries_tags", [])
            })
        print(f"{'*'*10} API CALL: search '{query}' — {len(products)} results {'*'*10}")
        save_search_cache(cache_key, products)
        return products
    except requests.exceptions.Timeout:
        return []
    except requests.exceptions.RequestException:
        return []


def get_product_by_barcode(barcode):
    try:
        r = requests.get(PRODUCT_URL.format(barcode), headers=HEADERS, timeout=10)
        r.raise_for_status()
        data = r.json()
        if data.get("status") != 1:
            return None
        p = data.get("product", {})
        nutriments = p.get("nutriments", {})
        return {
            "barcode":       barcode,
            "name":          p.get("product_name", "Unknown"),
            "brand":         p.get("brands", ""),
            "nutriscore":    p.get("nutriscore_grade", "").upper(),
            "energy_kcal":   nutriments.get("energy-kcal_100g"),
            "fat":           nutriments.get("fat_100g"),
            "saturated_fat": nutriments.get("saturated-fat_100g"),
            "carbs":         nutriments.get("carbohydrates_100g"),
            "sugars":        nutriments.get("sugars_100g"),
            "protein":       nutriments.get("proteins_100g"),
            "salt":          nutriments.get("salt_100g"),
            "ingredients":   p.get("ingredients_text", ""),
            "allergens":     p.get("allergens", ""),
            "origin_country": p.get("countries", ""),
            "image_url":     p.get("image_url", ""),
            "quantity":      p.get("quantity", ""),
            "categories":    p.get("categories", "")
        }
    except requests.exceptions.Timeout:
        return None
    except requests.exceptions.RequestException:
        return None
