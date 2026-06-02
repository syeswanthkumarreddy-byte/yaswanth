from pymongo import MongoClient

# Replace with your actual local string or your real MongoDB Atlas connection string
client = MongoClient("mongodb://localhost:27017/") 
db = client['my_database']