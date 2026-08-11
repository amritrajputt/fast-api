from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Product
from db import SessionLocal, get_db, engine
import db_models
from db_models import Base
from sqlalchemy.orm import session

app = FastAPI()
Base.metadata.create_all(bind=engine)


def seed_initial_products():
    db = SessionLocal()
    try:
        if db.query(db_models.Product).count() == 0:
            initial_products = [
                db_models.Product(id=1, name="koremann book", price=1400, title="DAA Book", quantity=10),
                db_models.Product(id=2, name="sqlalchemy guide", price=1800, title="SQLAlchemy Book", quantity=5),
            ]
            db.add_all(initial_products)
            db.commit()
    finally:
        db.close()


@app.on_event("startup")
def on_startup():
    seed_initial_products()


@app.get("/")
def greet():
    return "welcome buddy!"


@app.get("/getallproducts", response_model=list[Product])
def get_all_prods(db: Session = Depends(get_db)):
    return db.query(db_models.Product).all()


@app.get("/productbyid/{id}", response_model=Product)
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()
    if product:
        return product
    raise HTTPException(status_code=404, detail="product not exist")


@app.put("/product/{id}", response_model=Product)
def update_product(id: int, updated: Product, db: Session = Depends(get_db)):
    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="product not exist")

    product.name = updated.name
    product.price = updated.price
    product.title = updated.title
    product.quantity = updated.quantity
    db.commit()
    db.refresh(product)
    return product


@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="product not exist")

    db.delete(product)
    db.commit()
    return {"message": "product deleted", "product_id": id}


@app.post("/addproduct", response_model=Product)
def add_product(product: Product, db: Session = Depends(get_db)):
    new_product = db_models.Product(**product.dict())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product