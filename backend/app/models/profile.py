from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.base import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    phone = Column(String(20), nullable=True)

    college = Column(String(200), nullable=True)

    degree = Column(String(100), nullable=True)

    specialization = Column(String(150), nullable=True)

    graduation_year = Column(Integer, nullable=True)

    skills = Column(Text, nullable=True)

    github = Column(String(255), nullable=True)

    linkedin = Column(String(255), nullable=True)

    portfolio = Column(String(255), nullable=True)

    bio = Column(Text, nullable=True)

    profile_image = Column(String(255), nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    user = relationship(
        "User",
        back_populates="profile"
    )