"""
Database configuration and connection setup for SQLAlchemy.
This file usually contains:

database URL

connection setup

session management

engine creation

functions to connect/disconnect
🧠 Purpose:

Keeps all DB setup in one place so your app isn't messy.

🧠 HOW THE CONFIGURATION FLOW WORKS

Here’s a full picture:

.env  →  environment variables  →  database.py  →  main.py  →  routers/services

Step-by-step:

Developer creates .env

FastAPI loads .env into environment variables

database.py reads them

It creates a database connection

main.py imports database.py

Routers/services use the DB connection


"""
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

load_dotenv()

# Get database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL")

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL, echo=True)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for models
Base = declarative_base()


def get_db():
    """
    Dependency function to get database session.
    Use this in FastAPI route dependencies.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database by creating all tables.
    Call this function to create tables from models.
    """
    Base.metadata.create_all(bind=engine)

