from pydantic import BaseModel
#you need one product class for pydantic and another for sqlalchemy
class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int
