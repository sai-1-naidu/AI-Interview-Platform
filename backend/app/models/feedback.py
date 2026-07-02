from sqlalchemy import (
    Column,
    Integer,
    Float,
    Text,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.base import Base


class Feedback(Base):

    __tablename__ = "feedback"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    answer_id = Column(
        Integer,
        ForeignKey("answers.id"),
        nullable=False,
        unique=True
    )

    technical_score = Column(
        Float,
        default=0
    )

    communication_score = Column(
        Float,
        default=0
    )

    confidence_score = Column(
        Float,
        default=0
    )

    grammar_score = Column(
        Float,
        default=0
    )

    problem_solving_score = Column(
        Float,
        default=0
    )

    overall_score = Column(
        Float,
        default=0
    )

    strengths = Column(
        Text,
        nullable=True
    )

    weaknesses = Column(
        Text,
        nullable=True
    )

    ai_feedback = Column(
        Text,
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    answer = relationship(
        "Answer",
        back_populates="feedback"
    )