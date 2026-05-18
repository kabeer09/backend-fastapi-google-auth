from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from google_auth import router as google_router
from database import Base
from database import engine, Base, get_db 
from models import User, Product, Order 
from schemas import * 
from auth import *
from dependencies import get_current_user, admin_only
from database import get_db
from models import User
from starlette.middleware.sessions import SessionMiddleware 
from dotenv import load_dotenv 
import os
load_dotenv()
app = FastAPI()

app.add_middleware( SessionMiddleware, secret_key=os.getenv("SECRET_KEY") )  # type: ignore

Base.metadata.create_all(bind=engine)
app.include_router(google_router)
# REGISTER
@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    existing = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing:
        raise HTTPException(400, "Email already exists")

    new_user = User(
        email=user.email,
        password=hash_password(user.password),
        role="user"
    )

    db.add(new_user)
    db.commit()

    return {"message": "User created"}


# LOGIN
@app.post("/login")
def login(data: Login, db: Session = Depends(get_db)):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(400, "Invalid Email")

    if not verify_password(data.password, user.password):
        raise HTTPException(400, "Wrong Password")

    token = create_token({"id": user.id})

    return {"access_token": token}


# ADD PRODUCT (ADMIN ONLY)
@app.post("/products")
def add_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    user: User = Depends(admin_only)
):

    new_product = Product(**product.dict())

    db.add(new_product)
    db.commit()

    return {"message": "Product added"}


# GET PRODUCTS WITH PAGINATION
@app.get("/products")
def get_products(
    page: int = 1,
    limit: int = 5,
    db: Session = Depends(get_db)
):

    skip = (page - 1) * limit

    products = db.query(Product)\
        .offset(skip)\
        .limit(limit)\
        .all()

    return products


# CREATE ORDER
@app.post("/orders")
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    new_order = Order(**order.dict())

    db.add(new_order)
    db.commit()

    return {"message": "Order created"}


# GET ALL ORDERS
@app.get("/orders")
def get_orders(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    if user.role == "admin": # type: ignore
        return db.query(Order).all()

    return db.query(Order).filter(
        Order.user_id == user.id
    ).all()