from flask import Flask, jsonify, render_template, request
import json
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEALS_FILE = os.path.join(BASE_DIR, "data", "deals.json")


def load_deals():
    with open(DEALS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


discounted_products = load_deals()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/deals', methods=['GET'])
def get_deals():
    return jsonify(discounted_products)


@app.route('/deals/high', methods=['GET'])
def get_high_deals():
    high_deals = []
    for product in discounted_products:
        if product["discount"] >= 30:
            high_deals.append(product)
    return jsonify(high_deals)

@app.route('/deals/search', methods=['GET'])
def search_deals():
    # Esempi di URL:
    # /deals/search
    # /deals/search?min=20
    # /deals/search?max=40
    # /deals/search?min=20&max=40

    min_discount = request.args.get('min', default=None, type=int)
    max_discount = request.args.get('max', default=None, type=int)

    filtered_deals = []

    for product in discounted_products:
        d = product["discount"]
        include = True

        if min_discount is not None and d < min_discount:
            include = False

        if max_discount is not None and d > max_discount:
            include = False

        if include:
            filtered_deals.append(product)

    return jsonify(filtered_deals)

@app.route('/deals/name', methods=['GET'])
def search_deals_by_name():
    """
    Search deals by name or brand (case-insensitive).
    Example:
      /deals/name?query=samsung
      /deals/name?query=nike
      /deals/name?query=air
    """
    query = request.args.get('query', default='', type=str).strip().lower()

    # Se non c'è query, restituisco tutti i prodotti
    if query == '':
        return jsonify(discounted_products)

    results = []

    for product in discounted_products:
        name = product.get("name", "").lower()
        brand = product.get("brand", "").lower()

        if query in name or query in brand:
            results.append(product)

    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True)
