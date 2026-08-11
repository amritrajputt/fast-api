from pydantic import BaseModel
class Product(BaseModel):
    id: int
    name: str
    price: int
    title: str
    quantity: int

    class Config:
        orm_mode = True

  