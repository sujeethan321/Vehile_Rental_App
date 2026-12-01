from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# This creates the SQLAlchemy engine that talks to the PostgreSQL database configured in .env.
engine = create_engine(settings.database_url, echo=True)

# This factory creates a fresh database session for each request so database work stays isolated.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# This base class is inherited by all SQLAlchemy models so they are registered as database tables.
Base = declarative_base()


# This FastAPI dependency gives each route a database session and closes it after the request ends.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
