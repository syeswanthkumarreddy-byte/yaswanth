from flask import request, jsonify
from bson import ObjectId
import db

# Connects to a brand new 'products' collection in MongoDB
products_collection = db.db.products

def add_product():
    try:
        data = request.get_json()
        if not data or 'name' not in data or 'price' not in data:
            return jsonify({"error": "Missing required fields: name, price"}), 400
        
        new_product = {
            "name": data['name'], 
            "price": data['price'],
            "description": data.get('description', '')
        }
        result = products_collection.insert_one(new_product)
        return jsonify({"message": "Product added successfully!", "product_id": str(result.inserted_id)}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def get_products():
    try:
        products = []
        for prod in products_collection.find():
            products.append({
                "id": str(prod["_id"]), 
                "name": prod["name"], 
                "price": prod["price"],
                "description": prod.get('description', '')
            })
        return jsonify({"products": products}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500