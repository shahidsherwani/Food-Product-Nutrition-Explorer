from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

# ── Palette ──────────────────────────────────────────────────────────────────
GREEN       = RGBColor(0x2E, 0xCC, 0x71)   # accent green
DARK_GREEN  = RGBColor(0x1A, 0x7A, 0x40)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
DARK        = RGBColor(0x1A, 0x1A, 0x2E)   # near-black background
LIGHT_GREY  = RGBColor(0xF0, 0xF4, 0xF1)
MID_GREY    = RGBColor(0xAA, 0xAA, 0xAA)
BLUE_ACCENT = RGBColor(0x34, 0x98, 0xDB)
ORANGE      = RGBColor(0xF3, 0x9C, 0x12)

SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H

BLANK = prs.slide_layouts[6]   # completely blank layout


# ── Helper functions ──────────────────────────────────────────────────────────

def add_rect(slide, l, t, w, h, fill_rgb=None, line_rgb=None, line_width_pt=0):
    shape = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    shape.line.fill.background()
    if fill_rgb:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_rgb
    else:
        shape.fill.background()
    if line_rgb:
        shape.line.color.rgb = line_rgb
        shape.line.width     = Pt(line_width_pt)
    else:
        shape.line.fill.background()
    return shape


def add_text(slide, text, l, t, w, h,
             font_size=18, bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, italic=False, wrap=True):
    txb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    txb.word_wrap = wrap
    tf  = txb.text_frame
    tf.word_wrap = wrap
    p   = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size   = Pt(font_size)
    run.font.bold   = bold
    run.font.color.rgb = color
    run.font.italic = italic
    return txb


def dark_bg(slide):
    add_rect(slide, 0, 0, 13.33, 7.5, fill_rgb=DARK)


def accent_bar(slide, height=0.07):
    add_rect(slide, 0, 0, 13.33, height, fill_rgb=GREEN)


def slide_number(slide, n, total):
    add_text(slide, f"{n} / {total}", 12.3, 7.1, 1.0, 0.35,
             font_size=11, color=MID_GREY, align=PP_ALIGN.RIGHT)


def section_tag(slide, label, l=0.4, t=0.15):
    add_rect(slide, l, t, 1.5, 0.32, fill_rgb=GREEN)
    add_text(slide, label, l+0.05, t+0.02, 1.4, 0.28,
             font_size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)


TOTAL = 8

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — Title
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)

# full-width green stripe at bottom
add_rect(sl, 0, 6.8, 13.33, 0.7, fill_rgb=DARK_GREEN)

# big emoji / icon area (text box stand-in)
add_text(sl, "🥗", 0.6, 1.2, 2.5, 2.5, font_size=96, color=WHITE)

# title
add_text(sl, "Food Product &", 3.0, 1.4, 9.5, 1.1,
         font_size=52, bold=True, color=WHITE)
add_text(sl, "Nutrition Explorer", 3.0, 2.4, 9.5, 1.1,
         font_size=52, bold=True, color=GREEN)

# subtitle
add_text(sl, "Search · Compare · Map · Save", 3.0, 3.55, 9.0, 0.55,
         font_size=22, color=MID_GREY, italic=True)

# divider line
add_rect(sl, 3.0, 4.25, 7.0, 0.04, fill_rgb=GREEN)

# names + course
add_text(sl, "Sameer Kulkarni  ·  Shahid Sherwani", 3.0, 4.45, 9.0, 0.45,
         font_size=16, color=WHITE)
add_text(sl, "Python Development  —  Final Project  —  2025", 3.0, 4.95, 9.0, 0.4,
         font_size=13, color=MID_GREY)

slide_number(sl, 1, TOTAL)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — Problem & Idea
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)
accent_bar(sl)
section_tag(sl, "THE IDEA")
slide_number(sl, 2, TOTAL)

add_text(sl, "Problem & Solution", 0.4, 0.6, 12.0, 0.8,
         font_size=36, bold=True, color=WHITE)

