import unittest
import os
from database import db
from database.products import (
    save_product, get_all_products,
    get_product_by_barcode, delete_product
)

TEST_DB = "test_nutrition.db"


def use_test_db():
    db.DB_PATH = TEST_DB


class TestDatabase(unittest.TestCase):

    def setUp(self):
        use_test_db()
        db.init_db()

    def tearDown(self):
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)

    def _sample(self, barcode="1234567890", name="Test Choc"):
        return {
            "barcode": barcode, "name": name, "brand": "TestBrand",
            "nutriscore": "C", "energy_kcal": 250.0, "fat": 10.0,
            "saturated_fat": 4.0, "carbs": 35.0, "sugars": 20.0,
            "protein": 5.0, "salt": 0.5, "ingredients": "Sugar, cocoa",
            "allergens": "en:milk", "origin_country": "Germany",
            "image_url": "https://example.com/img.jpg"
        }

    def test_save_and_retrieve(self):
        save_product(self._sample())
        result = get_product_by_barcode("1234567890")
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "Test Choc")
        self.assertEqual(result["energy_kcal"], 250.0)

    def test_save_duplicate_updates_not_duplicates(self):
        p = self._sample()
        save_product(p)
        p["name"] = "Updated Choc"
        save_product(p)
        all_products = get_all_products()
        self.assertEqual(len(all_products), 1)
        self.assertEqual(all_products[0]["name"], "Updated Choc")

    def test_get_all_empty(self):
        self.assertEqual(get_all_products(), [])

    def test_get_all_multiple(self):
        save_product(self._sample("111", "A"))
        save_product(self._sample("222", "B"))
        save_product(self._sample("333", "C"))
        self.assertEqual(len(get_all_products()), 3)

    def test_delete_product(self):
        save_product(self._sample())
        pid = get_all_products()[0]["id"]
        delete_product(pid)
        self.assertEqual(get_all_products(), [])

    def test_delete_nonexistent_does_not_crash(self):
        delete_product(9999)
        self.assertEqual(get_all_products(), [])

    def test_get_by_barcode_not_found_returns_none(self):
        self.assertIsNone(get_product_by_barcode("nonexistent"))

    def test_saved_at_is_set(self):
        save_product(self._sample())
        result = get_product_by_barcode("1234567890")
        self.assertGreater(result["saved_at"], 0)


if __name__ == "__main__":
    unittest.main()
