from flask import Flask, render_template, request, jsonify
import database
import json

app = Flask(__name__)

# Initialize database on startup
database.init_db()

@app.route('/')
def home():
    """Home page with search form"""
    recent_searches = database.get_search_history()
    return render_template('home.html', recent_searches=recent_searches)

@app.route('/search', methods=['GET'])
def search():
    """Search products from database"""
    query = request.args.get('query', '')
    
    if query:
        database.add_search_history(query)
        # Get all products (Sameer will add API integration here)
        
    products = database.get_products()
    filtered = [p for p in products if query.lower() in str(p).lower()]
    
    return render_template('search_results.html', products=filtered, query=query)

@app.route('/api/save', methods=['POST'])
def save_product():
    """Save product to favorites (API endpoint)"""
    data = request.json
    product_id = data.get('product_id')
    
    if product_id:
        database.save_favorite(product_id)
        return jsonify({'status': 'success'}), 200
    return jsonify({'status': 'error'}), 400

@app.route('/favorites')
def favorites():
    """Display favorite products"""
    favorites = database.get_favorites()
    return render_template('favorites.html', favorites=favorites)

@app.route('/health')
def health_check():
    """Health check endpoint (for testing)"""
    return jsonify({'status': 'ok', 'message': 'Flask app running'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)