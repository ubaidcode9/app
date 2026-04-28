from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend Running Successfully"

# Fake Products API
@app.route("/products")
def get_products():
    return jsonify([
        {
            "id": 1,
            "name": "T-Shirt",
            "price": 1500,
            "image": "https://via.placeholder.com/150"
        },
        {
            "id": 2,
            "name": "Jeans",
            "price": 2500,
            "image": "https://via.placeholder.com/150"
        },
        {
            "id": 3,
            "name": "Shoes",
            "price": 3500,
            "image": "https://via.placeholder.com/150"
        },
        {
            "id": 4,
            "name": "Jacket",
            "price": 5000,
            "image": "https://via.placeholder.com/150"
        }
    ])

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)