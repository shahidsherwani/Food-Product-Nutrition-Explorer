import json
from flask import Flask, render_template, request, jsonify, redirect, url_for

from services.food_service import search_products, get_product_by_barcode
from services.country_service import get_country_coords
from database.products import (
    save_product, get_all_products,
    get_product_by_barcode as db_get_product,
    delete_product
)
from visualizations.charts import (
    prepare_nutrition_bar_chart,
    prepare_nutriscore_chart,
    prepare_history_chart
)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    if not query:
        return redirect(url_for("index"))
    products = search_products(query)
    return render_template("index.html", products=products, query=query)


@app.route("/product/<barcode>")
def product(barcode):
    p = get_product_by_barcode(barcode)
    if not p:
        return render_template("index.html", error="Product not found.")
    saved = db_get_product(barcode) is not None
    return render_template("product.html", product=p, saved=saved)


@app.route("/product_json/<barcode>")
def product_json(barcode):
    p = get_product_by_barcode(barcode)
    if not p:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(p)


@app.route("/save", methods=["POST"])
def save():
    barcode = request.form.get("barcode")
    if barcode:
        p = get_product_by_barcode(barcode)
        if p:
            save_product(p)
    return redirect(url_for("product", barcode=barcode))


@app.route("/history")
def history():
    products = get_all_products()
    chart_config = prepare_history_chart(products)
    chart_json = json.dumps(chart_config) if chart_config else None
    return render_template("history.html", products=products, chart_json=chart_json)


@app.route("/delete/<int:product_id>", methods=["POST"])
def delete(product_id):
    delete_product(product_id)
    return redirect(url_for("history"))


@app.route("/compare")
def compare():
    codes = request.args.get("codes", "")
    barcodes = [c.strip() for c in codes.split(",") if c.strip()]
    if len(barcodes) < 2:
        return render_template("compare.html",
                               error="Please provide at least 2 barcodes separated by commas.")
    products = [p for bc in barcodes[:3] if (p := get_product_by_barcode(bc))]
    if len(products) < 2:
        return render_template("compare.html",
                               error="Could not find enough products to compare.")

    bar_chart   = prepare_nutrition_bar_chart(products)
    score_chart = prepare_nutriscore_chart(products)

    return render_template(
        "compare.html",
        products=products,
        bar_chart_json=json.dumps(bar_chart),
        score_chart_json=json.dumps(score_chart)
    )


@app.route("/map")
def map_view():
    import folium
    saved = get_all_products()
    m = folium.Map(location=[20, 0], zoom_start=2, tiles="OpenStreetMap")
    placed = set()
    for p in saved:
        raw = p.get("origin_country", "") or ""
        # origin_country is a comma-separated list — try each until one resolves
        countries = [c.strip() for c in raw.split(",") if c.strip()]
        coords = None
        for country in countries:
            coords = get_country_coords(country)
            if coords:
                break
        if not coords:
            continue
        key = (round(coords["lat"], 1), round(coords["lon"], 1))
        if key in placed:
            continue
        placed.add(key)
        folium.Marker(
            location=[coords["lat"], coords["lon"]],
            popup=f"{p['name']} ({p['brand']})",
            tooltip=coords["name"],
            icon=folium.Icon(color="green", icon="leaf", prefix="fa")
        ).add_to(m)
    map_html = m._repr_html_()
    return render_template("map.html", map_html=map_html)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
