from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# create the database engine using the connection URL from settings
engine = create_engine(settings.DATABASE_URL) # the database engine postgres
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # session factory for creating database sessions
Base = declarative_base() # base class for declarative models
