from flask import request, jsonify
from bson import ObjectId
import db  # Imports the db connection from your db.py file

# Access your MongoDB users collection
users_collection = db.db.users

def add_user():
    """Handles adding a new user (POST /api/users)"""
    try:
        data = request.get_json()
        if not data or 'name' not in data or 'email' not in data:
            return jsonify({"error": "Missing required fields: name, email"}), 400
        
        new_user = {"name": data['name'], "email": data['email']}
        result = users_collection.insert_one(new_user)
        return jsonify({"message": "User added successfully!", "user_id": str(result.inserted_id)}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def get_user(id):
    """Handles fetching a single user by ID (GET /api/users/<id>)"""
    try:
        if not ObjectId.is_valid(id):
            return jsonify({"error": "Invalid User ID format"}), 400
            
        user = users_collection.find_one({"_id": ObjectId(id)})
        if not user:
            return jsonify({"error": "User not found"}), 404
            
        return jsonify({"id": str(user["_id"]), "name": user["name"], "email": user["email"]}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def get_users():
    """Handles fetching ALL users (GET /api/users)"""
    try:
        users = []
        for user in users_collection.find():
            users.append({"id": str(user["_id"]), "name": user["name"], "email": user["email"]})
        return jsonify({"users": users}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def update_user(id):
    """Handles updating a user's details (POST /api/users/<id>)"""
    try:
        if not ObjectId.is_valid(id):
            return jsonify({"error": "Invalid User ID format"}), 400
            
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided to update"}), 400
            
        result = users_collection.update_one({"_id": ObjectId(id)}, {"$set": data})
        if result.matched_count == 0:
            return jsonify({"error": "User not found"}), 404
            
        return jsonify({"message": "User updated successfully!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def delete_user(id):
    """Handles deleting a user (DELETE /api/users/<id>)"""
    try:
        if not ObjectId.is_valid(id):
            return jsonify({"error": "Invalid User ID format"}), 400
            
        result = users_collection.delete_one({"_id": ObjectId(id)})
        if result.deleted_count == 0:
            return jsonify({"error": "User not found"}), 404
            
        return jsonify({"message": "User deleted successfully!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500