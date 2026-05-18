from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException
from jose import jwt, JWTError
from database import get_db
from sqlalchemy.orm import Session
from models import User
from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

security = HTTPBearer()

# CURRENT USER
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("id")

        user = db.query(User).filter(User.id == user_id).first()

        return user

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid Token")


# ADMIN ROLE
def admin_only(user: User = Depends(get_current_user)):

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin only"
        )

    return user