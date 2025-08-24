from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel, Field
from typing import List, Optional
from bson import ObjectId
import os

app = FastAPI(title="E-commerce Admin API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB connection
MONGODB_URL = "mongodb://localhost:27017"
client = AsyncIOMotorClient(MONGODB_URL)
db = client.ecommerce_admin
products_collection = db.products

# Pydantic models
class ProductBase(BaseModel):
    name: str
    description: str
    price: float
    category: str
    size: List[str]
    color: List[str]
    stock: int
    image_url: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None
    size: Optional[List[str]] = None
    color: Optional[List[str]] = None
    stock: Optional[int] = None
    image_url: Optional[str] = None

class Product(ProductBase):
    id: str = Field(alias="_id")
    
    class Config:
        allow_population_by_field_name = True
        json_encoders = {ObjectId: str}

# Helper function to convert MongoDB document to Product
def product_helper(product) -> dict:
    return {
        "id": str(product["_id"]),
        "name": product["name"],
        "description": product["description"],
        "price": product["price"],
        "category": product["category"],
        "size": product["size"],
        "color": product["color"],
        "stock": product["stock"],
        "image_url": product.get("image_url")
    }

# API Endpoints
@app.get("/api/products", response_model=List[Product])
async def get_products():
    """Get all products"""
    products = []
    cursor = products_collection.find({})
    async for product in cursor:
        products.append(product_helper(product))
    return products

@app.get("/api/products/{product_id}", response_model=Product)
async def get_product(product_id: str):
    """Get product by ID"""
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")
    
    product = await products_collection.find_one({"_id": ObjectId(product_id)})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    return product_helper(product)

@app.post("/api/admin/product", response_model=Product)
async def create_product(product: ProductCreate):
    """Create a new product"""
    product_dict = product.dict()
    result = await products_collection.insert_one(product_dict)
    
    # Get the created product
    created_product = await products_collection.find_one({"_id": result.inserted_id})
    return product_helper(created_product)

@app.put("/api/admin/product/{product_id}", response_model=Product)
async def update_product(product_id: str, product: ProductUpdate):
    """Update an existing product"""
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")
    
    # Remove None values
    update_data = {k: v for k, v in product.dict().items() if v is not None}
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No data to update")
    
    result = await products_collection.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Get the updated product
    updated_product = await products_collection.find_one({"_id": ObjectId(product_id)})
    return product_helper(updated_product)

@app.delete("/api/admin/product/{product_id}")
async def delete_product(product_id: str):
    """Delete a product"""
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")
    
    result = await products_collection.delete_one({"_id": ObjectId(product_id)})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    
    return {"message": "Product deleted successfully"}

@app.get("/")
async def root():
    return {"message": "E-commerce Admin API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
