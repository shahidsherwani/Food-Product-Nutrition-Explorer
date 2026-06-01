import unittest
from unittest.mock import patch, MagicMock
from services.food_service import search_products, get_product_by_barcode
from services.country_service import get_country_coords


MOCK_PRODUCT_JSON = {
    "status": 1,
    "product": {
        "product_name": "Nutella",
        "brands": "Ferrero",
        "nutriscore_grade": "e",
        "nutriments": {
            "energy-kcal_100g": 539,
            "fat_100g": 30.9,
            "saturated-fat_100g": 10.6,
            "carbohydrates_100g": 57.5,
            "sugars_100g": 56.3,
            "proteins_100g": 6.3,
            "salt_100g": 0.107
        },
        "ingredients_text": "Sugar, palm oil, hazelnuts...",
        "allergens": "en:gluten,en:nuts",
        "countries": "France",
        "image_url": "https://example.com/nutella.jpg",
        "quantity": "400g",
        "categories": "Spreads"
    }
}

MOCK_SEARCH_JSON = {
    "products": [
        {
            "code": "3017620422003",
            "product_name": "Nutella",
            "brands": "Ferrero",
            "nutriscore_grade": "e",
            "image_small_url": "https://example.com/nutella-small.jpg",
            "countries_tags": ["en:france"]
        },
        {
            "code": "123456",
            "product_name": "Nutella B-Ready",
            "brands": "Ferrero",
            "nutriscore_grade": "d",
            "image_small_url": "",
            "countries_tags": []
        },
        {
            "code": "999",
            "product_name": "",
            "brands": "Ferrero"
        }
    ]
}


class TestGetProductByBarcode(unittest.TestCase):

    @patch("services.food_service.requests.get")
    def test_valid_barcode_returns_product(self, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = MOCK_PRODUCT_JSON
        mock_get.return_value.raise_for_status = MagicMock()

        result = get_product_by_barcode("3017620422003")
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "Nutella")
        self.assertEqual(result["nutriscore"], "E")
        self.assertEqual(result["energy_kcal"], 539)

    @patch("services.food_service.requests.get")
    def test_invalid_barcode_returns_none(self, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = {"status": 0}
        mock_get.return_value.raise_for_status = MagicMock()

        result = get_product_by_barcode("0000000000000")
        self.assertIsNone(result)

    @patch("services.food_service.requests.get")
    def test_timeout_returns_none(self, mock_get):
        import requests as req
        mock_get.side_effect = req.exceptions.Timeout
        self.assertIsNone(get_product_by_barcode("3017620422003"))

    @patch("services.food_service.requests.get")
    def test_network_error_returns_none(self, mock_get):
        import requests as req
        mock_get.side_effect = req.exceptions.ConnectionError
        self.assertIsNone(get_product_by_barcode("3017620422003"))


class TestSearchProducts(unittest.TestCase):

    @patch("services.food_service.requests.get")
    @patch("services.food_service.is_cache_valid", return_value=False)
    @patch("services.food_service.save_search_cache")
    def test_search_returns_list(self, _mock_save, _mock_cache, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = MOCK_SEARCH_JSON
        mock_get.return_value.raise_for_status = MagicMock()

        results = search_products("nutella")
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["name"], "Nutella")
        self.assertEqual(results[0]["nutriscore"], "E")

    @patch("services.food_service.requests.get")
    @patch("services.food_service.is_cache_valid", return_value=False)
    @patch("services.food_service.save_search_cache")
    def test_empty_search_returns_empty_list(self, mock_save, mock_cache, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = {"products": []}
        mock_get.return_value.raise_for_status = MagicMock()

        results = search_products("xyzxyzxyz")
        self.assertEqual(results, [])

    @patch("services.food_service.requests.get")
    @patch("services.food_service.is_cache_valid", return_value=False)
    @patch("services.food_service.save_search_cache")
    def test_timeout_returns_empty_list(self, mock_save, mock_cache, mock_get):
        import requests as req
        mock_get.side_effect = req.exceptions.Timeout
        self.assertEqual(search_products("nutella"), [])

    @patch("services.food_service.is_cache_valid", return_value=True)
    @patch("services.food_service.get_cached_results", return_value=[{"name": "Cached Product"}])
    def test_cache_hit_returns_cached(self, mock_cache_results, mock_valid):
        results = search_products("nutella")
        self.assertEqual(results[0]["name"], "Cached Product")


class TestGetCountryCoords(unittest.TestCase):

    @patch("services.country_service.requests.get")
    def test_valid_country_returns_coords(self, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = [
            {"latlng": [46.0, 2.0], "name": {"common": "France"}}
        ]
        mock_get.return_value.raise_for_status = MagicMock()

        result = get_country_coords("France")
        self.assertIsNotNone(result)
        self.assertEqual(result["lat"], 46.0)
        self.assertEqual(result["name"], "France")

    def test_empty_country_returns_none(self):
        self.assertIsNone(get_country_coords(""))

    def test_none_country_returns_none(self):
        self.assertIsNone(get_country_coords(None))

    @patch("services.country_service.requests.get")
    def test_api_error_returns_none(self, mock_get):
        mock_get.side_effect = Exception("API down")
        self.assertIsNone(get_country_coords("France"))


if __name__ == "__main__":
    unittest.main()
