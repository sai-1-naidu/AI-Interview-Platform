from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.base import Base


class Dashboard(Base):
    __tablename__ = "dashboard"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        unique=True
    )

    total_interviews = Column(
        Integer,
        default=0
    )

    average_score = Column(
        Float,
        default=0.0
    )

    coding_score = Column(
        Float,
        default=0.0
    )

    aptitude_score = Column(
        Float,
        default=0.0
    )

    communication_score = Column(
        Float,
        default=0.0
    )

    ats_score = Column(
        Float,
        default=0.0
    )

    current_rank = Column(
        String(100),
        default="Beginner"
    )

    interview_streak = Column(
        Integer,
        default=0
    )

    total_questions_answered = Column(
        Integer,
        default=0
    )

    ai_recommendation = Column(
        String(500),
        default=""
    )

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
        back_populates="dashboard"
    )