from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.base import Base


class InterviewType(Base):

    __tablename__ = "interview_types"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        unique=True,
        nullable=False
    )

    interviews = relationship(
        "InterviewSession",
        back_populates="interview_type"
    )