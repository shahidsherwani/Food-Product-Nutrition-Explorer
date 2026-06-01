import requests

COUNTRIES_URL = "https://restcountries.com/v3.1/name/{}"


def get_country_coords(country_name):
    if not country_name:
        return None
    try:
        clean = country_name.strip().lower()
        clean = clean.replace("en:", "").replace("-", " ")
        r = requests.get(COUNTRIES_URL.format(clean), timeout=5)
        r.raise_for_status()
        data = r.json()
        latlng = data[0].get("latlng", [])
        if len(latlng) >= 2:
            return {
                "lat":  latlng[0],
                "lon":  latlng[1],
                "name": data[0].get("name", {}).get("common", country_name)
            }
        return None
    except Exception:
        return None
