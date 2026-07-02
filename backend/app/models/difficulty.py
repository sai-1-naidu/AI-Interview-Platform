from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.base import Base


class Difficulty(Base):

    __tablename__ = "difficulty_levels"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    level = Column(
        String(50),
        unique=True,
        nullable=False
    )

    interviews = relationship(
        "InterviewSession",
        back_populates="difficulty"
    )