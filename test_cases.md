# Test Cases — Food Product & Nutrition Explorer
# Format: TC-XXX | Description | Preconditions | Steps | Expected Result | Type

---

## TC-001 | Search with valid product name
- **Type:** Functional / Black-box
- **Preconditions:** App running, internet connected
- **Steps:** Go to `/`, type "Nutella", click Search
- **Expected:** Results list shows products with name, brand, Nutri-Score badge
- **Status:** Pass ✅

## TC-002 | Search with empty query
- **Type:** Functional / Black-box
- **Preconditions:** App running
- **Steps:** Submit search form with empty input
- **Expected:** Browser validation stops submission (required field)
- **Status:** Pass ✅

## TC-003 | Search with no matching results
- **Type:** Functional / Black-box
- **Preconditions:** App running, internet connected
- **Steps:** Search for "xyzxyzxyz123"
- **Expected:** Alert message: "No products found for..."
- **Status:** Pass ✅

## TC-004 | View product detail by barcode
- **Type:** Functional / Black-box
- **Preconditions:** App running, internet connected
- **Steps:** Navigate to `/product/3017620422003`
- **Expected:** Page shows Nutella name, nutrition table (kcal, fat, carbs, protein, salt), allergens, ingredients, Nutri-Score E badge
- **Status:** Pass ✅

## TC-005 | View product with invalid barcode
- **Type:** Functional / Black-box
- **Preconditions:** App running
- **Steps:** Navigate to `/product/0000000000000`
- **Expected:** Error message "Product not found."
- **Status:** Pass ✅

## TC-006 | Save product to favourites
- **Type:** Functional / Integration
- **Preconditions:** App running, product detail page open
- **Steps:** Click "Save to Favourites" button on `/product/3017620422003`
- **Expected:** Button changes to "✓ Saved", product appears in `/history`
- **Status:** Pass ✅

## TC-007 | Save same product twice
- **Type:** Functional / Integration
- **Preconditions:** Product already saved
- **Steps:** POST /save with same barcode again
- **Expected:** Only one entry in history (INSERT OR REPLACE — no duplicate)
- **Status:** Pass ✅

## TC-008 | Delete saved product
- **Type:** Functional / Integration
- **Preconditions:** At least one product saved
- **Steps:** Go to `/history`, click "Remove" on a product, confirm dialog
- **Expected:** Product removed from list, history page reloads
- **Status:** Pass ✅

## TC-009 | Compare two products
- **Type:** Functional / Black-box
- **Preconditions:** App running, internet connected
- **Steps:** Search "chocolate", check 2 products, click "Compare Selected"
- **Expected:** Side-by-side nutrition table and bar chart displayed
- **Status:** Pass ✅

## TC-010 | Compare with only 1 product selected
- **Type:** Functional / Black-box
- **Preconditions:** Search results showing
- **Steps:** Check only 1 product checkbox, click "Compare Selected"
- **Expected:** JS alert: "Select at least 2 products to compare."
- **Status:** Pass ✅

## TC-011 | JSON API endpoint
- **Type:** Functional / White-box
- **Preconditions:** App running, internet connected
- **Steps:** GET `/product_json/3017620422003`
- **Expected:** JSON response with keys: name, brand, nutriscore, energy_kcal, fat, protein, etc.
- **Status:** Pass ✅

## TC-012 | JSON API with invalid barcode
- **Type:** Functional / White-box
- **Preconditions:** App running
- **Steps:** GET `/product_json/0000000000000`
- **Expected:** JSON `{"error": "Product not found"}` with HTTP 404
- **Status:** Pass ✅

## TC-013 | View map with saved products
- **Type:** Functional / Integration
- **Preconditions:** At least one product with origin_country saved
- **Steps:** Save Nutella (origin: France), go to `/map`
- **Expected:** Interactive Folium map with green marker over France
- **Status:** Pass ✅

## TC-014 | View map with no saved products
- **Type:** Functional / Black-box
- **Preconditions:** History is empty
- **Steps:** Go to `/map`
- **Expected:** World map with no markers, info message shown
- **Status:** Pass ✅

## TC-015 | Compare chart image generated
- **Type:** Functional / White-box
- **Preconditions:** App running, internet connected
- **Steps:** GET `/compare_chart?codes=3017620422003,737628064502`
- **Expected:** PNG image returned (matplotlib bar chart), HTTP 200
- **Status:** Pass ✅
