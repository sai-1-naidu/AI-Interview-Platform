from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    Boolean,
    DateTime
)

from sqlalchemy.orm import relationship

from datetime import datetime

from app.database.base import Base


class Question(Base):

    __tablename__ = "questions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    interview_id = Column(
        Integer,
        ForeignKey("interview_sessions.id"),
        nullable=False
    )

    question_text = Column(
        Text,
        nullable=False
    )

    question_type = Column(
        String(50),
        nullable=False
    )

    difficulty = Column(
        String(50),
        nullable=False
    )

    expected_answer = Column(
        Text,
        nullable=True
    )

    generated_by_ai = Column(
        Boolean,
        default=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    interview = relationship(
        "InterviewSession",
        back_populates="questions"
    )

    answers = relationship(
        "Answer",
        back_populates="question",
        cascade="all, delete"
    )