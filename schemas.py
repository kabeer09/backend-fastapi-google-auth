from pydantic import BaseModel

# USER
class UserCreate(BaseModel):
    email: str
    password: str


class Login(BaseModel):
    email: str
    password: str


# PRODUCT
class ProductCreate(BaseModel):
    name: str
    price: int
    stock: int


# ORDER
class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int