# Two columns
# Left — problem
add_rect(sl, 0.4, 1.6, 5.8, 5.0, fill_rgb=RGBColor(0x25, 0x25, 0x3A))
add_text(sl, "❌  The Problem", 0.7, 1.75, 5.2, 0.5,
         font_size=17, bold=True, color=RGBColor(0xE7, 0x4C, 0x3C))
problems = [
    "Hard to compare nutrition across brands",
    "Allergen info buried in small print",
    "No easy way to track what you eat",
    "No idea where your food comes from",
]
for i, p in enumerate(problems):
    add_text(sl, f"•  {p}", 0.7, 2.35 + i * 0.72, 5.2, 0.62,
             font_size=15, color=RGBColor(0xCC, 0xCC, 0xCC))

# Right — solution
add_rect(sl, 6.7, 1.6, 6.2, 5.0, fill_rgb=RGBColor(0x1A, 0x3A, 0x2A))
add_text(sl, "✅  Our Solution", 7.0, 1.75, 5.6, 0.5,
         font_size=17, bold=True, color=GREEN)
solutions = [
    "Live search across millions of products",
    "Full nutrition facts + allergen display",
    "Save favourites & browse history",
    "Interactive map of product origins",
]
for i, s in enumerate(solutions):
    add_text(sl, f"•  {s}", 7.0, 2.35 + i * 0.72, 5.6, 0.62,
             font_size=15, color=RGBColor(0xCC, 0xCC, 0xCC))

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — Tech Stack
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)
accent_bar(sl)
section_tag(sl, "TECH STACK")
slide_number(sl, 3, TOTAL)

add_text(sl, "Technologies Used", 0.4, 0.6, 12.0, 0.8,
         font_size=36, bold=True, color=WHITE)

cards = [
    ("🐍", "Python 3",         "Core language"),
    ("🌐", "Flask",            "Web framework\n& routing"),
    ("🗄️", "SQLite",           "Local database\n& caching"),
    ("📡", "Requests",         "REST API\ncalls"),
    ("🗺️", "Folium",           "Interactive\nmap"),
    ("📊", "Chart.js",         "In-browser\ncharts"),
    ("🎨", "Bootstrap 5",      "Responsive\nUI"),
    ("🧪", "Pytest + Selenium","Testing\nsuite"),
]

cols = 4
col_w = 3.0
for i, (emoji, name, desc) in enumerate(cards):
    col = i % cols
    row = i // cols
    x = 0.4 + col * col_w
    y = 1.7 + row * 2.5
    add_rect(sl, x, y, 2.7, 2.1, fill_rgb=RGBColor(0x25, 0x25, 0x3A),
             line_rgb=GREEN, line_width_pt=1)
    add_text(sl, emoji, x + 0.1, y + 0.1, 2.5, 0.7, font_size=30, color=WHITE)
    add_text(sl, name,  x + 0.15, y + 0.75, 2.4, 0.45,
             font_size=15, bold=True, color=GREEN)
    add_text(sl, desc,  x + 0.15, y + 1.2, 2.4, 0.75,
             font_size=12, color=MID_GREY)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 — Architecture (Three-Tier)
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)
accent_bar(sl)
section_tag(sl, "ARCHITECTURE")
slide_number(sl, 4, TOTAL)

add_text(sl, "Three-Tier Architecture", 0.4, 0.6, 12.0, 0.8,
         font_size=36, bold=True, color=WHITE)

tiers = [
    (BLUE_ACCENT, "🖥️  Tier 1 — Frontend",
     "HTML · Bootstrap 5 · Chart.js · Jinja2 Templates",
     ["index.html  —  search & results",
      "product.html  —  nutrition detail",
      "compare.html  —  side-by-side charts",
      "history.html  —  saved products panel",
      "map.html  —  Folium origin map"]),
    (GREEN, "⚙️  Tier 2 — Backend",
     "Python · Flask · services/ · visualizations/",
     ["app.py  —  all Flask routes",
      "food_service.py  —  Open Food Facts API",
      "country_service.py  —  REST Countries API",
      "charts.py  —  Chart.js config builders",
      "search cache  —  1-hour TTL"]),
    (ORANGE, "🗄️  Tier 3 — Database",
     "SQLite  ·  sqlite3 module",
     ["products table  —  saved favourites",
      "search_cache table  —  API result cache",
      "db.py  —  connection + schema init",
      "INSERT OR REPLACE  —  no duplicates",
      "Auto-created on first run"]),
]

