from fastapi import FastAPI
from models import Product
from db import session 

app = FastAPI()

@app.get("/")
def greet():
    return "welcome buddy!"


products = [
    Product(id=1,name = "koremann book",price=1400,title="DAA Book",quantity=10)
]
@app.get("/getallproducts")
def get_all_prods():
    db.que
    return products

@app.get("/productbyid/{id}")
def get_product_by_id(id:int):
    try:
        if(id <= len(products)):
            return products[id-1]
        else:
            return "product not exist"
    except:
        raise ValueError("kuch to gadbad hai")

@app.put("/product/{id}")
def update_product(id: int, updated: Product):
    if 1 <= id <= len(products):
        products[id-1] = updated
        return {"message": "product updated", "product": updated}
    return {"message": "product not exist"}

@app.delete("/product/{id}")
def delete_product(id: int):
    if 1 <= id <= len(products):
        deleted = products.pop(id-1)
        return {"message": "product deleted", "product": deleted}
    return {"message": "product not exist"}

@app.post("/addproduct")
def add_product(product: Product):
    products.append(product)
    return len(products)