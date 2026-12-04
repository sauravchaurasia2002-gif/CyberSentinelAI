
from backend.app.database.connection import engine
from backend.app.database.base import Base

# Import models so SQLAlchemy registers their tables
from backend.app.models import (
    Role,
    User,
    SecurityEvent,
    Incident
)


def create_tables():

    print("Creating CyberSentinel AI database tables...")

    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