for i, (color, title, subtitle, bullets) in enumerate(tiers):
    x = 0.35 + i * 4.33
    add_rect(sl, x, 1.6, 4.1, 5.4, fill_rgb=RGBColor(0x20, 0x20, 0x35),
             line_rgb=color, line_width_pt=2)
    add_rect(sl, x, 1.6, 4.1, 0.55, fill_rgb=color)
    add_text(sl, title, x+0.12, 1.65, 3.9, 0.48,
             font_size=14, bold=True, color=WHITE)
    add_text(sl, subtitle, x+0.12, 2.25, 3.9, 0.4,
             font_size=11, color=color, italic=True)
    for j, b in enumerate(bullets):
        add_text(sl, f"• {b}", x+0.15, 2.75 + j*0.55, 3.8, 0.5,
                 font_size=12, color=RGBColor(0xCC, 0xCC, 0xCC))

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 — Data Flow
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)
accent_bar(sl)
section_tag(sl, "DATA FLOW")
slide_number(sl, 5, TOTAL)

add_text(sl, "Request Lifecycle", 0.4, 0.6, 12.0, 0.8,
         font_size=36, bold=True, color=WHITE)

steps = [
    (GREEN,       "1",  "User searches\n\"nutella\""),
    (BLUE_ACCENT, "2",  "Flask /search\nroute"),
    (ORANGE,      "3",  "Cache\ncheck"),
    (GREEN,       "4",  "Open Food Facts\nAPI call"),
    (BLUE_ACCENT, "5",  "Parse JSON\n& store cache"),
    (ORANGE,      "6",  "Render\nresults page"),
]

box_w = 1.8
gap   = 0.25
start = 0.4
y_box = 1.8

