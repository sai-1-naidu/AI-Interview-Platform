from sqlalchemy import (
    Column,
    Integer,
    Text,
    Float,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship

from datetime import datetime

from app.database.base import Base


class Answer(Base):

    __tablename__ = "answers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        nullable=False
    )

    answer_text = Column(
        Text,
        nullable=True
    )

    transcript = Column(
        Text,
        nullable=True
    )

    audio_path = Column(
        Text,
        nullable=True
    )

    time_taken = Column(
        Integer,
        default=0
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

    overall_score = Column(
        Float,
        default=0
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    question = relationship(
        "Question",
        back_populates="answers"
    )
    feedback = relationship(
        "Feedback",
        back_populates="answer",
        uselist=False
    )