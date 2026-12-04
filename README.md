# Food Product & Nutrition Explorer

A Flask web application for searching food products, viewing nutrition facts, comparing products side-by-side, and exploring product origins on an interactive map.

Data is sourced from the **Open Food Facts API** and **REST Countries API**, stored locally in SQLite, and visualised with Chart.js and Folium.

---

## My contribution

I contributed to the Flask routes, SQLite database layer and Folium origin map in this academic team project.

## Application preview

![Food Explorer search page](docs/screenshots/search.jpg)

Actual local Flask application, showing the search entry point and the product comparison and map features. Captured from the checked-out project.

## Features

- **Search** millions of food products by name or brand
- **Product detail** — nutrition facts per 100g, ingredients, allergens, Nutri-Score badge, origin country
- **Compare** up to 3 products side-by-side with macronutrient bar chart and Nutri-Score doughnut chart
- **Save to Favourites** — persist products to a local SQLite database
- **History panel** — view, browse, and delete saved products with an energy comparison chart
- **Origin map** — interactive Folium map showing where saved products come from
- **Search cache** — API results cached in SQLite for 1 hour to reduce repeat calls
- **JSON API** endpoint at `/product_json/<barcode>` for programmatic access

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| Web framework | Flask + Jinja2 |
| Frontend | HTML, Bootstrap 5, Chart.js |
| Database | SQLite (`sqlite3` module) |
| Maps | Folium |
| HTTP / APIs | `requests` module |
| Testing | `pytest`, `unittest`, Selenium (WebDriver) |

---

## REST APIs Used

| API | Purpose | Docs |
|---|---|---|
| Open Food Facts Search | Search products by name/brand | https://openfoodfacts.github.io/openfoodfacts-server/api/ |
| Open Food Facts Barcode | Full nutrition data by barcode | https://world.openfoodfacts.org/api/v0/product/{barcode}.json |
| REST Countries | Country coordinates for map markers | https://restcountries.com |

---

## Project Structure

```
Food-Product-Nutrition-Explorer/
│
├── app.py                        # Flask routes (all endpoints)
├── requirements.txt              # Python dependencies
│
├── database/
│   ├── db.py                     # SQLite connection + schema init
│   ├── products.py               # Save / fetch / delete saved products
│   └── search_cache.py           # Cache API search results (1hr TTL)
│
├── services/
│   ├── food_service.py           # Open Food Facts API integration
│   └── country_service.py        # REST Countries API integration
│
├── visualizations/
│   └── charts.py                 # Chart.js config builders (bar, doughnut, history)
│
├── templates/
│   ├── base.html                 # Shared navbar + layout
│   ├── index.html                # Search page
│   ├── product.html              # Product detail page
│   ├── compare.html              # Side-by-side comparison
│   ├── history.html              # Saved products panel
│   └── map.html                  # Folium origin map
│
├── static/
│   └── css/style.css             # Custom styles
│
├── test_db.py                    # Unit tests — database layer
├── test_api.py                   # Unit tests — API service layer (mocked)
├── test_app.py                   # Integration tests — Flask routes
└── test_selenium.py              # End-to-end browser tests (Selenium)
```

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/shahidsherwani/Food-Product-Nutrition-Explorer.git
cd Food-Product-Nutrition-Explorer
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

Open your browser at **http://127.0.0.1:5001**

The SQLite database (`database/nutrition.db`) is created automatically on first run — no setup required.

---

## Running the Tests

```bash
# Unit + integration tests
pytest test_db.py test_api.py test_app.py -v

# End-to-end browser tests (requires Google Chrome)
pytest test_selenium.py -v
```

> Selenium tests require `selenium` and `webdriver-manager`:
> ```bash
> pip install selenium webdriver-manager
> ```

---

## Data Flow

```
User searches "nutella"
        │
        ▼
Flask /search route
        │
        ├─► Search cache hit? ──► Return cached results
        │
        └─► Open Food Facts API ──► Parse JSON ──► Save to cache ──► Return results
                                                          │
                                             User clicks Save to Favourites
                                                          │
                                                          ▼
                                                   SQLite products table
                                                          │
                                              ┌───────────┴──────────┐
                                              ▼                      ▼
                                       /history page           /map page
                                     (Chart.js chart)     (Folium map markers
                                                         via REST Countries API)
```

---

## Team

| Member | Responsibilities |
|---|---|
| Sameer Kulkarni | API integration, JSON parsing, Jinja2 templates, Chart.js visualizations |
| Shahid Sherwani | Flask routes, SQLite database layer, Folium map |
