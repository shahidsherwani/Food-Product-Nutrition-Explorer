from collections import Counter


PRODUCT_COLORS = [
    {"bg": "rgba(46, 204, 113, 0.85)",  "border": "#1a7a40"},
    {"bg": "rgba(52, 152, 219, 0.85)",  "border": "#1a5a8a"},
    {"bg": "rgba(231, 76,  60,  0.85)", "border": "#922b21"},
]


def prepare_nutriscore_chart(products):
    if not products:
        return None

    counts = Counter(p.get("nutriscore", "?") or "?" for p in products)
    labels = list(counts.keys())
    values = list(counts.values())

    color_map = {
        "A": "#038141", "B": "#85bb2f", "C": "#fecb02",
        "D": "#ee8100", "E": "#e63312", "?": "#aaaaaa"
    }
    colors = [color_map.get(l, "#aaaaaa") for l in labels]

    return {
        "type": "doughnut",
        "data": {
            "labels": [f"Nutri-Score {l}" for l in labels],
            "datasets": [{
                "data": values,
                "backgroundColor": colors,
                "borderColor": colors,
                "borderWidth": 3,
                "hoverOffset": 8
            }]
        },
        "options": {
            "responsive": True,
            "cutout": "65%",
            "animation": {"animateRotate": True, "duration": 800},
            "plugins": {
                "legend": {
                    "position": "bottom",
                    "labels": {
                        "padding": 16,
                        "font": {"size": 13, "weight": "600"}
                    }
                },
                "title": {
                    "display": True,
                    "text": "Nutri-Score Breakdown",
                    "font": {"size": 14, "weight": "700"},
                    "padding": {"bottom": 10}
                }
            }
        }
    }


def prepare_nutrition_bar_chart(products):
    if not products:
        return None

    nutrients = ["energy_kcal", "fat",     "carbs",     "protein",    "sugars",     "salt"]
    labels    = ["Energy (kcal)","Fat (g)", "Carbs (g)", "Protein (g)","Sugars (g)", "Salt (g)"]

    datasets = []
    for i, p in enumerate(products[:3]):
        c = PRODUCT_COLORS[i % len(PRODUCT_COLORS)]
        datasets.append({
            "label":           (p.get("name") or "Product")[:22],
            "data":            [round(p.get(n) or 0, 1) for n in nutrients],
            "backgroundColor": c["bg"],
            "borderColor":     c["border"],
            "borderWidth":     2,
            "borderRadius":    6,
            "borderSkipped":   False
        })

    return {
        "type": "bar",
        "data": {"labels": labels, "datasets": datasets},
        "options": {
            "responsive": True,
            "indexAxis": "y",
            "animation": {"duration": 700},
            "plugins": {
                "legend": {
                    "position": "top",
                    "labels": {"padding": 18, "font": {"size": 13, "weight": "600"}}
                },
                "title": {
                    "display": True,
                    "text": "Nutrition per 100g Comparison",
                    "font": {"size": 15, "weight": "700"},
                    "padding": {"bottom": 14}
                },
                "tooltip": {
                    "mode": "index",
                    "intersect": False,
                    "padding": 10
                }
            },
            "scales": {
                "x": {
                    "beginAtZero": True,
                    "grid": {"color": "rgba(0,0,0,0.06)"},
                    "ticks": {"font": {"size": 12}}
                },
                "y": {
                    "grid": {"display": False},
                    "ticks": {"font": {"size": 13, "weight": "600"}}
                }
            }
        }
    }


def prepare_history_chart(products):
    if not products:
        return None

    filtered = sorted(
        [p for p in products if p.get("energy_kcal")],
        key=lambda p: p.get("energy_kcal", 0),
        reverse=True
    )[:15]

    if not filtered:
        return None

    labels = [p.get("name", "")[:16] for p in filtered]
    values = [round(p.get("energy_kcal", 0), 1) for p in filtered]

    def bar_color(v):
        if v < 200: return {"bg": "rgba(46, 204, 113, 0.85)",  "border": "#1a7a40"}
        if v < 400: return {"bg": "rgba(243, 156,  18, 0.85)", "border": "#b7770d"}
        return            {"bg": "rgba(231,  76,  60, 0.85)",  "border": "#922b21"}

    bg_colors     = [bar_color(v)["bg"]     for v in values]
    border_colors = [bar_color(v)["border"] for v in values]

    return {
        "type": "bar",
        "data": {
            "labels": labels,
            "datasets": [
                {
                    "label":           "Energy (kcal / 100g)",
                    "data":            values,
                    "backgroundColor": bg_colors,
                    "borderColor":     border_colors,
                    "borderWidth":     2,
                    "borderRadius":    6,
                    "borderSkipped":   False
                },
                {
                    "label":       "High energy (400 kcal)",
                    "data":        [400] * len(labels),
                    "type":        "line",
                    "borderColor": "#e63312",
                    "borderWidth": 2,
                    "borderDash":  [6, 4],
                    "pointRadius": 0,
                    "fill":        False
                }
            ]
        },
        "options": {
            "responsive": True,
            "animation": {"duration": 700},
            "plugins": {
                "legend": {
                    "position": "top",
                    "labels": {"padding": 16, "font": {"size": 12}}
                },
                "title": {
                    "display": True,
                    "text": "Energy Content — Saved Products",
                    "font": {"size": 15, "weight": "700"},
                    "padding": {"bottom": 14}
                },
                "tooltip": {
                    "mode": "index",
                    "intersect": False
                }
            },
            "scales": {
                "y": {
                    "beginAtZero": True,
                    "grid": {"color": "rgba(0,0,0,0.06)"},
                    "ticks": {"font": {"size": 12}},
                    "title": {
                        "display": True,
                        "text": "kcal per 100g",
                        "font": {"size": 12}
                    }
                },
                "x": {
                    "grid": {"display": False},
                    "ticks": {"font": {"size": 11}, "maxRotation": 30}
                }
            }
        }
    }
