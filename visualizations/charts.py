from collections import Counter


def prepare_nutriscore_chart(products):
    """
    Pie chart — Nutri-Score distribution across compared products.
    Returns a Chart.js config object (dict).
    """
    if not products:
        return None

    counts = Counter(p.get("nutriscore", "?") or "?" for p in products)
    labels = list(counts.keys())
    values = list(counts.values())

    color_map = {
        "A": "#038141",
        "B": "#85bb2f",
        "C": "#fecb02",
        "D": "#ee8100",
        "E": "#e63312",
        "?": "#aaaaaa"
    }
    colors = [color_map.get(l, "#aaaaaa") for l in labels]

    return {
        "type": "pie",
        "data": {
            "labels": labels,
            "datasets": [{
                "data": values,
                "backgroundColor": colors,
                "borderWidth": 2
            }]
        },
        "options": {
            "responsive": True,
            "plugins": {
                "legend": {"position": "right"},
                "title": {
                    "display": True,
                    "text": "Nutri-Score Distribution"
                }
            }
        }
    }


def prepare_nutrition_bar_chart(products):
    """
    Grouped horizontal bar chart — macronutrients per 100g across products.
    Returns a Chart.js config object (dict).
    """
    if not products:
        return None

    nutrients = ["energy_kcal", "fat", "carbs", "protein", "sugars", "salt"]
    labels    = ["Energy (kcal)", "Fat (g)", "Carbs (g)", "Protein (g)", "Sugars (g)", "Salt (g)"]
    colors    = ["#198754", "#0d6efd", "#fd7e14", "#dc3545", "#6f42c1", "#20c997"]

    datasets = []
    for p, color in zip(products, colors):
        datasets.append({
            "label": p.get("name", "")[:20],
            "data":  [p.get(n) or 0 for n in nutrients],
            "backgroundColor": color,
            "borderRadius": 4
        })

    return {
        "type": "bar",
        "data": {
            "labels": labels,
            "datasets": datasets
        },
        "options": {
            "responsive": True,
            "indexAxis": "y",
            "plugins": {
                "legend": {"position": "top"},
                "title": {
                    "display": True,
                    "text": "Nutrition per 100g Comparison"
                }
            },
            "scales": {
                "x": {"beginAtZero": True}
            }
        }
    }


def prepare_history_chart(products):
    """
    Bar chart — energy (kcal) of all saved products.
    Returns a Chart.js config object (dict).
    """
    if not products:
        return None

    filtered = [p for p in products if p.get("energy_kcal")]
    filtered = sorted(filtered, key=lambda p: p.get("energy_kcal", 0), reverse=True)[:15]

    labels = [p.get("name", "")[:18] for p in filtered]
    values = [p.get("energy_kcal", 0) for p in filtered]
    colors = ["#198754" if v < 200 else "#fd7e14" if v < 400 else "#dc3545" for v in values]

    return {
        "type": "bar",
        "data": {
            "labels": labels,
            "datasets": [{
                "label": "Energy (kcal per 100g)",
                "data": values,
                "backgroundColor": colors,
                "borderRadius": 4
            }]
        },
        "options": {
            "responsive": True,
            "plugins": {
                "legend": {"display": False},
                "title": {
                    "display": True,
                    "text": "Energy Content of Saved Products"
                }
            },
            "scales": {
                "y": {"beginAtZero": True}
            }
        }
    }
