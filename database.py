
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

import os
import time

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# RETRY DATABASE CONNECTION
for i in range(10):

    try:
        engine = create_engine(DATABASE_URL)

        connection = engine.connect()

        print("Database Connected Successfully")

        connection.close()

        break

    except Exception as e:

        print("Database not ready... retrying")

        time.sleep(5)

Base = declarative_base()

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

