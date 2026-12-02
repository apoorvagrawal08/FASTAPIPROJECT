from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from sqlalchemy.engine import URL

DATABASE_URL = URL.create(
    drivername="postgresql",
    username="postgres",
    password="asdfghjkl;'",
    host="localhost",
    database="blogdb"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()