for i, (color, num, label) in enumerate(steps):
    x = start + i * (box_w + gap)
    add_rect(sl, x, y_box, box_w, 1.7, fill_rgb=RGBColor(0x25, 0x25, 0x3A),
             line_rgb=color, line_width_pt=2)
    add_rect(sl, x, y_box, box_w, 0.42, fill_rgb=color)
    add_text(sl, f"Step {num}", x+0.1, y_box+0.05, box_w-0.2, 0.35,
             font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(sl, label, x+0.1, y_box+0.55, box_w-0.2, 1.0,
             font_size=13, color=WHITE, align=PP_ALIGN.CENTER)
    # arrow
    if i < len(steps) - 1:
        ax = x + box_w + 0.04
        add_text(sl, "▶", ax, y_box + 0.6, 0.22, 0.45,
                 font_size=16, color=GREEN, align=PP_ALIGN.CENTER)

# Save path
add_rect(sl, 0.4, 4.0, 12.5, 0.04, fill_rgb=RGBColor(0x40, 0x40, 0x55))

save_steps = [
    (GREEN,       "User clicks\n'Save'"),
    (BLUE_ACCENT, "POST /save\nroute"),
    (ORANGE,      "SQLite INSERT\nOR REPLACE"),
    (GREEN,       "Redirect to\nProduct page"),
    (BLUE_ACCENT, "/history shows\nsaved products"),
    (ORANGE,      "/map plots\norigin country"),
]

y_box2 = 4.2
for i, (color, label) in enumerate(save_steps):
    x = start + i * (box_w + gap)
    add_rect(sl, x, y_box2, box_w, 1.5, fill_rgb=RGBColor(0x20, 0x20, 0x30),
             line_rgb=color, line_width_pt=1.5)
    add_text(sl, label, x+0.1, y_box2+0.3, box_w-0.2, 1.0,
             font_size=12, color=WHITE, align=PP_ALIGN.CENTER)
    if i < len(save_steps) - 1:
        ax = x + box_w + 0.04
        add_text(sl, "▶", ax, y_box2 + 0.45, 0.22, 0.45,
                 font_size=14, color=MID_GREY, align=PP_ALIGN.CENTER)

add_text(sl, "Search flow", 0.4, 1.55, 3.0, 0.28,
         font_size=11, color=MID_GREY, italic=True)
add_text(sl, "Save flow", 0.4, 3.9, 3.0, 0.28,
         font_size=11, color=MID_GREY, italic=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 — Key Features (Demo Overview)
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)
accent_bar(sl)
section_tag(sl, "FEATURES")
slide_number(sl, 6, TOTAL)

add_text(sl, "What the App Can Do", 0.4, 0.6, 12.0, 0.8,
         font_size=36, bold=True, color=WHITE)

features = [
    (GREEN,       "🔍 Search",
     "Search millions of products by name or brand.\nResults show name, brand, and Nutri-Score badge.\n1-hour SQLite cache avoids repeat API calls."),
    (BLUE_ACCENT, "📋 Product Detail",
     "Full nutrition table per 100g (kcal, fat,\ncarbs, sugars, protein, salt).\nAllergens, ingredients, origin country."),
    (ORANGE,      "📊 Compare",
     "Select up to 3 products from search results.\nSide-by-side table + macronutrient bar chart\n+ Nutri-Score doughnut chart."),
    (RGBColor(0x9B, 0x59, 0xB6), "💾 History",
     "Save products to SQLite favourites.\nBrowse and delete from the History panel.\nEnergy comparison bar chart across saved items."),
    (RGBColor(0x1A, 0xBC, 0x9C), "🗺️ Origin Map",
     "Folium interactive world map.\nGreen markers for each saved product's\norigin country (via REST Countries API)."),
    (RGBColor(0xE7, 0x4C, 0x3C), "🔌 JSON API",
     "GET /product_json/<barcode>\nReturns full nutrition data as JSON.\nEnables programmatic / third-party access."),
]

col_w = 4.1
for i, (color, title, body) in enumerate(features):
    col = i % 3
    row = i // 3
    x = 0.35 + col * col_w
    y = 1.65 + row * 2.6
    add_rect(sl, x, y, 3.85, 2.3, fill_rgb=RGBColor(0x22, 0x22, 0x38),
             line_rgb=color, line_width_pt=1.5)
    add_rect(sl, x, y, 3.85, 0.45, fill_rgb=color)
    add_text(sl, title, x+0.12, y+0.06, 3.6, 0.38,
             font_size=14, bold=True, color=WHITE)
    add_text(sl, body, x+0.12, y+0.58, 3.6, 1.6,
             font_size=12, color=RGBColor(0xCC, 0xCC, 0xCC))

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 — Testing
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)
accent_bar(sl)
section_tag(sl, "TESTING")
slide_number(sl, 7, TOTAL)

add_text(sl, "Test Coverage", 0.4, 0.6, 12.0, 0.8,
         font_size=36, bold=True, color=WHITE)

test_files = [
    (GREEN,       "test_db.py",       "Unit Tests — Database Layer",
     "8 tests",
     ["Save & retrieve product",
      "Duplicate barcode → update not duplicate",
      "Delete by ID",
      "saved_at timestamp is set",
      "Returns None for missing barcode"]),
    (BLUE_ACCENT, "test_api.py",      "Unit Tests — API Layer (Mocked)",
     "11 tests",
     ["Valid barcode returns product dict",
      "Invalid barcode returns None",
      "Timeout → returns None gracefully",
      "Search filters empty product names",
      "Cache hit skips API call"]),
    (ORANGE,      "test_app.py",      "Integration Tests — Flask Routes",
     "8 tests",
     ["Home page 200 OK",
      "Search route returns results",
      "JSON API 200 + 404 cases",
      "History and Map pages load",
      "Compare error with 1 barcode"]),
    (RGBColor(0x9B, 0x59, 0xB6), "test_selenium.py", "End-to-End — Browser (Selenium)",
     "15 tests",
     ["Headless Chrome, real Flask server",
      "Search shows product cards",
      "Save + History + Delete flow",
      "Compare charts rendered",
      "Map iframe present"]),
]

