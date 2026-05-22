from .session import engine
from ..models.base import Base
# Import all models here so metadata is aware of them before creating
from ..models import finance

def create_tables():
    """Create all database tables defined in SQLAlchemy models."""
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    print("Creating database tables...")
    create_tables()
    print("Tables created successfully.")
