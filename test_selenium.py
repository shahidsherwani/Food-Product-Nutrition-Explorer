import os
import time
import threading
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

import database.db as db
from database.products import save_product
from app import app

BASE_URL = "http://127.0.0.1:5050"
TEST_DB  = os.path.join(os.path.dirname(__file__), "database", "test_selenium.db")

NUTELLA_BARCODE = "3017620422003"

SAMPLE_PRODUCT = {
    "barcode":        "9999999999999",
    "name":           "Selenium Test Biscuit",
    "brand":          "TestBrand",
    "nutriscore":     "B",
    "energy_kcal":    420.0,
    "fat":            14.0,
    "saturated_fat":  5.0,
    "carbs":          65.0,
    "sugars":         22.0,
    "protein":        7.0,
    "salt":           0.4,
    "ingredients":    "Wheat flour, sugar, butter",
    "allergens":      "en:gluten,en:milk",
    "origin_country": "France",
    "image_url":      "",
}


def _start_flask():
    app.run(port=5050, use_reloader=False, threaded=True)


class TestSelenium(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Point app at a dedicated test database
        db.DB_PATH = TEST_DB
        db.init_db()

        # Start Flask in a background daemon thread
        cls.server = threading.Thread(target=_start_flask, daemon=True)
        cls.server.start()
        time.sleep(1.5)   # give Flask time to bind the port

        # Launch headless Chrome
        opts = Options()
        opts.add_argument("--headless")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--window-size=1280,900")
        cls.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=opts,
        )
        cls.wait = WebDriverWait(cls.driver, 12)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)

    # ------------------------------------------------------------------
    # TC-S01  Home page loads
    # ------------------------------------------------------------------
    def test_01_home_page_loads(self):
        self.driver.get(BASE_URL + "/")
        self.assertIn("Nutrition Explorer", self.driver.title)
        heading = self.driver.find_element(By.TAG_NAME, "h1")
        self.assertIn("Explorer", heading.text)

    # ------------------------------------------------------------------
    # TC-S02  Navbar links are present
    # ------------------------------------------------------------------
    def test_02_navbar_has_links(self):
        self.driver.get(BASE_URL + "/")
        links = self.driver.find_elements(By.CSS_SELECTOR, "nav a.nav-link")
        texts = [l.text for l in links]
        self.assertTrue(any("Search" in t for t in texts))
        self.assertTrue(any("Saved"  in t for t in texts))
        self.assertTrue(any("Map"    in t for t in texts))

    # ------------------------------------------------------------------
    # TC-S03  Search box has required attribute (blocks empty submit)
    # ------------------------------------------------------------------
    def test_03_search_field_required(self):
        self.driver.get(BASE_URL + "/")
        field = self.driver.find_element(By.NAME, "q")
        # HTML5 required returns "" (empty string) when present
        required = field.get_attribute("required")
        self.assertIsNotNone(required)

    # ------------------------------------------------------------------
    # TC-S04  Search returns product cards for "nutella"
    # ------------------------------------------------------------------
    def test_04_search_returns_results(self):
        self.driver.get(BASE_URL + "/search?q=nutella")
        cards = self.wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product-card"))
        )
        self.assertGreater(len(cards), 0)

    # ------------------------------------------------------------------
    # TC-S05  Search with no results shows warning banner
    # ------------------------------------------------------------------
    def test_05_search_no_results_shows_warning(self):
        self.driver.get(BASE_URL + "/search?q=xyzxyzxyz999")
        alert = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".alert-warning"))
        )
        self.assertIn("No products found", alert.text)

    # ------------------------------------------------------------------
    # TC-S06  Product detail page shows name and nutrition table
    # ------------------------------------------------------------------
    def test_06_product_page_shows_details(self):
        self.driver.get(BASE_URL + f"/product/{NUTELLA_BARCODE}")
        heading = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "h2"))
        )
        self.assertIn("Nutella", heading.text)
        # Nutrition table must be present
        table = self.driver.find_element(By.CSS_SELECTOR, "table.nutrition-table")
        self.assertIsNotNone(table)

    # ------------------------------------------------------------------
    # TC-S07  Product page has a Save button when product not yet saved
    # ------------------------------------------------------------------
    def test_07_product_page_has_save_button(self):
        self.driver.get(BASE_URL + f"/product/{NUTELLA_BARCODE}")
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h2")))
        # Either "Save to Favourites" or "✓ Saved" must be present
        buttons = self.driver.find_elements(By.CSS_SELECTOR, ".btn-save, .btn-saved")
        self.assertGreater(len(buttons), 0)

    # ------------------------------------------------------------------
    # TC-S08  Invalid barcode shows error on product page
    # ------------------------------------------------------------------
    def test_08_invalid_barcode_shows_error(self):
        self.driver.get(BASE_URL + "/product/0000000000000")
        alert = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".alert"))
        )
        self.assertIn("not found", alert.text.lower())

    # ------------------------------------------------------------------
    # TC-S09  History page loads (empty state)
    # ------------------------------------------------------------------
    def test_09_history_page_empty(self):
        self.driver.get(BASE_URL + "/history")
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h2")))
        self.assertIn("Saved", self.driver.title)

    # ------------------------------------------------------------------
    # TC-S10  History page shows saved product
    # ------------------------------------------------------------------
    def test_10_history_shows_saved_product(self):
        save_product(SAMPLE_PRODUCT)
        self.driver.get(BASE_URL + "/history")
        card = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".product-card"))
        )
        self.assertIn("Selenium Test Biscuit", card.text)

    # ------------------------------------------------------------------
    # TC-S11  Delete button removes product from history
    # ------------------------------------------------------------------
    def test_11_delete_removes_product(self):
        self.driver.get(BASE_URL + "/history")
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".product-card")))

        # Click the delete (bin) button — dismiss the confirm dialog
        delete_btn = self.driver.find_element(
            By.CSS_SELECTOR, "form[action*='/delete'] button"
        )
        # Override window.confirm so it returns True automatically
        self.driver.execute_script("window.confirm = function(){ return true; }")
        delete_btn.click()

        # After redirect, card should be gone
        self.wait.until(EC.url_contains("/history"))
        cards = self.driver.find_elements(By.CSS_SELECTOR, ".product-card")
        self.assertEqual(len(cards), 0)

    # ------------------------------------------------------------------
    # TC-S12  Compare page shows error when only 1 code given
    # ------------------------------------------------------------------
    def test_12_compare_one_code_shows_error(self):
        self.driver.get(BASE_URL + f"/compare?codes={NUTELLA_BARCODE}")
        alert = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".alert"))
        )
        self.assertIn("least 2", alert.text)

    # ------------------------------------------------------------------
    # TC-S13  Compare page shows charts for two valid products
    # ------------------------------------------------------------------
    def test_13_compare_two_products_shows_charts(self):
        self.driver.get(
            BASE_URL + f"/compare?codes={NUTELLA_BARCODE},737628064502"
        )
        # Nutrition table must appear
        table = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "table.nutrition-table"))
        )
        self.assertIsNotNone(table)
        # Both canvas elements (bar chart + doughnut) must be in the DOM
        canvases = self.driver.find_elements(By.TAG_NAME, "canvas")
        self.assertGreaterEqual(len(canvases), 2)

    # ------------------------------------------------------------------
    # TC-S14  Map page loads and contains a Folium iframe
    # ------------------------------------------------------------------
    def test_14_map_page_loads(self):
        self.driver.get(BASE_URL + "/map")
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h2")))
        # Folium renders an iframe inside the page
        iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
        self.assertGreater(len(iframes), 0)

    # ------------------------------------------------------------------
    # TC-S15  JSON API returns valid JSON for a known barcode
    # ------------------------------------------------------------------
    def test_15_json_api_valid_barcode(self):
        self.driver.get(BASE_URL + f"/product_json/{NUTELLA_BARCODE}")
        body = self.driver.find_element(By.TAG_NAME, "body").text
        self.assertIn("Nutella", body)
        self.assertIn("energy_kcal", body)


if __name__ == "__main__":
    unittest.main(verbosity=2)
