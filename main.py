from fastapi import FastAPI, Depends
from database import SessionLocal, engine
from fastapi.middleware.cors import CORSMiddleware
from database_models import Base, Product as ProductModel
from models import Product as ProductSchema   
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)
@app.get("/")
def greet():
    return "yoooo"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    products = db.query(ProductModel).all()
    return products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(ProductModel).filter(ProductModel.id == id).first()
    if product:
        return product
    return {"error": "Not Found"}

@app.post("/products")
def add_product(product: ProductSchema, db: Session = Depends(get_db)):
    db_product = ProductModel(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.put("/products/{id}")
def update_product(id: int, product: ProductSchema, db: Session = Depends(get_db)):
    db_product = db.query(ProductModel).filter(ProductModel.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
    else:
        return {"error": "Not Found"}
    db.refresh(db_product)
    return db_product

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(ProductModel).filter(ProductModel.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return {"error": "Not Found"}

