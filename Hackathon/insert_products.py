from database import products_collection

products = [
    {"_id": "101", "name": "Milk", "price": 30, "barcode": "101"},
    {"_id": "102", "name": "Bread", "price": 25, "barcode": "102"},
    {"_id": "103", "name": "Butter", "price": 50, "barcode": "103"},
    {"_id": "104", "name": "Eggs", "price": 60, "barcode": "104"},
    {"_id": "105", "name": "Rice", "price": 80, "barcode": "105"},
    {"_id": "106", "name": "Sugar", "price": 40, "barcode": "106"},
    {"_id": "107", "name": "Salt", "price": 20, "barcode": "107"},
    {"_id": "108", "name": "Oil", "price": 120, "barcode": "108"},
    {"_id": "109", "name": "Soap", "price": 35, "barcode": "109"},
    {"_id": "110", "name": "Shampoo", "price": 150, "barcode": "110"},
    {"_id": "111", "name": "Biscuits", "price": 20, "barcode": "111"},
    {"_id": "112", "name": "Chips", "price": 30, "barcode": "112"},
    {"_id": "113", "name": "Juice", "price": 45, "barcode": "113"},
    {"_id": "114", "name": "Chocolate", "price": 40, "barcode": "114"},
    {"_id": "115", "name": "Ice Cream", "price": 60, "barcode": "115"}
]

products_collection.insert_many(products)
print("15 products inserted")
