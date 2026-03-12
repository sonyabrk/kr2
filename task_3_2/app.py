from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()

sample_products = [
    {"product_id": 1, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 2, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 3, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 4, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 5, "name": "Smartwatch", "category": "Electronics", "price": 299.99},
]

@app.get("/product/{product_id}")
async def get_product(product_id: int):
    for product in sample_products:
        if product["product_id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.get("/products/search")
async def search_products(keyword: str, category: Optional[str] = None, limit: int = 10):
    results = []
    for product in sample_products:
        if keyword.lower() in product["name"].lower():
            if category is None or product["category"] == category:
                results.append(product)
    return results[:limit]