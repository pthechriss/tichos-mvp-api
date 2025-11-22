from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

# Path to the JSON file with product deals
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEALS_FILE = os.path.join(BASE_DIR, "data", "deals.json")


def load_deals():
    """Load deals from the JSON file."""
    with open(DEALS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# Load deals once at startup
discounted_products = load_deals()


@app.route('/deals', methods=['GET'])
def get_deals():
    """Return all deals."""
    return jsonify(discounted_products)


@app.route('/deals/high', methods=['GET'])
def get_high_deals():
    """Return deals with discount >= 30%."""
    high_deals = []
    for product in discounted_products:
        if product["discount"] >= 30:
            high_deals.append(product)
    return jsonify(high_deals)


if __name__ == '__main__':
    app.run(debug=True)
