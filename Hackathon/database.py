from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["scan_go"]

products_collection = db["products"]
carts_collection = db["carts"]


