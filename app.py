from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

with open("products.json", "r", encoding="utf-8") as f:
    products = json.load(f)

@app.route("/")
def home():
    return {"message": "Pet API funcionando"}

@app.route("/products")
def get_products():
    return jsonify(products)

@app.route("/products/<species>")
def get_species(species):
    filtered = [
        p for p in products
        if p["species"].lower() == species.lower()
    ]
    return jsonify(filtered)

@app.route("/images/<path:filename>")
def images(filename):
    return send_from_directory("images", filename)

if __name__ == "__main__":
    app.run(debug=True)