col_w = 3.1
for i, (color, fname, title, count, bullets) in enumerate(test_files):
    x = 0.3 + i * col_w
    add_rect(sl, x, 1.6, 2.9, 5.4, fill_rgb=RGBColor(0x22, 0x22, 0x38),
             line_rgb=color, line_width_pt=2)
    add_rect(sl, x, 1.6, 2.9, 0.5, fill_rgb=color)
    add_text(sl, fname, x+0.12, 1.65, 2.7, 0.42,
             font_size=13, bold=True, color=WHITE)
    add_text(sl, title, x+0.12, 2.18, 2.7, 0.5,
             font_size=11, color=color, italic=True)
    add_rect(sl, x+0.12, 2.72, 2.65, 0.38, fill_rgb=RGBColor(0x2E, 0xCC, 0x71, ))
    add_text(sl, f"✓ {count} passing", x+0.18, 2.75, 2.5, 0.32,
             font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    for j, b in enumerate(bullets):
        add_text(sl, f"• {b}", x+0.15, 3.22 + j*0.52, 2.65, 0.48,
                 font_size=11, color=RGBColor(0xCC, 0xCC, 0xCC))

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 — Summary & Demo
# ═══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
dark_bg(sl)
accent_bar(sl)
section_tag(sl, "SUMMARY")
slide_number(sl, 8, TOTAL)

add_text(sl, "Project Summary", 0.4, 0.6, 12.0, 0.8,
         font_size=36, bold=True, color=WHITE)

# Left column — checklist
checklist = [
    (True,  "Working Flask web application"),
    (True,  "3 REST API integrations (Open Food Facts ×2, REST Countries)"),
    (True,  "SQLite backend — products + search cache tables"),
    (True,  "Interactive Folium map of product origins"),
    (True,  "Chart.js visualizations (bar, doughnut, history)"),
    (True,  "History / favourites control panel with delete"),
    (True,  "GitHub repo with updated README & setup guide"),
    (True,  "42 automated tests (unit + integration + Selenium)"),
]
add_text(sl, "Delivery Checklist", 0.4, 1.55, 5.5, 0.45,
         font_size=16, bold=True, color=GREEN)
for i, (done, item) in enumerate(checklist):
    mark  = "✅" if done else "⬜"
    color = WHITE if done else MID_GREY
    add_text(sl, f"{mark}  {item}", 0.45, 2.1 + i * 0.54, 5.9, 0.5,
             font_size=13, color=color)

# Right column — demo steps
add_rect(sl, 6.8, 1.55, 6.1, 5.5, fill_rgb=RGBColor(0x1A, 0x3A, 0x2A),
         line_rgb=GREEN, line_width_pt=1.5)
add_text(sl, "🎬  Live Demo Steps", 6.95, 1.7, 5.7, 0.48,
         font_size=16, bold=True, color=GREEN)
demo_steps = [
    ("1", 'Search "nutella" — show live API results'),
    ("2", "Click a product — show nutrition detail page"),
    ("3", "Save to Favourites — check History panel"),
    ("4", "Compare 2 products — show charts"),
    ("5", "Open Map — show Folium origin markers"),
    ("6", "Hit /product_json/<barcode> — show JSON"),
    ("7", "Run pytest — all 42 tests pass"),
]
for i, (n, step) in enumerate(demo_steps):
    add_rect(sl, 6.95, 2.28 + i*0.53, 0.38, 0.38, fill_rgb=GREEN)
    add_text(sl, n, 6.97, 2.3 + i*0.53, 0.34, 0.34,
             font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(sl, step, 7.42, 2.3 + i*0.53, 5.2, 0.38,
             font_size=12, color=WHITE)

# bottom tagline
add_rect(sl, 0, 6.9, 13.33, 0.6, fill_rgb=DARK_GREEN)
add_text(sl, "Thank you  —  Questions welcome  🥗",
         0, 6.96, 13.33, 0.44,
         font_size=18, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# ── Save ─────────────────────────────────────────────────────────────────────
out = "Food_Nutrition_Explorer_Presentation.pptx"
prs.save(out)
print(f"Saved: {out}")
