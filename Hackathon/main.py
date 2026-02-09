from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

products = {
    "8901234567890": {"name": "Milk", "price": 50},
    "8901234567891": {"name": "Bread", "price": 30},
    "8901234567892": {"name": "Rice", "price": 60},
}

cart = []

class ScanRequest(BaseModel):
    barcode: str

@app.get("/")
def home():
    return {"status": "Backend running"}

@app.post("/scan")
def scan_product(data: ScanRequest):
    barcode = data.barcode

    if barcode not in products:
        return {"error": "Product not found"}

    cart.append(products[barcode])

    return {
        "message": "Added to cart",
        "cart": cart
    }

@app.get("/cart")
def get_cart():
    return cart
