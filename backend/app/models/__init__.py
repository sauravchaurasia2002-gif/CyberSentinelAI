
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
    func
)

from sqlalchemy.orm import relationship

from backend.app.database.base import Base


# 1. Roles table
class Role(Base):

    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(
        String(50),
        unique=True,
        nullable=False
    )

    description = Column(String(255))

    users = relationship("User", back_populates="role")


# 2. Users table
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True
    )

    password_hash = Column(String(255), nullable=False)

    role_id = Column(
        Integer,
        ForeignKey("roles.id"),
        nullable=False
    )

    is_active = Column(Integer, default=1)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    role = relationship("Role", back_populates="users")


# 3. Security Events table
class SecurityEvent(Base):

    __tablename__ = "security_events"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(100))

    event_type = Column(String(100), nullable=False)

    source_ip = Column(String(45))

    status = Column(String(50))

    description = Column(Text)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )


# 4. Incidents table
class Incident(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(255), nullable=False)

    description = Column(Text)

    threat_category = Column(String(100))

    affected_username = Column(String(100))

    source_ip = Column(String(45))

    severity = Column(String(50), default="LOW")

    status = Column(String(50), default="New")

    confidence_score = Column(Integer, default=0)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )
